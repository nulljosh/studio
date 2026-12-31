// A song you are making: a few instruments, each with its notes, a volume, a mute and a solo. Times are in beats.
import Foundation

struct Beat: Codable, Equatable { var start, length: Double; var pitch: Int; var force: Double }

struct Chord: Codable, Equatable {
    var start, length: Double; var root, bass, mask: Int   // mask: which of the twelve steps above the root are in the chord
    var steps: [Int] { (0..<12).filter { mask >> $0 & 1 == 1 } }
    func has(_ pitch: Int) -> Bool { mask >> (((pitch - root) % 12 + 12) % 12) & 1 == 1 }
}
struct Part: Codable, Equatable { var name: String; var start: Double; var bars: Int }

/// What an instrument sounds like. All of them are worked out in Sounds.swift, so there is nothing to download.
enum Voice: String, Codable, CaseIterable, Identifiable {
    case piano = "Piano", keys = "Electric piano", organ = "Organ", acoustic = "Acoustic guitar", electric = "Electric guitar", crunch = "Loud guitar", bass = "Bass guitar", synthBass = "Synth bass"
    case strings = "Strings", choir = "Choir", brass = "Brass", reed = "Sax", flute = "Flute", lead = "Synth lead", pad = "Soft synth", bells = "Vibraphone", drums = "Drums"
    var id: String { rawValue }
    /// the colour a new track of this sound gets
    var kind: Kind {
        switch self {
        case .piano, .keys, .organ: return .keys
        case .acoustic, .electric, .crunch: return .guitar
        case .bass, .synthBass: return .bass
        case .strings, .choir, .pad: return .voices
        case .brass, .reed, .flute: return .horns
        case .lead: return .lead
        case .bells: return .bells
        case .drums: return .drums
        }
    }
    init(gm: Int, kind: Kind) {
        switch (kind, gm) {
        case (.drums, _): self = .drums
        case (_, 0..<4): self = .piano; case (_, 4..<8): self = .keys; case (_, 8..<16): self = .bells; case (_, 16..<24): self = .organ
        case (_, 24..<26): self = .acoustic; case (_, 26..<29): self = .electric; case (_, 29..<32): self = .crunch; case (_, 32..<36): self = .bass; case (_, 36..<40): self = .synthBass
        case (_, 40..<52): self = .strings; case (_, 52..<55): self = .choir; case (_, 55..<64): self = .brass; case (_, 64..<72): self = .reed; case (_, 72..<80): self = .flute; case (_, 80..<88): self = .lead
        default: self = .pad
        }
    }
}

struct Lane: Codable, Equatable, Identifiable {
    var id = UUID(); var name: String; var kind: Kind; var voice: Voice; var volume = 0.7, pan = 0.0; var muted = false, solo = false; var notes: [Beat]
    var from: String?, track: Int?   // the song and the instrument it learned from, for another take
}

struct Project: Codable, Equatable, Identifiable {
    var id = UUID(); var title, about: String; var bpm: Double; var meter: Int; var tonic = 0; var minor = false
    var parts: [Part]; var chords: [Chord]; var lanes: [Lane]; var made = Date(), changed = Date()
    var bars: Int { parts.map(\.bars).reduce(0, +) }
    var beats: Double { Double(bars * meter) }
    var seconds: Double { beats * 60 / bpm }
    func part(at beat: Double) -> Part? { parts.last { $0.start <= beat + 0.001 } }
    func chord(at beat: Double) -> Chord? { let i = latest(chords, beat + 0.02, \.start); return i >= 0 ? chords[i] : chords.first }
    /// silent lanes stay silent, and one solo quiets the rest
    func loudness(_ l: Lane) -> Double { l.muted || (!l.solo && lanes.contains(where: \.solo)) ? 0 : l.volume }
}

