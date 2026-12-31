// A project, opened: every instrument on its own track, with a mute, a solo and a volume. Press a track to change its notes.
import SwiftUI

@MainActor struct Desk: View {
    @EnvironmentObject private var band: Band
    @EnvironmentObject private var library: Library
    @Environment(\.dismiss) private var dismiss
    @State private var editing: Int? = Rehearsal.edit
    @State private var bar = 32.0
    @State private var file: Sent?
    @State private var follow = -1
    @State private var naming: Project?
    private struct Sent: Identifiable { let url: URL; var id: URL { url } }
    private let ruler = 32.0
    var body: some View {
        GeometryReader { g in
            let side = g.size.width > 700 ? 248.0 : 124.0
            VStack(spacing: 0) {
                if let p = band.project { tracks(p, side, row: tall(g.size.height, p.lanes.count)); AskBar(); transport(p, wide: g.size.width > 700) }
            }
        }
        .foregroundStyle(.white).background(Color.deck.ignoresSafeArea()).environment(\.colorScheme, .dark).dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .navigationTitle(band.project?.title ?? "")
        #if os(iOS)
        .navigationBarTitleDisplayMode(.inline).toolbarBackground(Color.deck, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar).toolbarColorScheme(.dark, for: .navigationBar)
        #else
        .toolbarBackground(Color.deck, for: .windowToolbar).toolbarBackground(.visible, for: .windowToolbar).toolbarColorScheme(.dark, for: .windowToolbar)
        #endif
        .toolbar {
            ToolbarItemGroup(placement: .primaryAction) {
                Button { naming = band.project } label: { Label("Rename", systemImage: "pencil") }
                Button { band.undo() } label: { Label("Undo", systemImage: "arrow.uturn.backward") }.disabled(!band.canUndo).keyboardShortcut("z")
                if let file { ShareLink(item: file.url) { Label("Share the song", systemImage: "square.and.arrow.up") } }
                else { Button { Task { if let u = await band.export() { file = Sent(url: u) } } } label: { if band.busy { ProgressView().controlSize(.small) } else { Label("Make a sound file", systemImage: "waveform.badge.plus") } }.disabled(band.busy) }
            }
        }
        .modifier(Rename(project: $naming))
        .onChange(of: band.project?.changed) { _ in file = nil }
        .modifier(Editor(open: Binding(get: { editing != nil && band.project?.lanes.indices.contains(editing ?? -1) == true }, set: { if !$0 { editing = nil } }), lane: editing))
        .alert("Something went wrong", isPresented: Binding(get: { band.trouble != nil }, set: { if !$0 { band.trouble = nil } })) { Button("OK") {} } message: { Text(band.trouble ?? "") }
        .onAppear { band.shown = true }.onDisappear { band.close() }
    }

