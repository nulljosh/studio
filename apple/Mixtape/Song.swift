// What a song is: its card in the list, and the real notes behind it.
import SwiftUI

struct Song: Codable, Identifiable, Hashable {
    let id, title, like: String
    let about, shelf: String?
    let seconds: Double
    var credit: String { "In the style of \(like)" }
    var page: URL { URL(string: "https://mixtape.jaybulb.com/?song=\(id)")! }
    func matches(_ words: String) -> Bool {
        words.split(separator: " ").allSatisfy { w in [title, like, about ?? "", shelf ?? ""].contains { $0.localizedStandardContains(w) } }
    }
}

/// The same eight colours GarageBand and the site use, one for each kind of instrument.
enum Kind: String, Codable, CaseIterable {
    case lead, voices, guitar, keys, bells, horns, bass, drums
    var colour: Color {
        switch self {
        case .lead: Color(hex: 0xffd33d); case .voices: Color(hex: 0xff7eb6); case .guitar: Color(hex: 0xff9a3d); case .keys: Color(hex: 0xc6e84f)
        case .bells: Color(hex: 0x9be8ff); case .horns: Color(hex: 0x2fd0b8); case .bass: Color(hex: 0x4d9bff); case .drums: Color(hex: 0xff5f52)
        }
    }
}

struct Note { let start, length: Double; let pitch: Int }
struct Track: Identifiable { let id: Int; let name: String; let kind: Kind; let notes: [Note]; let low, high: Int; let longest: Double }

/// Everything that moves while a song plays. Times are in seconds.
struct Score: Decodable {
    struct Part { let start: Double; let name: String }
    struct Line { let start, end: Double; let text: String }
    let tracks: [Track], parts: [Part], words: [Line]

    private struct RawTrack: Decodable { let name: String; let kind: Kind; let notes: [Double] }
    private enum Keys: CodingKey { case tracks, parts, words }
    init(from decoder: Decoder) throws {
        let c = try decoder.container(keyedBy: Keys.self), order = Kind.allCases
        let raw = try c.decode([RawTrack].self, forKey: .tracks).sorted { order.firstIndex(of: $0.kind)! < order.firstIndex(of: $1.kind)! }
        tracks = raw.enumerated().map { i, t in
            let notes = stride(from: 0, to: t.notes.count - 2, by: 3).map { Note(start: t.notes[$0] / 100, length: t.notes[$0 + 1] / 100, pitch: Int(t.notes[$0 + 2])) }
            let low = notes.map(\.pitch).min() ?? 60
            return Track(id: i, name: t.name, kind: t.kind, notes: notes, low: low, high: max(notes.map(\.pitch).max() ?? 66, low + 6), longest: notes.map(\.length).max() ?? 0)
        }
        var list = try c.nestedUnkeyedContainer(forKey: .parts), p: [Part] = []
        while !list.isAtEnd { var x = try list.nestedUnkeyedContainer(); p.append(Part(start: try x.decode(Double.self) / 100, name: try x.decode(String.self))) }
        parts = p
        var lines = try c.nestedUnkeyedContainer(forKey: .words), w: [Line] = []
        while !lines.isAtEnd { var x = try lines.nestedUnkeyedContainer(); w.append(Line(start: try x.decode(Double.self) / 100, end: try x.decode(Double.self) / 100, text: try x.decode(String.self))) }
        words = w
    }
    func part(at t: Double) -> String { parts.isEmpty ? "" : parts[max(0, latest(parts, t, \.start))].name }
    /// the line being sung now, and the one coming up in the next twelve seconds
    func lines(at t: Double) -> (now: String, next: String) {
        let i = latest(words, t, \.start), now = i >= 0 && t < words[i].end ? words[i].text : ""
        guard i + 1 < words.count, words[i + 1].start - t < 12 else { return (now, "") }
        return (now, words[i + 1].text)
    }
}

/// The last entry that has started, found by halving. -1 when nothing has.
func latest<T>(_ list: [T], _ t: Double, _ start: (T) -> Double) -> Int {
    var lo = 0, hi = list.count
    while lo < hi { let m = (lo + hi) / 2; if start(list[m]) <= t { lo = m + 1 } else { hi = m } }
    return lo - 1
}
func clock(_ s: Double) -> String { let n = Int(max(0, s.isFinite ? s : 0)); return "\(n / 60):" + String(format: "%02d", n % 60) }

extension Color {
    init(hex: UInt32) { self.init(red: Double(hex >> 16 & 255) / 255, green: Double(hex >> 8 & 255) / 255, blue: Double(hex & 255) / 255) }
    static let deck = Color(hex: 0x14161d), deckLine = Color(hex: 0x323746), deckSoft = Color(hex: 0xa8afbf)
}
