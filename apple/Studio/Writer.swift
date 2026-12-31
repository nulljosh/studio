// Writes a new song in the style of one you pick. It learns from our own scores: which chord follows which, how each instrument plays, how the tune moves. Then it makes new chords and a new tune, and has the same band play them.
import Foundation

struct Dice: RandomNumberGenerator {
    var s: UInt64; init(_ seed: UInt64) { s = seed &+ 0x9E3779B97F4A7C15 }
    mutating func next() -> UInt64 { s &+= 0x9E3779B97F4A7C15; var z = s; z = (z ^ (z >> 30)) &* 0xBF58476D1CE4E5B9; z = (z ^ (z >> 27)) &* 0x94D049BB133111EB; return z ^ (z >> 31) }
    mutating func chance(_ p: Double) -> Bool { Double.random(in: 0..<1, using: &self) < p }
    mutating func pick<T>(_ list: [T]) -> T? { list.randomElement(using: &self) }
    mutating func pick<T: Hashable>(_ odds: [T: Double], order: (T, T) -> Bool) -> T? {   // sorted first, so the same seed always writes the same song
        let all = odds.sorted { order($0.key, $1.key) }; var x = Double.random(in: 0..<max(1e-9, all.reduce(0) { $0 + $1.value }), using: &self)
        for (k, v) in all { x -= v; if x < 0 { return k } }; return all.last?.key
    }
}

enum Place: String { case intro, verse, chorus, bridge, outro }

struct Writer {
    let main: Study, groove: Study, others: [Study]   // others: the rest of the shelf, listened to a little
    var dice: Dice
    init(main: Study, groove: Study? = nil, others: [Study] = [], seed: UInt64) { self.main = main; self.groove = groove?.meter == main.meter ? groove! : main; self.others = others.filter { $0.meter == main.meter && $0.id != main.id }; dice = Dice(seed) }

    static let form: [(String, Place, Int)] = [("Intro", .intro, 4), ("Verse 1", .verse, 8), ("Chorus 1", .chorus, 8), ("Verse 2", .verse, 8), ("Chorus 2", .chorus, 8), ("Bridge", .bridge, 8), ("Chorus 3", .chorus, 8), ("Outro", .outro, 4)]

    mutating func song(like: String, groove who: String? = nil) -> Project {
        let k = main.key, tonic = (k.tonic + Int.random(in: -3...3, using: &dice) + 12) % 12, scale = Scale(tonic: tonic, minor: k.minor)
        var parts: [Part] = [], chords: [Chord] = [], loops: [Place: [Chord]] = [:], at = 0.0
        // a fast song needs more bars to be a whole song
        let short = Double(Self.form.map(\.2).reduce(0, +) * main.meter) * 60 / main.bpm
        for (name, place, few) in Self.form {
            let bars = (place == .verse && short < 140) || (place == .chorus && short < 100) ? few * 2 : few
            parts.append(Part(name: name, start: at, bars: bars))
            let same: Place = place == .intro || place == .outro ? .verse : place
            if loops[same] == nil { loops[same] = loop(same, scale, not: Array(loops.values)) }
            let l = loops[same]!, long = Double(4 * main.meter)
            for r in 0..<(bars + 3) / 4 { for c in l where Double(r) * long + c.start < Double(bars * main.meter) { var c = c; c.start += at + Double(r) * long; chords.append(c) } }
            at += Double(bars * main.meter)
        }
        let home = chords.first { $0.root == tonic } ?? chords[0]   // the last bar comes home
        chords.removeAll { $0.start >= at - Double(main.meter) }; chords.append(Chord(start: at - Double(main.meter), length: Double(main.meter), root: home.root, bass: home.root, mask: home.mask))
        var p = Project(title: title(), about: "In the style of \(like)" + (who.map { ", drums like \($0)" } ?? ""), bpm: (main.bpm * Double.random(in: 0.95...1.05, using: &dice)).rounded(), meter: main.meter, tonic: tonic, minor: k.minor, parts: parts, chords: chords, lanes: [])
        for (i, t) in main.tracks.enumerated() where t.kind != .drums { p.lanes.append(lane(i, of: main, in: p)) }
        for (i, t) in groove.tracks.enumerated() where t.kind == .drums { p.lanes.append(lane(i, of: groove, in: p)) }
        p.lanes.removeAll { $0.notes.isEmpty }
        return p
    }
    /// one instrument's part, for the chords the project has now
    mutating func lane(_ i: Int, of s: Study, in p: Project) -> Lane {
        let t = s.tracks[i]; var l = Lane(name: t.name, kind: t.kind, voice: Voice(gm: t.gm, kind: t.kind), volume: t.volume, pan: t.pan, notes: [], from: s.id, track: i)
        l.notes = t.kind == .lead ? tune(t, s, p) : t.kind == .drums ? beat(t, s, p) : backing(t, s, p); return l
    }