    /// Tracks grow to fill a big screen, and scroll on a small one
    private func tall(_ height: Double, _ count: Int) -> Double {
        let room: Double = height - 144 - ruler - 48
        return max(72, min(128, (room / Double(max(1, count)) - 2).rounded(.down)))
    }
    private func tracks(_ p: Project, _ side: Double, row: Double) -> some View {
        let beat = bar / Double(p.meter), wide = p.beats * beat
        return ScrollView(.vertical) {
            HStack(alignment: .top, spacing: 0) {
                VStack(spacing: 0) {
                    Color.clear.frame(height: ruler)
                    ForEach(Array(p.lanes.enumerated()), id: \.element.id) { i, l in Head(i: i, lane: l, wide: side > 200) { editing = i }.frame(width: side, height: row).background(l.kind.colour.opacity(0.13)).padding(.bottom, 2).contextMenu { Button("Copy track") { band.copy(i) }; Button("Delete track", role: .destructive) { band.remove(i) } } }
                    Menu {
                        ForEach(Voice.allCases) { v in Button(v.rawValue) { Task { _ = await band.add(v, library: library) } } }
                    } label: { Label("Add track", systemImage: "plus").font(.footnote.weight(.semibold)) }.menuStyle(.borderlessButton).fixedSize().foregroundStyle(.white).padding(.horizontal, 12).frame(width: side, height: 48, alignment: .leading).disabled(band.busy)
                }.frame(width: side)
                ScrollViewReader { scroll in
                    ScrollView(.horizontal, showsIndicators: false) {
                        ZStack(alignment: .topLeading) {
                            VStack(spacing: 0) {
                                Ruler(project: p, bar: bar).frame(width: wide, height: ruler).contentShape(Rectangle()).gesture(DragGesture(minimumDistance: 0).onEnded { band.seek(($0.location.x / beat).rounded(.down)) }).accessibilityLabel("Sections of the song")
                                ForEach(Array(p.lanes.enumerated()), id: \.element.id) { i, l in
                                    Strip(lane: l, beat: beat, meter: p.meter, dim: p.loudness(l) == 0).equatable().frame(width: wide, height: row).background(l.kind.colour.opacity(0.13)).padding(.bottom, 2).contentShape(Rectangle()).onTapGesture { editing = i }
                                        .accessibilityElement().accessibilityLabel("\(l.name), \(l.notes.count) notes").accessibilityHint("Opens the notes").accessibilityAddTraits(.isButton)
                                }
                            }
                            HStack(spacing: 0) { ForEach(0..<max(1, p.bars / 4), id: \.self) { Color.clear.frame(width: bar * 4, height: 1).id($0) } }
                            TimelineView(.animation(minimumInterval: 1 / 60, paused: !band.playing)) { _ in Rectangle().fill(.white).frame(width: 2).offset(x: band.beat * beat - 1) }.allowsHitTesting(false).accessibilityHidden(true)
                        }.frame(width: wide)
                    }
                    .onReceive(Timer.publish(every: 0.25, on: .main, in: .common).autoconnect()) { _ in
                        guard band.playing else { return }; let at = Int(band.beat / Double(p.meter) / 4); if at != follow { follow = at; withAnimation(.easeOut(duration: 0.2)) { scroll.scrollTo(at, anchor: .leading) } }
                    }
                }
            }
        }
    }

    private func transport(_ p: Project, wide: Bool) -> some View {
        HStack(spacing: wide ? 24 : 12) {
            Button { band.seek(0); follow = -1 } label: { Image(systemName: "backward.end.fill").font(.title3).frame(width: 44, height: 44).contentShape(Rectangle()) }.buttonStyle(.plain).accessibilityLabel("Back to the start")
            Button { band.toggle() } label: { Image(systemName: band.playing ? "pause.fill" : "play.fill").font(.title2).foregroundStyle(Color.deck).frame(width: 56, height: 56).background(Kind.lead.colour, in: Circle()) }.buttonStyle(.plain).accessibilityLabel(band.playing ? "Pause" : "Play")
            TimelineView(.periodic(from: .now, by: 0.2)) { _ in
                VStack(alignment: .leading, spacing: 0) { Text(clock(band.beat * 60 / p.bpm)).font(.headline.monospacedDigit()); Text(p.part(at: band.beat)?.name ?? "").font(.footnote).foregroundStyle(Color.deckSoft).lineLimit(1) }.frame(minWidth: 64, alignment: .leading)
            }
            Spacer(minLength: 0)
            if wide { HStack(spacing: 8) { Image(systemName: "minus.magnifyingglass").foregroundStyle(Color.deckSoft).accessibilityHidden(true); Slider(value: $bar, in: 16...64).frame(width: 120).accessibilityLabel("Zoom") } }
            HStack(spacing: 0) {
                Button { band.change { $0.bpm = max(40, $0.bpm - 2) } } label: { Image(systemName: "minus").frame(width: 40, height: 44).contentShape(Rectangle()) }.accessibilityLabel("Slower")
                VStack(spacing: 0) { Text("\(Int(p.bpm))").font(.headline.monospacedDigit()); Text("tempo").font(.caption2).foregroundStyle(Color.deckSoft) }.frame(minWidth: 40).accessibilityElement(children: .combine)
                Button { band.change { $0.bpm = min(220, $0.bpm + 2) } } label: { Image(systemName: "plus").frame(width: 40, height: 44).contentShape(Rectangle()) }.accessibilityLabel("Faster")
            }.buttonStyle(.plain).background(.white.opacity(0.08), in: Capsule())
        }.padding(.horizontal, 16).padding(.vertical, 8).background(Color.deck)
    }
}

/// The notes fill the screen on iPhone and iPad, so dragging a note down never closes them. A Mac shows them in a sheet
@MainActor private struct Editor: ViewModifier {
    @Binding var open: Bool
    let lane: Int?
    func body(content: Content) -> some View {
        #if os(iOS)
        content.fullScreenCover(isPresented: $open) { notes }
        #else
        content.sheet(isPresented: $open) { notes }
        #endif
    }
    @ViewBuilder private var notes: some View { if let lane { Notes(lane: lane).fontDesign(.rounded).tint(Color("AccentColor")) } }
}

