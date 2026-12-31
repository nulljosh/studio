// Changes you ask for in words: "make the chorus bigger", "drums like Kanye", "sadder". The plain words are read right here. On a device with Apple's own model, that model first turns looser wording into plain ones. Nothing is sent anywhere.
import Foundation

enum Wish: Equatable {
    case tempo(Double), key(Int), mood(minor: Bool)
    case loud(Set<Int>, Double), mute(Set<Int>, Bool), solo(Set<Int>), voice(Set<Int>, Voice), take(Set<Int>)
    case size(String?, Double), drop(Set<Int>, String), drums(String), song(String), add(Voice)
}

enum Ask {
    private static let parts = ["intro", "verse", "chorus", "hook", "bridge", "outro"]
    private static let sounds: [(String, Voice)] = [("electric piano", .keys), ("rhodes", .keys), ("synth bass", .synthBass), ("808", .synthBass), ("acoustic", .acoustic), ("electric guitar", .electric), ("loud guitar", .crunch), ("distort", .crunch), ("vibraphone", .bells), ("vibes", .bells), ("bells", .bells), ("piano", .piano), ("organ", .organ), ("strings", .strings), ("violin", .strings), ("choir", .choir), ("voices", .choir), ("brass", .brass), ("horn", .brass), ("trumpet", .brass), ("sax", .reed), ("flute", .flute), ("synth", .lead), ("guitar", .acoustic), ("bass", .bass)]

    /// the instruments a sentence is about
    static func lanes(_ t: String, _ p: Project) -> Set<Int> {
        let named = p.lanes.indices.filter { t.contains(p.lanes[$0].name.lowercased()) }; if !named.isEmpty { return Set(named) }
        let kinds: [(Kind, [String])] = [(.drums, ["drum", "beat", "percussion"]), (.bass, ["bass", "808"]), (.guitar, ["guitar"]), (.keys, ["piano", "keys", "keyboard", "organ", "rhodes"]), (.voices, ["voice", "choir", "singing", "vocal"]), (.horns, ["horn", "brass", "trumpet", "sax"]), (.bells, ["bell", "vibes"]), (.lead, ["lead", "melody", "tune", "solo guitar"])]
        var out = Set<Int>(); for (k, words) in kinds where words.contains(where: t.contains) { out.formUnion(p.lanes.indices.filter { p.lanes[$0].kind == k }) }
        for (w, v) in sounds where t.contains(w) { out.formUnion(p.lanes.indices.filter { p.lanes[$0].voice == v }) }
        return out
    }
    /// artist: finds an artist in the library from a few words
    static func read(_ text: String, _ p: Project, artist: (String) -> String?) -> [Wish] {
        text.lowercased().replacingOccurrences(of: ", and ", with: ",").replacingOccurrences(of: " and then ", with: ",").replacingOccurrences(of: " then ", with: ",").components(separatedBy: CharacterSet(charactersIn: ",.;\n")).flatMap { s -> [Wish] in
            // "drums louder and bass quieter" is two wishes, "drums and bass louder" is one
            let adding = s.trimmingCharacters(in: .whitespaces).hasPrefix("add "), bits = s.components(separatedBy: " and ").map { adding && !$0.contains("add ") ? "add " + $0 : $0 }, each = bits.map { one($0, p, artist) }; return bits.count > 1 && each.allSatisfy { !$0.isEmpty } ? each.flatMap { $0 } : one(s, p, artist)
        }
    }
    private static func one(_ t: String, _ p: Project, _ artist: (String) -> String?) -> [Wish] {
        func has(_ w: String...) -> Bool { w.contains(where: t.contains) }
        let who = lanes(t, p), part = parts.first(where: t.contains).map { $0 == "hook" ? "chorus" : $0 }, much = has("much", "way ", "a lot") ? 2.0 : has("a bit", "a little", "slightly") ? 0.5 : 1
        if let r = t.range(of: " like ") ?? t.range(of: "in the style of "), let a = artist(String(t[r.upperBound...])) { return [has("drum", "beat") ? .drums(a) : .song(a)] }
        if has("add "), !has("more ", "notes") { if has("drum", "beat") { return [.add(.drums)] }; if let v = sounds.first(where: { t.contains($0.0) })?.1 { return [.add(v)] } }
        if let n = t.split(whereSeparator: { !$0.isNumber }).compactMap({ Double($0) }).first(where: { (40...220).contains($0) }), has("bpm", "tempo", "beats") { return [.tempo(n)] }
        if has("faster", "speed up", "quicker", "upbeat") { return [.tempo((p.bpm * (1 + 0.08 * much)).rounded())] }; if has("slower", "slow ", "slow down") { return [.tempo((p.bpm * (1 - 0.08 * much)).rounded())] }
        if has("sad", "darker", "minor", "moody") { return [.mood(minor: true)] }; if has("happ", "brighter", "major", "cheer") { return [.mood(minor: false)] }
        if who.isEmpty || has("key"), has("higher", "key up", "up a") { return [.key(Int(2 * max(1, much)))] }; if who.isEmpty || has("key"), has("lower", "key down", "down a") { return [.key(-Int(2 * max(1, much)))] }
        if !who.isEmpty {
            if has("new take", "another", "different", "rewrite", "redo", "new ", "change the") && !has(" to a", " into ") { return [.take(who)] }
            for word in [" into a ", " into ", " to a ", " to an ", " to ", " as a ", " with a ", " with "] { if let r = t.range(of: word) {   // "change the piano to an organ"
                let after = String(t[r.upperBound...]), before = lanes(String(t[..<r.lowerBound]), p).filter { p.lanes[$0].kind != .drums }; if let v = sounds.first(where: { after.contains($0.0) })?.1, !before.isEmpty { return [.voice(before, v)] } } }
            if has("unmute", "bring back", "put back") { return [.mute(who, false)] }
            if has("only", "just the", "solo") { return [.solo(who)] }
            if has("remove", "without", "no ", "mute", "take out", "drop", "lose", "get rid", "cut the") { return part.map { [.drop(who, $0)] } ?? [.mute(who, true)] }
            if has("loud", "up", "more", "bigger") { return [.loud(who, 1 + 0.3 * much)] }; if has("quiet", "soft", "down", "less", "smaller") { return [.loud(who, 1 - 0.28 * much)] }
        }
        if has("bigger", "louder", "huge", "more energy", "harder", "fuller") { return [.size(part, much)] }; if has("smaller", "quieter", "softer", "calmer", "gentler") { return [.size(part, -much)] }
        return []
    }
}