    // ---- where things are in the song it learns from
    static func place(_ s: Study, _ i: Int) -> Place {
        let n = s.parts[i].name.lowercased(); func has(_ w: String...) -> Bool { w.contains { n.contains($0) } }
        if has("intro") || (i == 0 && !has("verse", "chorus", "hook")) { return .intro }
        if has("outro") || (i == s.parts.count - 1 && i > 2) { return .outro }
        if has("chorus", "hook", "refrain") { return .chorus }
        return has("verse") ? .verse : .bridge
    }
    static func sections(_ s: Study, _ want: Place) -> [Part] {
        let all = s.parts.indices.map { (s.parts[$0], place(s, $0)) }, found = all.filter { $0.1 == want }.map(\.0); if !found.isEmpty { return found }
        let middle = all.filter { $0.1 != .intro && $0.1 != .outro }.map(\.0), pool = middle.isEmpty ? s.parts : middle
        func busy(_ p: Part) -> Double { let to = p.start + Double(p.bars * s.meter); return Double(s.tracks.reduce(0) { $0 + $1.notes.filter { $0.start >= p.start && $0.start < to }.count }) / Double(max(1, p.bars)) }
        switch want {
        case .chorus: return [pool.max { busy($0) < busy($1) }!]
        case .intro: return [s.parts.first!]
        case .outro: return [s.parts.last!]
        case .verse, .bridge: return [pool.min { busy($0) < busy($1) }!]
        }
    }

    // ---- chords
    private struct Step: Hashable { let up, mask: Int; static func before(_ a: Step, _ b: Step) -> Bool { (a.up, a.mask) < (b.up, b.mask) } }
    private mutating func loop(_ place: Place, _ scale: Scale, not used: [[Chord]]) -> [Chord] {
        var next: [Step: [Step: Double]] = [:], first: [Step: Double] = [:], known = Set<[Step]>()
        for (s, weight) in [(main, 5.0)] + others.map({ ($0, 1.0) }) {
            let k = s.key; if k.minor != scale.minor { continue }
            let line = s.chords.map { Step(up: ($0.root - k.tonic + 12) % 12, mask: $0.mask) }
            for (a, b) in zip(line, line.dropFirst()) where a != b { next[a, default: [:]][b, default: 0] += weight }
            if line.count >= 4 { for i in 0...line.count - 4 { known.insert(Array(line[i..<i + 4])) } }
            for p in Self.sections(s, place) { if let c = s.chords.first(where: { $0.start >= p.start - 0.01 }) { first[Step(up: (c.root - k.tonic + 12) % 12, mask: c.mask), default: 0] += weight } }
        }
        // how often this artist changes chord, taken from four bars of the same kind of section
        let from = dice.pick(Self.sections(main, place))!, m = Double(main.meter), start = from.start + Double((0..<max(1, from.bars / 4)).randomElement(using: &dice)! * 4) * m
        var cuts = main.chords.filter { $0.start >= start - 0.01 && $0.start < start + 4 * m - 0.01 }.map { $0.start - start }; if cuts.first != 0 { cuts = [0] + cuts.filter { $0 > 0.1 } }; if cuts.count < 3 { cuts = [0, m, 2 * m, 3 * m] }; if cuts.count > 8 { cuts = (0..<8).map { Double($0) * m / 2 } }
        var best: [Step] = []
        for go in 0..<40 {
            guard let a = dice.pick(first, order: Step.before) else { break }; var line = [a]
            while line.count < cuts.count { guard let odds = next[line.last!], let b = dice.pick(odds, order: Step.before) else { line.append(a); continue }; line.append(b) }
            best = line; let turnsRound = next[line.last!]?[a] != nil, new = line.count < 4 || !(0...line.count - 4).contains { known.contains(Array(line[$0..<$0 + 4])) }, other = !used.contains { $0.map { ($0.root - scale.tonic + 12) % 12 } == line.map(\.up) }
            if Set(line).count >= min(3, cuts.count), other, new || go > 24, turnsRound || go > 30 { break }
        }
        if best.isEmpty { best = scale.minor ? [Step(up: 0, mask: 137), Step(up: 8, mask: 145), Step(up: 3, mask: 145), Step(up: 10, mask: 145)] : [Step(up: 0, mask: 145), Step(up: 9, mask: 137), Step(up: 5, mask: 145), Step(up: 7, mask: 145)]; cuts = [0, m, 2 * m, 3 * m] }
        return best.enumerated().map { i, s in let r = (s.up + scale.tonic) % 12; return Chord(start: cuts[i], length: (i + 1 < cuts.count ? cuts[i + 1] : 4 * m) - cuts[i], root: r, bass: r, mask: s.mask) }
    }

