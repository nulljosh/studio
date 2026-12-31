// The real notes going by, one row for each instrument.
import SwiftUI

@MainActor struct Roll: View {
    @EnvironmentObject private var player: Player
    @Environment(\.accessibilityReduceMotion) private var still
    private let span = 7.0, head = 0.3   // seconds on screen, and where "now" sits
    var body: some View {
        TimelineView(.animation(minimumInterval: 1 / 60, paused: !player.playing)) { _ in
            let now = player.now, score = player.score
            Canvas { pen, size in if let score { draw(score, now, &pen, size) } }
        }
        .contentShape(Rectangle())
        .onTapGesture { player.toggle() }
        .accessibilityElement()
        .accessibilityLabel(player.score.map { "The notes of the song, played by " + $0.tracks.map(\.name).joined(separator: ", ") } ?? "Loading the notes")
        .accessibilityAddTraits(.isImage)
    }
    private func draw(_ score: Score, _ now: Double, _ pen: inout GraphicsContext, _ size: CGSize) {
        let from = still ? (now / span).rounded(.down) * span : now - span * head, to = from + span, gap = 3.0   // with Reduce Motion the page turns instead of sliding
        let row = (size.height - gap * Double(score.tracks.count - 1)) / Double(max(1, score.tracks.count)), x = { (t: Double) -> Double in (t - from) / span * Double(size.width) }
        for t in score.tracks {
            let top = Double(t.id) * (row + gap), colour = t.kind.colour
            pen.fill(Path(CGRect(x: 0, y: top, width: size.width, height: row)), with: .color(colour.opacity(0.13)))
            let thick = max(2.5, min(6, (row - 8) / Double(t.high - t.low + 1))); var i = latest(t.notes, to, \.start)
            while i >= 0 {
                let n = t.notes[i]; i -= 1
                if n.start + t.longest < from { break }
                if n.start + n.length < from { continue }
                let on = n.start <= now && now < n.start + max(n.length, 0.12)
                let y = top + 4 + (row - 8 - thick) * (1 - Double(n.pitch - t.low) / Double(t.high - t.low))
                let box = CGRect(x: x(n.start), y: y, width: max(3, x(n.start + n.length) - x(n.start) - 1), height: thick)
                pen.fill(Path(roundedRect: box, cornerRadius: thick / 2), with: .color(on ? .white : colour.opacity(n.start < now ? 0.38 : 0.78)))
            }
        }
        pen.fill(Path(CGRect(x: x(now) - 1, y: 0, width: 2, height: size.height)), with: .color(.white))
        for t in score.tracks {   // names sit on a dark tab, so notes never run through them
            let top = Double(t.id) * (row + gap), name = pen.resolve(Text(t.name).font(.system(size: 12, weight: .semibold, design: .rounded)).foregroundColor(t.kind.colour)), s = name.measure(in: size), tall = min(20, row - 2)
            pen.fill(Path(roundedRect: CGRect(x: 8, y: top + (row - tall) / 2, width: s.width + 16, height: tall), cornerRadius: 6), with: .color(.deck.opacity(0.82)))
            pen.draw(name, at: CGPoint(x: 16 + s.width / 2, y: top + row / 2))
        }
    }
}