/// One of our songs, as the site hands it out: the score in beats.
struct Study: Decodable {
    struct Track { let name: String; let kind: Kind; let gm: Int; let pan, mix: Double; let notes: [Beat]
        var volume: Double { min(1, max(0.12, 0.62 * pow(10, (kind == .lead ? max(2.5, mix) : mix) / 20))) }
    }
    let id: String; let bpm: Double; let meter: Int; let parts: [Part]; let chords: [Chord]; let tracks: [Track]
    private struct Raw: Decodable { let id: String; let bpm: Double; let meter: Int; let parts: [Part]; let chords: [Chord]; let tracks: [Row] }
    private struct Row: Decodable { let name: String; let kind: Kind; let gm: Int; let pan, mix: Double; let notes: [Double] }
    init(from decoder: Decoder) throws {
        let r = try Raw(from: decoder), t = 96.0
        id = r.id; bpm = r.bpm; meter = r.meter
        parts = r.parts.map { Part(name: $0.name, start: $0.start / t, bars: $0.bars) }
        chords = r.chords.map { Chord(start: $0.start / t, length: $0.length / t, root: $0.root, bass: $0.bass, mask: $0.mask) }
        let order = Kind.allCases
        tracks = r.tracks.map { x in
            Track(name: x.name, kind: x.kind, gm: x.gm, pan: x.pan, mix: x.mix, notes: stride(from: 0, to: x.notes.count - 3, by: 4).map { Beat(start: x.notes[$0] / t, length: x.notes[$0 + 1] / t, pitch: Int(x.notes[$0 + 2]), force: x.notes[$0 + 3] / 127) })
        }.sorted { order.firstIndex(of: $0.kind)! < order.firstIndex(of: $1.kind)! }
    }
    /// the key: the scale most of the chords fit, leaning on where the song starts and ends
    var key: (tonic: Int, minor: Bool) {
        var best = (score: -1.0, tonic: 0, minor: false)
        for minor in [false, true] { for k in 0..<12 {
            let scale = Scale(tonic: k, minor: minor); var s = 0.0
            for c in chords { s += c.length * Double(c.steps.filter { scale.has(c.root + $0) }.count) / Double(max(1, c.steps.count)); if c.root == k, minor == (c.mask >> 3 & 1 == 1) { s += c.length * 0.6 } }
            for c in [chords.first, chords.last].compactMap({ $0 }) where c.root == k && minor == (c.mask >> 3 & 1 == 1) { s += 6 }
            if s > best.score { best = (s, k, minor) }
        } }
        return (best.tonic, best.minor)
    }
}

struct Scale {
    let tonic: Int, minor: Bool
    var steps: [Int] { minor ? [0, 2, 3, 5, 7, 8, 10] : [0, 2, 4, 5, 7, 9, 11] }
    func has(_ pitch: Int) -> Bool { steps.contains(((pitch - tonic) % 12 + 12) % 12) }
    func near(_ pitch: Int) -> Int { for d in 0..<7 { if has(pitch - d) { return pitch - d }; if has(pitch + d) { return pitch + d } }; return pitch }
    /// so many steps up or down the scale
    func step(_ pitch: Int, _ n: Int) -> Int { var p = near(pitch), left = abs(n); while left > 0 { p += n.signum(); if has(p) { left -= 1 } }; return p }
    func distance(_ a: Int, _ b: Int) -> Int { var n = 0, p = near(a); let to = near(b); while p != to { p += (to - p).signum(); if has(p) { n += (to > a ? 1 : -1) } }; return n }
}

extension Project {
    /// one of our own songs, opened up
    init(_ s: Study, song: Song) {
        let k = s.key
        self.init(title: song.title, about: "Remix. \(song.credit)", bpm: s.bpm, meter: s.meter, tonic: k.tonic, minor: k.minor, parts: s.parts, chords: s.chords,
                  lanes: s.tracks.enumerated().map { i, t in Lane(name: t.name, kind: t.kind, voice: Voice(gm: t.gm, kind: t.kind), volume: t.volume, pan: t.pan, notes: t.notes, from: s.id, track: i) })
    }
}
