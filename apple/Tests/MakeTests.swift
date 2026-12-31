import XCTest
final class MakeTests: XCTestCase {
    private func study(_ n: String) throws -> Study { try JSONDecoder().decode(Study.self, from: Data(contentsOf: XCTUnwrap(Bundle(for: Self.self).url(forResource: "score-" + n, withExtension: "json")))) }
    private let song = Song(id: "crows", title: "Two Cups Out", like: "Counting Crows", about: nil, shelf: nil, seconds: 200)

    func testASongOpensAsAProject() throws {
        let s = try study("crows"), p = Project(s, song: song)
        XCTAssertEqual(p.lanes.count, s.tracks.count); XCTAssertEqual(p.lanes.first?.kind, .lead); XCTAssertEqual(p.lanes.last?.voice, .drums)
        XCTAssertGreaterThan(p.bars, 40); XCTAssertTrue(p.lanes.allSatisfy { !$0.notes.isEmpty })
    }
    func testANewSongIsWhole() throws {
        let s = try study("crows")
        for seed in 1...12 as ClosedRange<UInt64> {
            var w = Writer(main: s, seed: seed); let p = w.song(like: "Counting Crows"), end = p.beats + 0.01
            XCTAssertEqual(p.chords.first?.start, 0)
            for (a, b) in zip(p.chords, p.chords.dropFirst()) { XCTAssertEqual(a.start + a.length, b.start, accuracy: 0.05, "seed \(seed)") }
            for l in p.lanes {
                XCTAssertGreaterThan(l.notes.count, 8, "\(l.name), seed \(seed)")
                XCTAssertTrue(l.notes.allSatisfy { $0.start >= 0 && $0.start < end && $0.length > 0 && (12...115).contains($0.pitch) }, "\(l.name), seed \(seed)")
            }
            let bass = try XCTUnwrap(p.lanes.first { $0.kind == .bass }), on = bass.notes.filter { p.chord(at: $0.start + 0.05)!.has($0.pitch) }.count
            XCTAssertGreaterThan(Double(on) / Double(bass.notes.count), 0.6, "seed \(seed)")
        }
    }
    func testTheSameSeedWritesTheSameSong() throws {
        let s = try study("crows"); var a = Writer(main: s, seed: 5), b = Writer(main: s, seed: 5), c = Writer(main: s, seed: 6)
        let x = a.song(like: ""), y = b.song(like: ""), z = c.song(like: "")
        XCTAssertEqual(x.lanes.map(\.notes), y.lanes.map(\.notes)); XCTAssertNotEqual(x.lanes[0].notes, z.lanes[0].notes)
    }
    func testTheTuneIsNew() throws {   // never eight notes in a row from the song it learned from
        let s = try study("crows"); func moves(_ n: [Beat]) -> [Int] { zip(n, n.dropFirst()).map { $1.pitch - $0.pitch } }
        func runs(_ m: [Int]) -> Set<[Int]> { m.count < 10 ? [] : Set((0...m.count - 10).map { Array(m[$0..<$0 + 10]) }) }
        var w = Writer(main: s, seed: 3); let p = w.song(like: ""); XCTAssertTrue(runs(moves(s.tracks[0].notes)).isDisjoint(with: runs(moves(p.lanes[0].notes))))
    }
    func testMuteAndSolo() throws {
        var p = Project(try study("crows"), song: song); p.lanes[1].solo = true
        XCTAssertEqual(p.loudness(p.lanes[0]), 0); XCTAssertGreaterThan(p.loudness(p.lanes[1]), 0); p.lanes[1].muted = true; XCTAssertEqual(p.loudness(p.lanes[1]), 0)
    }
    func testItMakesASound() throws {
        var p = Project(try study("crows"), song: song); func peak() -> Float {
            let c = Core(); c.load(p.reel()); p.levels(c); c.run(true); var l = [Float](repeating: 0, count: 1024), r = l, top: Float = 0
            for _ in 0..<400 { c.render(1024, &l, &r); top = max(top, l.map(abs).max()!); XCTAssertTrue(l.allSatisfy(\.isFinite)) }; return top }
        XCTAssertGreaterThan(peak(), 0.1); for i in p.lanes.indices { p.lanes[i].muted = true }; XCTAssertLessThan(peak(), 0.001)
    }
    func testAProjectSaves() throws { let p = Project(try study("crows"), song: song); XCTAssertEqual(try JSONDecoder().decode(Project.self, from: JSONEncoder().encode(p)), p) }

    func testItReadsWishes() throws {
        let p = Project(try study("crows"), song: song), who: (String) -> String? = { $0.contains("kanye") ? "kanye" : nil }; func read(_ t: String) -> [Wish] { Ask.read(t, p, artist: who) }
        let drums = Set(p.lanes.indices.filter { p.lanes[$0].kind == .drums }), bass = Set(p.lanes.indices.filter { p.lanes[$0].kind == .bass }), piano = Set(p.lanes.indices.filter { p.lanes[$0].name == "Piano" })
        XCTAssertEqual(read("Make the chorus bigger"), [.size("chorus", 1)]); XCTAssertEqual(read("drums like Kanye"), [.drums("kanye")]); XCTAssertEqual(read("sadder"), [.mood(minor: true)])
        XCTAssertEqual(read("turn the bass up and the drums down"), [.loud(bass, 1.3), .loud(drums, 0.72)]); XCTAssertEqual(read("tempo 120"), [.tempo(120)])
        XCTAssertEqual(read("remove the drums in the bridge"), [.drop(drums, "bridge")]); XCTAssertEqual(read("change the piano to an organ"), [.voice(piano, .organ)]); XCTAssertEqual(read("different bass"), [.take(bass)]); XCTAssertEqual(read("purple elephant"), []); XCTAssertEqual(read("add strings"), [.add(.strings)]); XCTAssertEqual(read("add a sax and some drums"), [.add(.reed), .add(.drums)])
    }
    func testWishesComeTrue() throws {
        let p = Project(try study("crows"), song: song); var q = p; _ = q.grant(.mood(minor: true)); XCTAssertTrue(q.minor)
        let s = Scale(tonic: q.tonic, minor: true), n = q.lanes[0].notes; XCTAssertGreaterThan(Double(n.filter { s.has($0.pitch) }.count) / Double(n.count), 0.95)
        XCTAssertGreaterThan(Double(n.filter { q.chord(at: $0.start + 0.05)!.has($0.pitch) }.count) / Double(n.count), 0.7)
        q = p; _ = q.grant(.size("chorus", 1)); XCTAssertGreaterThan(q.lanes.map(\.notes.count).reduce(0, +), p.lanes.map(\.notes.count).reduce(0, +))
        q = p; _ = q.grant(.key(2)); _ = q.grant(.key(-2)); XCTAssertEqual(p.lanes, q.lanes)
    }
}