extension Project {
    /// carries out a wish that needs nothing from the library. Says what it did
    mutating func grant(_ w: Wish) -> String {
        func names(_ s: Set<Int>) -> String { s.count > 2 ? "\(s.count) instruments" : s.sorted().map { lanes[$0].name }.joined(separator: " and ") }
        switch w {
        case .tempo(let b): bpm = max(40, min(220, b)); return "Tempo is now \(Int(bpm))"
        case .key(let n):
            for i in lanes.indices where lanes[i].kind != .drums { for j in lanes[i].notes.indices { lanes[i].notes[j].pitch = max(12, min(115, lanes[i].notes[j].pitch + n)) } }
            for i in chords.indices { chords[i].root = (chords[i].root + n + 12) % 12; chords[i].bass = (chords[i].bass + n + 12) % 12 }; tonic = (tonic + n + 12) % 12; return n > 0 ? "Moved up" : "Moved down"
        case .mood(let m):
            guard m != minor else { return m ? "It's already in a sad key" : "It's already in a happy key" }
            // the third, sixth and seventh steps are what make a key sad or happy
            let t = tonic, swap: (Int) -> Int = { p in let s = ((p - t) % 12 + 12) % 12; return m ? ([4, 9, 11].contains(s) ? p - 1 : p) : ([3, 8, 10].contains(s) ? p + 1 : p) }
            for i in lanes.indices where lanes[i].kind != .drums { for j in lanes[i].notes.indices { lanes[i].notes[j].pitch = swap(lanes[i].notes[j].pitch) } }
            for i in chords.indices { let c = chords[i], r = swap(c.root + 12); chords[i].root = r % 12; chords[i].bass = swap(c.bass + 12) % 12; chords[i].mask = c.steps.reduce(0) { $0 | 1 << (((swap(c.root + 12 + $1) - r) % 12 + 12) % 12) } }
            minor = m; bpm = (bpm * (m ? 0.95 : 1.05)).rounded(); return m ? "Now in a sad key, and a little slower" : "Now in a happy key, and a little faster"
        case .loud(let s, let x): for i in s { lanes[i].volume = max(0.05, min(1, lanes[i].volume * x)) }; return "\(names(s)) \(x > 1 ? "up" : "down")"
        case .mute(let s, let on): for i in s { lanes[i].muted = on }; return "\(names(s)) \(on ? "off" : "back on")"
        case .solo(let s): for i in lanes.indices { lanes[i].solo = s.contains(i) }; return "Just \(names(s))"
        case .voice(let s, let v): let n = names(s); for i in s { lanes[i].voice = v }; return "\(n) played on \(v.rawValue.lowercased())"
        case .drop(let s, let part): let n = names(s); for q in parts where q.name.lowercased().hasPrefix(part) { let end = q.start + Double(q.bars * meter); for i in s { lanes[i].notes.removeAll { $0.start >= q.start - 0.05 && $0.start < end - 0.05 } } }; return "No \(n.lowercased()) in the \(part)"
        case .size(let part, let x):
            for q in parts where part == nil || q.name.lowercased().hasPrefix(part!) {
                let end = q.start + Double(q.bars * meter), here: (Beat) -> Bool = { $0.start >= q.start - 0.05 && $0.start < end - 0.05 }
                for i in lanes.indices {
                    for j in lanes[i].notes.indices where here(lanes[i].notes[j]) { lanes[i].notes[j].force = max(0.15, min(1, lanes[i].notes[j].force * (1 + 0.18 * x))) }
                    if x > 0, part != nil {   // bigger is also wider: the chords get a higher copy, the drums a crash and a hit on every beat
                        if [.keys, .guitar, .voices].contains(lanes[i].kind) { let more = lanes[i].notes.filter { n in here(n) && n.pitch < 72 && !lanes[i].notes.contains { $0.start == n.start && $0.pitch == n.pitch + 12 } }.map { n -> Beat in var n = n; n.pitch += 12; n.force *= 0.6; return n }; lanes[i].notes += more }
                        if lanes[i].kind == .drums { for b in stride(from: q.start, to: end, by: 1) { if (b - q.start).truncatingRemainder(dividingBy: Double(4 * meter)) == 0 { lanes[i].notes.append(Beat(start: b, length: 1, pitch: 49, force: 0.8)) }; if !lanes[i].notes.contains(where: { abs($0.start - b) < 0.05 && [35, 36, 38, 40].contains($0.pitch) }) { lanes[i].notes.append(Beat(start: b, length: 0.2, pitch: 36, force: 0.75)) } } }
                        lanes[i].notes.sort { $0.start < $1.start }
                    }
                }
            }
            return "\(part.map { "The \($0) is" } ?? "It's") \(x > 0 ? "bigger" : "gentler") now"
        case .take, .drums, .song, .add: return ""
        }
    }
}