@MainActor private struct Head: View {
    @EnvironmentObject private var band: Band
    let i: Int, lane: Lane, wide: Bool, open: () -> Void
    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            Button(action: open) { Text(lane.name).font(.footnote.weight(.semibold)).foregroundStyle(lane.kind.colour).lineLimit(1).minimumScaleFactor(0.8).frame(maxWidth: .infinity, minHeight: 24, alignment: .leading).contentShape(Rectangle()) }.buttonStyle(.plain).accessibilityHint("Opens the notes")
            HStack(spacing: 4) {
                key("M", lane.muted, .init(hex: 0xff5f52), "Mute \(lane.name)") { $0.lanes[i].muted.toggle() }
                key("S", lane.solo, Kind.lead.colour, "Solo \(lane.name)") { $0.lanes[i].solo.toggle() }
                if wide { Volume(i: i, lane: lane).padding(.leading, 8) }
            }
        }.padding(.horizontal, 12)
    }
    private func key(_ t: String, _ on: Bool, _ colour: Color, _ name: String, _ act: @escaping (inout Project) -> Void) -> some View {
        Button { band.change(notes: false, act) } label: { Text(t).font(.footnote.bold()).foregroundStyle(on ? Color.deck : .white).frame(width: 40, height: 28).background(on ? colour : .white.opacity(0.14), in: RoundedRectangle(cornerRadius: 8, style: .continuous)).padding(.vertical, 8).contentShape(Rectangle()) }
            .buttonStyle(.plain).accessibilityLabel(name).accessibilityAddTraits(on ? .isSelected : [])
    }
}

@MainActor struct Volume: View {
    @EnvironmentObject private var band: Band
    let i: Int, lane: Lane
    @State private var before: Project?
    var body: some View {
        Slider(value: Binding(get: { lane.volume }, set: { v in band.change(keep: false, notes: false) { $0.lanes[i].volume = v } }), in: 0...1) { on in if on { before = band.project } else if let b = before { band.remember(b); before = nil } }
            .tint(lane.kind.colour).accessibilityLabel("Volume of \(lane.name)").accessibilityValue("\(Int(lane.volume * 100)) percent")
    }
}

private struct Ruler: View {
    let project: Project, bar: Double
    var body: some View {
        Canvas { pen, size in
            for b in 0...project.bars { let x = Double(b) * bar; pen.fill(Path(CGRect(x: x, y: b % 4 == 0 ? 20 : 26, width: 1, height: 12)), with: .color(.white.opacity(b % 4 == 0 ? 0.4 : 0.2))) }
            for p in project.parts { let x = p.start / Double(project.meter) * bar, box = CGRect(x: x + 1, y: 2, width: Double(p.bars) * bar - 2, height: 18); pen.fill(Path(roundedRect: box, cornerRadius: 5), with: .color(.white.opacity(0.1))); var c = pen; c.clip(to: Path(box)); c.draw(Text(p.name).font(.system(size: 11, weight: .semibold, design: .rounded)).foregroundColor(.white), at: CGPoint(x: x + 8, y: 11), anchor: .leading) }
        }
    }
}

private struct Strip: View, Equatable {
    let lane: Lane, beat: Double, meter: Int, dim: Bool
    var body: some View {
        Canvas { pen, size in
            for b in stride(from: 0.0, to: size.width, by: beat * Double(meter) * 4) { pen.fill(Path(CGRect(x: b, y: 0, width: 1, height: size.height)), with: .color(.white.opacity(0.1))) }
            guard let low = lane.notes.map(\.pitch).min(), let top = lane.notes.map(\.pitch).max() else { return }
            let high = max(top, low + 8), thick = max(2.5, min(6, (size.height - 12) / Double(high - low + 1))); var all = Path()
            for n in lane.notes { all.addRoundedRect(in: CGRect(x: n.start * beat, y: 6 + (size.height - 12 - thick) * (1 - Double(n.pitch - low) / Double(high - low)), width: max(2, n.length * beat - 1), height: thick), cornerSize: CGSize(width: 1.5, height: 1.5)) }
            pen.fill(all, with: .color(lane.kind.colour.opacity(dim ? 0.25 : 0.9)))
        }
    }
}
