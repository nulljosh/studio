// The notes of one instrument, a few bars at a time. Press an empty square to add a note, drag a note to move it, drag its end to make it longer.
import SwiftUI

@MainActor struct Notes: View {
    @EnvironmentObject private var band: Band
    @EnvironmentObject private var library: Library
    @Environment(\.dismiss) private var dismiss
    let lane: Int
    @State private var page = 0
    @State private var chosen: Int?
    @State private var grab: Grab?
    @State private var snap = 0.25
    @State private var turned = false
    private struct Grab { let index: Int, first: Beat, before: Project; let end: Bool, new: Bool; var moved = false }
    private static let drumNames = [35: "Kick", 36: "Kick", 37: "Rim", 38: "Snare", 39: "Clap", 40: "Snare", 41: "Low tom", 42: "Hi-hat", 43: "Low tom", 44: "Hat foot", 45: "Mid tom", 46: "Open hat", 47: "Mid tom", 48: "High tom", 49: "Crash", 50: "High tom", 51: "Ride", 53: "Ride bell", 54: "Tambourine", 56: "Cowbell", 57: "Crash", 70: "Shaker", 82: "Shaker"]
    private static let names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

    var body: some View {
        if let p = band.project, p.lanes.indices.contains(lane) {
            let l = p.lanes[lane]
            NavigationStack {
                GeometryReader { g in
                    let bars = g.size.width > 700 ? 4 : 2, pages = max(1, (p.bars + bars - 1) / bars), at = min(page, pages - 1)
                    VStack(spacing: 0) {
                        grid(p, l, from: Double(at * bars * p.meter), beats: Double(bars * p.meter)).padding(.bottom, 8)
                        turn(p, at: at, pages: pages, bars: bars); tools(l)
                    }.onAppear { if !turned { turned = true; page = Int(Rehearsal.edit != nil ? 6 : band.beat / Double(p.meter)) / bars } }
                }
                .foregroundStyle(.white).background(Color.deck.ignoresSafeArea())
                #if os(iOS)
                .navigationTitle(l.name).navigationBarTitleDisplayMode(.inline).toolbarBackground(Color.deck, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
                #endif
                .toolbar {
                    #if os(iOS)
                    ToolbarItem(placement: .confirmationAction) { Button("Done") { dismiss() } }
                    ToolbarItemGroup(placement: .topBarLeading) { undo; bin }
                    #endif
                }
                #if os(macOS)
                .safeAreaInset(edge: .top, spacing: 0) {   // a Mac sheet has no bar of its own for these
                    HStack(spacing: 16) { Text(l.name).font(.headline).foregroundStyle(l.kind.colour); Spacer(); undo; bin; Button("Done") { dismiss() }.keyboardShortcut(.defaultAction) }.foregroundStyle(.white).padding(.horizontal, 16).frame(height: 48).background(Color.deck)
                }
                #endif
            }
            .environment(\.colorScheme, .dark).dynamicTypeSize(...DynamicTypeSize.xxxLarge)
            #if os(macOS)
            .frame(width: 960, height: 640)
            #endif
        }
    }
    private var undo: some View { Button { band.undo(); chosen = nil } label: { Label("Undo", systemImage: "arrow.uturn.backward") }.disabled(!band.canUndo).keyboardShortcut("z") }
    private var bin: some View { Button { remove() } label: { Label("Delete note", systemImage: "trash") }.disabled(chosen == nil).keyboardShortcut(.delete, modifiers: []) }
    private func remove() { guard let c = chosen else { return }; chosen = nil; band.change { if $0.lanes[lane].notes.indices.contains(c) { $0.lanes[lane].notes.remove(at: c) } } }

    /// the pitches down the side, highest first. Drums only show the ones a kit has
    private func rows(_ l: Lane) -> [Int] {
        if l.kind == .drums { return Set(l.notes.map(\.pitch) + [36, 38, 42, 46, 49]).sorted(by: >) }
        let low: Int = l.notes.map(\.pitch).min() ?? 57, high = l.notes.map(\.pitch).max() ?? 69, pad: Int = max(2, (18 - (high - low)) / 2)
        let bottom: Int = max(12, low - pad), top: Int = min(108, high + pad); return stride(from: top, through: bottom, by: -1).map { $0 }
    }
    private func grid(_ p: Project, _ l: Lane, from: Double, beats: Double) -> some View {
        let list = rows(l), side = l.kind == .drums ? 80.0 : 40.0, scale = Scale(tonic: p.tonic, minor: p.minor)
        return GeometryReader { g in
            let high = g.size.height / Double(list.count), wide = (g.size.width - side) / beats
            ZStack(alignment: .topLeading) {
                Canvas { pen, size in
                    for (i, pitch) in list.enumerated() {
                        let y = Double(i) * high, black = [1, 3, 6, 8, 10].contains(pitch % 12)
                        pen.fill(Path(CGRect(x: side, y: y, width: size.width - side, height: high - 1)), with: .color(l.kind == .drums ? .white.opacity(i % 2 == 0 ? 0.05 : 0.08) : scale.has(pitch) ? l.kind.colour.opacity(pitch % 12 == p.tonic ? 0.2 : 0.1) : .white.opacity(0.03)))
                        if l.kind == .drums { pen.draw(Text(Self.drumNames[pitch] ?? "Hit \(pitch)").font(.system(size: 11, weight: .medium, design: .rounded)).foregroundColor(.white.opacity(0.8)), at: CGPoint(x: 8, y: y + high / 2), anchor: .leading) }
                        else { pen.fill(Path(CGRect(x: 0, y: y, width: side - 2, height: high - 1)), with: .color(.white.opacity(black ? 0.16 : 0.85))); if high > 9, pitch % 12 == 0 || high > 20 { pen.draw(Text("\(Self.names[pitch % 12])\(pitch / 12 - 1)").font(.system(size: 10, weight: .semibold, design: .rounded)).foregroundColor(black ? .white : .black), at: CGPoint(x: side - 6, y: y + high / 2), anchor: .trailing) } }
                    }
                    for s in 0...Int(beats * 4) { let b = Double(s) / 4, bar = b.truncatingRemainder(dividingBy: Double(p.meter)) == 0, whole = s % 4 == 0; if bar || whole || wide > 60 { pen.fill(Path(CGRect(x: side + b * wide, y: 0, width: bar ? 2 : 1, height: size.height)), with: .color(.white.opacity(bar ? 0.35 : whole ? 0.16 : 0.07))) } }
                    var area = pen; area.clip(to: Path(CGRect(x: side, y: 0, width: size.width - side, height: size.height)))
                    for (i, n) in l.notes.enumerated() where n.start + n.length > from && n.start < from + beats {
                        guard let r = list.firstIndex(of: n.pitch) else { continue }
                        let x: CGFloat = side + (n.start - from) * wide, y: CGFloat = CGFloat(r) * high + 1, w: CGFloat = max(6, n.length * wide - 1), h: CGFloat = max(3, high - 3)
                        let shape = Path(roundedRect: CGRect(x: x, y: y, width: w, height: h), cornerRadius: min(4, high / 3))
                        area.fill(shape, with: .color(i == chosen ? .white : l.kind.colour.opacity(0.45 + 0.55 * n.force))); if i == chosen { area.stroke(shape, with: .color(l.kind.colour), lineWidth: 2) }
                    }
                    for c in p.chords where c.start >= from - 0.01 && c.start < from + beats && l.kind != .drums { area.draw(Text(Self.names[c.root] + (c.mask >> 3 & 1 == 1 ? "m" : "")).font(.system(size: 12, weight: .bold, design: .rounded)).foregroundColor(.white.opacity(0.75)), at: CGPoint(x: side + (c.start - from) * wide + 6, y: 10), anchor: .leading) }
                }
                TimelineView(.animation(minimumInterval: 1 / 60, paused: !band.playing)) { _ in let x = band.beat - from; Rectangle().fill(.white).frame(width: 2).offset(x: side + x * wide - 1).opacity(x >= 0 && x <= beats ? 1 : 0) }.allowsHitTesting(false)
            }
            .contentShape(Rectangle())
            .gesture(DragGesture(minimumDistance: 0).onChanged { drag($0, p, l, list, from, side, high, wide) }.onEnded { _ in drop() })
            .accessibilityElement().accessibilityLabel("Notes of \(l.name)").accessibilityHint("Drag to move a note")
        }
    }
    private func drag(_ d: DragGesture.Value, _ p: Project, _ l: Lane, _ list: [Int], _ from: Double, _ side: Double, _ high: Double, _ wide: Double) {
        let row = max(0, min(list.count - 1, Int(d.location.y / high))), beat = from + (d.startLocation.x - side) / wide
        guard let g = grab else {
            let first = max(0, min(list.count - 1, Int(d.startLocation.y / high))), pitch = list[first]
            if d.startLocation.x < side { band.tap(lane, pitch); grab = Grab(index: -1, first: Beat(start: 0, length: 0, pitch: pitch, force: 0), before: p, end: false, new: false); return }
            // a finger is wide: look a little around the spot too
            let slack = 6 / wide, near = l.notes.indices.filter { l.notes[$0].pitch == pitch && beat >= l.notes[$0].start - slack && beat <= l.notes[$0].start + max(l.notes[$0].length, 6 / wide) + slack }.last
            if let i = near { let n = l.notes[i]; chosen = i; band.tap(lane, pitch); grab = Grab(index: i, first: n, before: p, end: n.length * wide > 24 && beat > n.start + n.length - 12 / wide, new: false) }
            else { let n = Beat(start: max(0, (beat / snap).rounded(.down) * snap), length: max(snap, l.kind == .drums ? 0.1 : snap), pitch: pitch, force: 0.75), i = l.notes.firstIndex { $0.start > n.start } ?? l.notes.count
                band.change(keep: false) { $0.lanes[lane].notes.insert(n, at: i) }; chosen = i; band.tap(lane, pitch); grab = Grab(index: i, first: n, before: p, end: true, new: true) }
            return
        }
        guard g.index >= 0, abs(d.translation.width) > 4 || abs(d.translation.height) > 4 else { if g.index < 0, list[row] != g.first.pitch { band.tap(lane, list[row]); grab = Grab(index: -1, first: Beat(start: 0, length: 0, pitch: list[row], force: 0), before: p, end: false, new: false) }; return }
        let shift = (d.translation.width / wide / snap).rounded() * snap; var n = g.first
        if g.end { n.length = max(snap / 2, n.length + shift) } else { n.start = max(0, min(p.beats - n.length, n.start + shift)); n.pitch = list[row] }
        guard l.notes.indices.contains(g.index), l.notes[g.index] != n else { return }; if l.notes[g.index].pitch != n.pitch { band.tap(lane, n.pitch) }
        grab?.moved = true; band.change(keep: false) { $0.lanes[lane].notes[g.index] = n }
    }
    private func drop() {
        guard let g = grab else { return }; grab = nil; guard g.index >= 0, g.moved || g.new else { return }; band.remember(g.before)
        guard let mine = band.project?.lanes[lane].notes[g.index] else { return }
        band.change(keep: false) { $0.lanes[lane].notes.sort { $0.start < $1.start } }; chosen = band.project?.lanes[lane].notes.firstIndex(of: mine)
    }

    private func turn(_ p: Project, at: Int, pages: Int, bars: Int) -> some View {
        HStack(spacing: 8) {
            Button { page = max(0, at - 1); chosen = nil } label: { Image(systemName: "chevron.left").frame(width: 44, height: 44).contentShape(Rectangle()) }.disabled(at == 0).accessibilityLabel("Earlier bars")
            VStack(spacing: 0) { Text(p.part(at: Double(at * bars * p.meter))?.name ?? "").font(.subheadline.weight(.semibold)); Text("Bars \(at * bars + 1) to \(min(p.bars, (at + 1) * bars))").font(.footnote).foregroundStyle(Color.deckSoft) }.frame(maxWidth: .infinity)
            Button { if band.playing { band.stop() } else { band.seek(Double(at * bars * p.meter)); band.play() } } label: { Image(systemName: band.playing ? "pause.fill" : "play.fill").foregroundStyle(Color.deck).frame(width: 44, height: 44).background(Kind.lead.colour, in: Circle()) }.accessibilityLabel(band.playing ? "Pause" : "Play from here")
            Button { page = min(pages - 1, at + 1); chosen = nil } label: { Image(systemName: "chevron.right").frame(width: 44, height: 44).contentShape(Rectangle()) }.disabled(at == pages - 1).accessibilityLabel("Later bars")
        }.buttonStyle(.plain).padding(.horizontal, 8)
    }
    private func tools(_ l: Lane) -> some View {
        VStack(spacing: 8) {
            ViewThatFits(in: .horizontal) { buttons(l, tight: false); buttons(l, tight: true) }
            HStack(spacing: 8) { Image(systemName: "speaker.wave.2.fill").foregroundStyle(Color.deckSoft).accessibilityHidden(true); Volume(i: lane, lane: l) }
        }.font(.subheadline.weight(.semibold)).padding(.horizontal, 16).padding(.vertical, 12)
    }
    @ViewBuilder private func tag(_ name: String, _ icon: String, tight: Bool) -> some View {
        if tight { Label(name, systemImage: icon).labelStyle(.iconOnly).frame(width: 44, height: 44).contentShape(Rectangle()) } else { Label(name, systemImage: icon) }
    }
    /// tight: a phone has no room for every word, so two of the buttons are only pictures there
    private func buttons(_ l: Lane, tight: Bool) -> some View {
            HStack(spacing: tight ? 4 : 12) {
                if l.kind != .drums { Menu { Picker("Instrument", selection: Binding(get: { l.voice }, set: { v in band.change { $0.lanes[lane].voice = v } })) { ForEach(Voice.allCases.filter { $0 != .drums }) { Text($0.rawValue).tag($0) } } } label: { Label(l.voice.rawValue, systemImage: "pianokeys").lineLimit(1) }.fixedSize(horizontal: !tight, vertical: true) }
                Menu { Picker("Grid", selection: $snap) { Text("Beat").tag(1.0); Text("Half beat").tag(0.5); Text("Quarter beat").tag(0.25); Text("Triplet").tag(1.0 / 3) } } label: { tag(snap == 1 ? "Beat" : snap == 0.5 ? "Half" : snap == 0.25 ? "Quarter" : "Triplet", "square.grid.3x3", tight: tight) }.fixedSize()
                Menu { Button("Copy track") { band.copy(lane); dismiss() }; Button("Clear notes") { chosen = nil; band.change { $0.lanes[lane].notes = [] } }; Button("Delete track", role: .destructive) { dismiss(); band.remove(lane) } } label: { tag("Track", "ellipsis.circle", tight: tight) }.fixedSize()
                Spacer(minLength: 0)
                if l.from != nil { Button { chosen = nil; Task { await band.again(lane, library: library) } } label: { Label("New take", systemImage: "dice").lineLimit(1).fixedSize() }.buttonStyle(.borderedProminent).foregroundStyle(Color("OnAccent")).disabled(band.busy) }
            }
    }
}