    // ---- the band
    /// the same job in the new chord: a third stays a third, a seventh a seventh
    static func move(_ p: Int, from a: Chord, to b: Chord, _ scale: Scale, bass: Bool) -> Int {
        let up = ((p - a.root) % 12 + 12) % 12; var want = b.root + up
        if bass, p % 12 == a.bass % 12 { want = b.bass } else if a.mask >> up & 1 == 1 { want = b.root + (b.steps.min { abs($0 - up) < abs($1 - up) } ?? 0) } else { want = scale.near(b.root + up) }
        var d = ((want - p) % 12 + 12) % 12; if d > 6 { d -= 12 }; return p + d
    }
    /// two bars at a time from the same kind of section, so the feel carries over but the order is new
    private mutating func walk(_ s: Study, _ p: Project, _ use: (_ source: Double, _ target: Double, _ length: Double, _ index: Int) -> Void) {
        let m = Double(s.meter); var plan: [String: [Double]] = [:], index = 0
        for q in p.parts {
            let place = Self.place(of: q.name), key = q.name.filter { !$0.isNumber }
            if plan[key] == nil {
                let pool = Self.sections(s, place), base = dice.pick(pool)!
                plan[key] = stride(from: 0, to: q.bars, by: 2).map { b in let last = b + 2 >= q.bars, src = last ? base : dice.chance(0.7) ? base : dice.pick(pool)!; return src.start + Double(last ? max(0, src.bars - 2) : 2 * Int.random(in: 0..<max(1, src.bars / 2), using: &dice)) * m }
            }
            for (i, src) in plan[key]!.enumerated() { use(src, q.start + Double(i * 2) * m, min(2, Double(q.bars - i * 2)) * m, index); index += 1 }
        }
    }
    static func place(of name: String) -> Place { let n = name.lowercased(); return n.hasPrefix("intro") ? .intro : n.hasPrefix("outro") ? .outro : n.hasPrefix("chorus") ? .chorus : n.hasPrefix("bridge") ? .bridge : .verse }

    private mutating func backing(_ t: Study.Track, _ s: Study, _ p: Project) -> [Beat] {
        let scale = Scale(tonic: p.tonic, minor: p.minor); var out: [Beat] = []
        let old = { (b: Double) -> Chord in s.chords[max(0, latest(s.chords, b + 0.05, \.start))] }
        walk(s, p) { from, to, long, _ in
            var seen = Set<[Int]>()
            for n in t.notes where n.start >= from - 0.04 && n.start < from + long - 0.04 {
                let at = max(0, to + n.start - from); guard let c = p.chord(at: at + 0.05) else { continue }
                var b = n; b.start = at; b.pitch = Self.move(n.pitch, from: old(n.start), to: c, scale, bass: t.kind == .bass)
                // don't hold a note across a change it doesn't belong to
                if let next = p.chords.first(where: { $0.start > at + 0.1 }), at + b.length > next.start + 0.1, !next.has(b.pitch) { b.length = max(0.1, next.start - at) }
                if seen.insert([Int(at * 24), b.pitch]).inserted { out.append(b) }
            }
        }
        return out.sorted { $0.start < $1.start }
    }
    private mutating func beat(_ t: Study.Track, _ s: Study, _ p: Project) -> [Beat] {
        var out: [Beat] = []; walk(s, p) { from, to, long, _ in for n in t.notes where n.start >= from - 0.04 && n.start < from + long - 0.04 { var b = n; b.start = max(0, to + n.start - from); out.append(b) } }
        return out.sorted { $0.start < $1.start }
    }

