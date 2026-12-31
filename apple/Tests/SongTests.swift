import XCTest
final class SongTests: XCTestCase {
    private func file(_ n: String) throws -> Data { try Data(contentsOf: XCTUnwrap(Bundle(for: Self.self).url(forResource: n, withExtension: "json"))) }
    func testEverySongReads() throws {
        let songs = try JSONDecoder().decode([Song].self, from: file("index"))
        XCTAssertGreaterThan(songs.count, 30); XCTAssertEqual(Set(songs.map(\.id)).count, songs.count); XCTAssertTrue(songs.allSatisfy { $0.seconds > 100 })
    }
    func testNotesWordsAndParts() throws {
        let s = try JSONDecoder().decode(Score.self, from: file("crows"))
        XCTAssertGreaterThan(s.tracks.count, 3); XCTAssertGreaterThan(s.words.count, 10)
        for t in s.tracks { XCTAssertGreaterThan(t.high, t.low); XCTAssertEqual(t.notes.map(\.start), t.notes.map(\.start).sorted(), t.name) }
        let w = s.words[3]; XCTAssertEqual(s.lines(at: w.start + 0.01).now, w.text); XCTAssertEqual(s.lines(at: -1).now, "")
        XCTAssertEqual(s.part(at: 0), s.parts[0].name)
    }
    func testSearchFindsEveryWord() {
        let s = Song(id: "x", title: "Two Cups Out", like: "Counting Crows", about: "Sad", shelf: "Rock", seconds: 200)
        XCTAssertTrue(s.matches("crows cups")); XCTAssertFalse(s.matches("crows piano")); XCTAssertTrue(s.matches("rock"))
    }
    func testLatest() { let l = [1.0, 2, 3]; XCTAssertEqual(latest(l, 0.5, { $0 }), -1); XCTAssertEqual(latest(l, 2, { $0 }), 1); XCTAssertEqual(latest(l, 9, { $0 }), 2) }
    func testClock() { XCTAssertEqual(clock(65), "1:05"); XCTAssertEqual(clock(.nan), "0:00") }
}
