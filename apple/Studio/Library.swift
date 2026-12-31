// The list of songs, and the files kept on this device. New songs turn up by themselves: the list comes from the site.
import SwiftUI
#if os(macOS)
typealias Picture = NSImage
extension Image { init(picture: Picture) { self.init(nsImage: picture) } }
#else
typealias Picture = UIImage
extension Image { init(picture: Picture) { self.init(uiImage: picture) } }
#endif

@MainActor final class Library: ObservableObject {
    static let site = URL(string: "https://studio.jaybulb.com/")!
    @Published private(set) var songs: [Song] = []
    @Published private(set) var kept: Set<String> = []       // songs that play with no signal
    @Published private(set) var fetching: Set<String> = []
    @Published var trouble: String?
    var shelves: [String] { var seen: [String] = []; for s in songs { if let x = s.shelf, !seen.contains(x) { seen.append(x) } }; return seen.sorted() }

    private var shelf: [String: Study] = [:]
    private let folder: URL, web: URLSession
    init() {
        folder = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0].appendingPathComponent("Studio", isDirectory: true)
        try? FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        let setup = URLSessionConfiguration.default; setup.urlCache = URLCache(memoryCapacity: 32 << 20, diskCapacity: 256 << 20); setup.timeoutIntervalForRequest = 20
        web = URLSession(configuration: setup)
        let files = (try? FileManager.default.contentsOfDirectory(atPath: folder.path)) ?? []
        kept = Set(files.filter { $0.hasSuffix(".mp3") }.map { String($0.dropLast(4)) })
        for place in [folder.appendingPathComponent("index.json"), Bundle.main.url(forResource: "index", withExtension: "json")].compactMap({ $0 }) {
            if let d = try? Data(contentsOf: place), let list = try? JSONDecoder().decode([Song].self, from: d) { songs = list; break }
        }
    }
    func refresh() async {
        do {
            var ask = URLRequest(url: Self.site.appendingPathComponent("songs/index.json")); ask.cachePolicy = .reloadRevalidatingCacheData
            let (d, _) = try await web.data(for: ask), list = try JSONDecoder().decode([Song].self, from: d)
            if list != songs { songs = list }
            try? d.write(to: folder.appendingPathComponent("index.json")); trouble = nil
        } catch { if !(error is CancellationError), (error as? URLError)?.code != .cancelled { trouble = "No connection. Songs you've kept still play." } }
    }
    private func file(_ name: String) -> URL { folder.appendingPathComponent(name) }
    func sound(_ song: Song) -> URL { kept.contains(song.id) ? file(song.id + ".mp3") : Self.site.appendingPathComponent("songs/\(song.id).mp3") }

    func score(_ song: Song) async throws -> Score {
        let here = file(song.id + ".json"), d: Data
        if kept.contains(song.id), let saved = try? Data(contentsOf: here) { d = saved } else { d = try await web.data(from: Self.site.appendingPathComponent("songs/\(song.id).json")).0 }
        return try await Task.detached { try JSONDecoder().decode(Score.self, from: d) }.value
    }
    /// a song as a score in beats, to open as a project or to learn from
    /// the scores come inside the app, so this works at once and with no signal. Only a song newer than the app is fetched, and never for longer than ten seconds
    func study(_ id: String) async throws -> Study {
        if let s = studied[id] { return s }
        let made: Study
        if let u = Bundle.main.url(forResource: id, withExtension: "json", subdirectory: "scores") { made = try await Task.detached { try JSONDecoder().decode(Study.self, from: Data(contentsOf: u)) }.value }
        else {
            let web = web, from = Self.site.appendingPathComponent("scores/\(id).json")
            made = try await withThrowingTaskGroup(of: Study.self) { g in
                g.addTask { let (d, r) = try await web.data(from: from); guard (r as? HTTPURLResponse)?.statusCode == 200 else { throw URLError(.badServerResponse) }; return try JSONDecoder().decode(Study.self, from: d) }
                g.addTask { try await Task.sleep(for: .seconds(10)); throw URLError(.timedOut) }
                defer { g.cancelAll() }; return try await g.next()!
            }
        }
        studied[id] = made; return made
    }
    private var studied: [String: Study] { get { shelf } set { shelf = newValue; if shelf.count > 24 { shelf.removeAll() } } }
    func cover(_ id: String, small: Bool) async -> Picture? {
        let at = Self.site.appendingPathComponent("covers/\(id)\(small ? "-s" : "").jpg")
        if let (d, r) = try? await web.data(from: at), (r as? HTTPURLResponse)?.statusCode == 200, let p = Picture(data: d) { return p }
        if let old = web.configuration.urlCache?.cachedResponse(for: URLRequest(url: at)) { return Picture(data: old.data) }
        return (try? Data(contentsOf: file(id + ".jpg"))).flatMap(Picture.init(data:))
    }
    func keep(_ song: Song) async {
        guard !kept.contains(song.id), !fetching.contains(song.id) else { return }
        fetching.insert(song.id); defer { fetching.remove(song.id) }
        do {
            for (from, to) in [("songs/\(song.id).json", song.id + ".json"), ("covers/\(song.id).jpg", song.id + ".jpg"), ("songs/\(song.id).mp3", song.id + ".mp3")] {  // the sound last: it is what marks a song as kept
                let (temp, r) = try await web.download(from: Self.site.appendingPathComponent(from))
                guard (r as? HTTPURLResponse)?.statusCode == 200 else { throw URLError(.badServerResponse) }
                try? FileManager.default.removeItem(at: file(to)); try FileManager.default.moveItem(at: temp, to: file(to))
            }
            kept.insert(song.id)
        } catch { trouble = "\(song.title) didn't download. Check your connection and try again." }
    }
    func forget(_ song: Song) {
        kept.remove(song.id)
        for end in [".mp3", ".json", ".jpg"] { try? FileManager.default.removeItem(at: file(song.id + end)) }
    }
}