    // ---- the tune
    private struct Tap { let at, length, force: Double }
    private mutating func tune(_ t: Study.Track, _ s: Study, _ p: Project) -> [Beat] {
        let k = s.key, from = Scale(tonic: k.tonic, minor: k.minor), scale = Scale(tonic: p.tonic, minor: p.minor), m = Double(s.meter)
        var line: [Beat] = []; for n in t.notes { if let l = line.last, n.start - l.start < 0.06 { if n.pitch > l.pitch { line[line.count - 1] = n } } else { line.append(n) } }   // the top note, where there are two
        guard line.count > 12 else { return backing(t, s, p) }
        var moves: [Int: [Int: Double]] = [:], all: [Int: Double] = [:], before = 0
        for (a, b) in zip(line, line.dropFirst()) where b.start - a.start < 2.5 { let d = max(-6, min(6, from.distance(a.pitch, b.pitch))); moves[before, default: [:]][d, default: 0] += 1; all[d, default: 0] += 1; before = d }
        let sorted = line.map(\.pitch).sorted(), mid = sorted[sorted.count / 2] + p.tonic - k.tonic - (p.tonic - k.tonic > 6 ? 12 : p.tonic - k.tonic < -6 ? -12 : 0), low = sorted[sorted.count / 20] - 2, high = sorted[sorted.count * 19 / 20] + 2
        func rhythm(_ place: Place) -> [Tap]? {   // two bars of how this tune talks
            let two = Self.sections(s, place).flatMap { q in stride(from: 0, to: q.bars - 1, by: 2).map { b -> [Tap] in let a = q.start + Double(b) * m; return line.filter { $0.start >= a - 0.04 && $0.start < a + 2 * m - 0.04 }.map { Tap(at: max(0, $0.start - a), length: $0.length, force: $0.force) } } }.filter { $0.count >= 3 && $0.count <= 22 }
            return dice.pick(two)
        }
        var tunes: [String: [[Tap]]] = [:], shapes: [String: [[Int]]] = [:], out: [Beat] = []
        for q in p.parts {
            let place = Self.place(of: q.name), key = q.name.filter { !$0.isNumber }; if place == .intro || (place == .outro && dice.chance(0.5)) { continue }
            let centre = Double(mid) + (place == .chorus ? 3 : place == .bridge ? 1 : 0), again = tunes[key] != nil
            if !again {
                guard let a = rhythm(place) ?? rhythm(.verse) ?? rhythm(.chorus) else { continue }; let b = rhythm(place) ?? a
                tunes[key] = [a, b, a, b]; func shape(_ n: Int) -> [Int] { var prev = 0, run = 0; return (0..<n).map { _ in var d = dice.pick(moves[prev] ?? all, order: <) ?? 1; if abs(prev) > 2, d.signum() == prev.signum() { d = -d.signum() }; run = d == 0 ? run + 1 : 0; if run > 2 { d = dice.chance(0.5) ? 1 : -1; run = 0 }; prev = d; return d } }
                let one = shape(a.count), two = shape(b.count); var close = two; for i in max(0, close.count - 2)..<close.count { close[i] = [-1, -1, -2, 1][Int.random(in: 0..<4, using: &dice)] }; shapes[key] = [one, two, one, close]
            }
            var pitch = scale.near(Int(centre) + (place == .chorus ? 2 : -1))
            for i in 0..<q.bars / 2 {
                let taps = tunes[key]![i % 4], shape = shapes[key]![i % 4], bar = q.start + Double(i * 2) * m; if i % 2 == 0 { pitch = scale.near(Int(centre)) }
                for (j, x) in taps.enumerated() {
                    let at = bar + x.at; guard let c = p.chord(at: at + 0.05) else { continue }
                    var d = shape[j]; if again, i % 4 == 3, j == taps.count - 1 { d += 1 }
                    let far = Double(pitch) - centre; if abs(far) > 6, Double(d.signum()) == far.sign.value { d = -d }
                    pitch = scale.step(pitch, d); let strong = x.at.truncatingRemainder(dividingBy: 1) < 0.08 || x.length >= 0.9, last = j == taps.count - 1
                    if strong || last, !c.has(pitch) { pitch = (1...4).lazy.flatMap { [pitch - $0, pitch + $0] }.first { c.has($0) } ?? pitch }
                    while pitch > high { pitch -= 12 }; while pitch < low { pitch += 12 }
                    out.append(Beat(start: at, length: last ? max(x.length, 0.8) : x.length, pitch: pitch, force: x.force))
                }
            }
        }
        for i in out.indices.dropLast() where out[i].start + out[i].length > out[i + 1].start { out[i].length = max(0.08, out[i + 1].start - out[i].start) }   // one note at a time
        return out
    }

    private mutating func title() -> String {
        let a = ["Second", "Borrowed", "Kitchen", "Sunday", "Quiet", "Paper", "Late", "Porch", "Spare", "Winter", "Corner", "Window", "Empty", "Yellow", "Back Road", "Laundromat"], b = ["Kettle", "Ladder", "Radio", "Coat", "Key", "Bus", "Postcard", "Light", "Chair", "Umbrella", "Map", "Garden", "Parade", "Weather", "Sandwich", "Neighbours"]
        return "\(dice.pick(a)!) \(dice.pick(b)!)"
    }
}
private extension FloatingPointSign { var value: Double { self == .plus ? 1 : -1 } }
