// The project that is open: its sound, its undo, and saving it.
import AVFoundation
import SwiftUI

@MainActor final class Band: ObservableObject {
    @Published private(set) var project: Project?
    @Published private(set) var projects: [Project] = []
    @Published private(set) var playing = false
    @Published var busy = false
    @Published var trouble: String?
    @Published private(set) var canUndo = false
    var opening = false   // a song is on its way to the project screen from somewhere else
    var shown = false     // the project screen is in front, so the space bar is its
    var quiet = false { didSet { engine.mainMixerNode.outputVolume = quiet ? 0 : 1 } }
    private let core = Core(), engine = AVAudioEngine(), folder: URL
    private var past: [Project] = [], work: Task<Void, Never>?, saving: Task<Void, Never>?, watch: Timer?, wired = false, ear: NSObjectProtocol?

    init() {
        folder = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0].appendingPathComponent("Studio/Projects", isDirectory: true)
        try? FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        let files = ((try? FileManager.default.contentsOfDirectory(at: folder, includingPropertiesForKeys: nil)) ?? []).filter { $0.pathExtension == "json" }
        projects = files.compactMap { try? JSONDecoder().decode(Project.self, from: Data(contentsOf: $0)) }.sorted { $0.changed > $1.changed }
        ear = NotificationCenter.default.addObserver(forName: .AVAudioEngineConfigurationChange, object: engine, queue: .main) { [weak self] _ in Task { @MainActor [weak self] in guard let self, self.playing else { return }; self.wake() } }   // headphones in or out
    }
    private func place(_ p: Project) -> URL { folder.appendingPathComponent(p.id.uuidString + ".json") }

    // ---- opening and saving
    func open(_ p: Project) { stop(); past = []; canUndo = false; project = p; if !projects.contains(where: { $0.id == p.id }) { projects.insert(p, at: 0); save() }; core.seek(0); refresh() }
    func close() { stop(); save(now: true); shown = false; project = nil }
    func delete(_ p: Project) { if project?.id == p.id { stop(); project = nil }; projects.removeAll { $0.id == p.id }; try? FileManager.default.removeItem(at: place(p)) }
    private func save(now: Bool = false) {
        guard var p = project, projects.contains(where: { $0.id == p.id }) else { return }
        p.changed = now ? p.changed : Date(); project = p; if let i = projects.firstIndex(where: { $0.id == p.id }) { projects[i] = p }
        saving?.cancel(); let to = place(p), kept = p
        saving = Task { if !now { try? await Task.sleep(for: .seconds(0.6)) }; if Task.isCancelled { return }; let ok = await Task.detached { (try? JSONEncoder().encode(kept).write(to: to, options: .atomic)) != nil }.value; if !ok { trouble = "This project didn't save. Check there's space on this device." } }
    }

    // ---- changing things
    /// every change goes through here, so it can be undone, heard and saved. keep: false while a finger is still moving
    func change(keep: Bool = true, notes: Bool = true, _ f: (inout Project) -> Void) {
        guard var p = project else { return }; let old = p; f(&p); guard p != old else { return }
        if keep { remember(old) }
        project = p; if notes { refresh() } else { p.levels(core) }; save()
    }
    func remember(_ p: Project) { past.append(p); if past.count > 60 { past.removeFirst() }; canUndo = true }
    func undo() { guard let p = past.popLast() else { return }; let at = beat; canUndo = !past.isEmpty; project = p; refresh(); if !playing { seek(at) }; save() }
    private var bpm = 0.0
    private func refresh() {
        guard let p = project else { return }; p.levels(core); work?.cancel(); if p.lanes.contains(where: { !heard.contains($0.voice) }) { busy = true }
        if bpm != p.bpm, bpm > 0 { core.seek(Int(Double(core.frame) * bpm / p.bpm)) }; bpm = p.bpm   // a new tempo stays on the same beat
        work = Task { let r = await Task.detached(priority: .userInitiated) { p.reel() }.value; if Task.isCancelled { return }; core.load(r); heard.formUnion(p.lanes.map(\.voice)); busy = false
            try? await Task.sleep(for: .seconds(0.4)); if Task.isCancelled { return }; let t = await Task.detached(priority: .utility) { p.tone(r) }.value; if !Task.isCancelled { core.set(t) } }
    }
    private var heard = Set<Voice>()

    // ---- playing
    var beat: Double { guard let p = project else { return 0 }; return min(p.beats, Double(core.frame) / Sounds.rate * p.bpm / 60) }
    func seek(_ b: Double) { guard let p = project else { return }; core.seek(Int(max(0, min(b, p.beats - 0.01)) * 60 / p.bpm * Sounds.rate)); objectWillChange.send() }
    func toggle() { playing ? stop() : play() }
    func play() {
        guard let p = project else { return }; if beat >= p.beats - 0.05 { seek(0) }
        guard wake() else { return }; core.run(true); playing = true
        watch?.invalidate(); watch = Timer.scheduledTimer(withTimeInterval: 0.2, repeats: true) { [weak self] _ in Task { @MainActor [weak self] in guard let self, self.playing, let p = self.project, self.beat >= p.beats - 0.02 else { return }; self.stop(); self.seek(0) } }
    }
    func stop() { core.run(false); if playing { playing = false }; watch?.invalidate(); watch = nil; rest() }
    /// lets the last notes ring out, then turns the sound off so a paused song costs no battery
    private func rest() { resting?.cancel(); resting = Task { try? await Task.sleep(for: .seconds(4)); if !Task.isCancelled, !playing { engine.pause() } } }
    private var resting: Task<Void, Never>?
    @discardableResult private func wake() -> Bool {
        if !wired {
            let c = core, shape = AVAudioFormat(standardFormatWithSampleRate: Sounds.rate, channels: 2)!
            let source = AVAudioSourceNode(format: shape) { _, _, n, list in
                let out = UnsafeMutableAudioBufferListPointer(list); guard out.count > 1, let l = out[0].mData, let r = out[1].mData else { return noErr }
                c.render(Int(n), l.assumingMemoryBound(to: Float.self), r.assumingMemoryBound(to: Float.self)); return noErr
            }
            engine.attach(source); engine.connect(source, to: engine.mainMixerNode, format: shape); wired = true
        }
        #if os(iOS)
        try? AVAudioSession.sharedInstance().setActive(true)
        #endif
        engine.mainMixerNode.outputVolume = quiet ? 0 : 1
        do { if !engine.isRunning { engine.prepare(); try engine.start() }; return true } catch { trouble = "The sound wouldn't start. Close other music apps and try again."; return false }
    }
    /// one note, now, so you hear what you touch
    func tap(_ lane: Int, _ pitch: Int) {
        guard let p = project, p.lanes.indices.contains(lane), wake() else { return }; if !playing { rest() }; let v = p.lanes[lane].voice, c = core
        Task.detached(priority: .userInitiated) { c.tap(Project.hit(v, pitch, 0.75, at: 0, length: Int(0.35 * Sounds.rate), lane: lane)) }
    }

    /// the whole song as a sound file, mixed as fast as the device can
    func export() async -> URL? {
        guard let p = project else { return nil }; busy = true; defer { busy = false }
        let to = FileManager.default.temporaryDirectory.appendingPathComponent(p.title.replacingOccurrences(of: "/", with: "-") + ".m4a")
        let ok = await Task.detached(priority: .userInitiated) { () -> Bool in
            let c = Core(), r = p.reel(), n = 4096; c.load(r); p.levels(c); c.set(p.tone(r)); c.run(true); try? FileManager.default.removeItem(at: to)
            guard let f = try? AVAudioFile(forWriting: to, settings: [AVFormatIDKey: kAudioFormatMPEG4AAC, AVSampleRateKey: Sounds.rate, AVNumberOfChannelsKey: 2, AVEncoderBitRateKey: 192_000]), let b = AVAudioPCMBuffer(pcmFormat: f.processingFormat, frameCapacity: AVAudioFrameCount(n)), let ch = b.floatChannelData else { return false }
            b.frameLength = AVAudioFrameCount(n); for _ in 0...(r.end + Int(Sounds.rate * 2)) / n { c.render(n, ch[0], ch[1]); do { try f.write(from: b) } catch { return false } }; return true
        }.value
        if !ok { trouble = "The song didn't export. Check there's space on this device." }; return ok ? to : nil
    }

    // ---- writing
    func write(like s: Song, drums: Song?, library: Library, seed: UInt64 = .random(in: 1...999_999)) async -> Bool {
        busy = true; defer { busy = false }
        do {
            let main = try await library.study(s.id); var groove: Study?; if let drums, drums.id != s.id { groove = try await library.study(drums.id) }
            var others: [Study] = []; for x in library.songs.filter({ $0.shelf == s.shelf && $0.id != s.id }).prefix(6) { if let o = try? await library.study(x.id) { others.append(o) } }
            let rest = others, beat = groove, p = await Task.detached(priority: .userInitiated) { () -> Project in var w = Writer(main: main, groove: beat, others: rest, seed: seed); return w.song(like: s.like, groove: beat == nil ? nil : drums?.like) }.value
            open(p); return true
        } catch { trouble = "Couldn't reach the library. Check your connection and try again."; return false }
    }
    func remix(_ s: Song, library: Library) async -> Bool {
        opening = true; defer { opening = false }
        do { open(Project(try await library.study(s.id), song: s)); return true } catch { trouble = "Couldn't open \(s.title). Check your connection and try again."; return false }
    }
    /// the same instrument, another idea
    func again(_ i: Int, library: Library) async {
        guard let p = project, p.lanes.indices.contains(i), let from = p.lanes[i].from, let track = p.lanes[i].track else { return }
        busy = true; defer { busy = false }
        guard let s = try? await library.study(from), s.tracks.indices.contains(track) else { trouble = "Couldn't reach the library. Check your connection and try again."; return }
        let seed = UInt64.random(in: 1...999_999), l = await Task.detached { () -> Lane in var w = Writer(main: s, seed: seed); return w.lane(track, of: s, in: p) }.value
        change { if $0.lanes.indices.contains(i) { $0.lanes[i].notes = l.notes } }
    }

    // ---- tracks
    /// a new track. With a part written for it when somebody in the library plays that sound, empty when nobody does
    func add(_ v: Voice, library: Library, empty: Bool = false) async -> Bool {
        guard let p = project, p.lanes.count < Core.lanes else { return false }; busy = true; defer { busy = false }
        var made: Lane?
        if !empty {
            let mine = Set(p.lanes.compactMap(\.from)), shelf = library.songs.first { mine.contains($0.id) }?.shelf
            var near: [(Study, Int)] = [], spare: [(Study, Int)] = []   // spare: any busy piano or guitar, for sounds few songs use.  Near: nobody plays it? then a part from the same family, on the sound you asked for
            let enough = 32   // some parts only play in one section, which sounds like nothing was added. Keep the busiest, stop at one that really plays
            func keep(_ l: Lane) { if l.notes.count > made?.notes.count ?? 0 { made = l } }
            func part(_ x: Study, _ k: Int) async -> Lane { let seed = UInt64.random(in: 1...999_999); return await Task.detached { () -> Lane in var w = Writer(main: x, seed: seed); return w.lane(k, of: x, in: p) }.value }
            for s in library.songs.shuffled().sorted(by: { ($0.shelf == shelf ? 0 : 1) < ($1.shelf == shelf ? 0 : 1) }).prefix(36) {
                guard let x = try? await library.study(s.id), x.meter == p.meter else { continue }
                if near.count < 6, let k = x.tracks.firstIndex(where: { $0.kind != .lead && ($0.kind == v.kind || (v.kind == .lead && $0.kind == .horns)) && $0.notes.count > 40 }) { near.append((x, k)) }
                if spare.count < 6, let k = x.tracks.firstIndex(where: { ($0.kind == .keys || $0.kind == .guitar) && $0.notes.count > 200 }) { spare.append((x, k)) }
                guard let k = x.tracks.firstIndex(where: { $0.kind != .lead && Voice(gm: $0.gm, kind: $0.kind) == v && $0.notes.count > 40 }) else { continue }
                keep(await part(x, k)); if made?.notes.count ?? 0 >= enough { break }
            }
            for (x, k) in near + (v == .drums ? [] : spare) where made?.notes.count ?? 0 < enough { var l = await part(x, k); l.voice = v; l.kind = v.kind; keep(l) }
        }
        let has = made?.notes.isEmpty == false; var l = has ? made! : Lane(name: v.rawValue, kind: v.kind, voice: v, notes: []); l.name = Self.fresh(v.rawValue, p); l.volume = max(0.35, l.volume)
        change { p in p.lanes.insert(l, at: p.lanes.last?.kind == .drums ? p.lanes.count - 1 : p.lanes.count) }; return has
    }
    private static func fresh(_ n: String, _ p: Project) -> String { var name = n, i = 2; while p.lanes.contains(where: { $0.name == name }) { name = "\(n) \(i)"; i += 1 }; return name }
    func copy(_ i: Int) { change { p in guard p.lanes.indices.contains(i), p.lanes.count < Core.lanes else { return }; var l = p.lanes[i]; l.id = UUID(); l.name = Self.fresh(l.name, p); p.lanes.insert(l, at: i + 1) } }
    func remove(_ i: Int) { change { p in if p.lanes.indices.contains(i) { p.lanes.remove(at: i) } } }
    func rename(_ id: UUID, _ name: String) {
        let n = name.trimmingCharacters(in: .whitespacesAndNewlines); guard !n.isEmpty else { return }
        if project?.id == id { change(notes: false) { $0.title = n } } else if let i = projects.firstIndex(where: { $0.id == id }) { projects[i].title = n; try? JSONEncoder().encode(projects[i]).write(to: place(projects[i]), options: .atomic) }
    }
}

struct Rename: ViewModifier {
    @EnvironmentObject private var band: Band
    @Binding var project: Project?
    @State private var words = ""
    func body(content: Content) -> some View {
        content.alert("Rename song", isPresented: Binding(get: { project != nil }, set: { if !$0 { project = nil } })) {
            TextField("Name", text: $words); Button("Cancel", role: .cancel) {}; Button("Rename") { if let p = project { band.rename(p.id, words) } }
        }.onChange(of: project?.id) { _ in words = project?.title ?? "" }
    }
}
