// The player: what is on, its notes, its words, and the buttons.
import AVKit
import SwiftUI

@MainActor struct Cover: View {
    @EnvironmentObject private var library: Library
    private let id: String, small: Bool, radius: CGFloat
    @State private var picture: Picture?
    init(id: String, small: Bool = true, radius: CGFloat = 12) { self.id = id; self.small = small; self.radius = radius }   // other files draw covers, so the initializer has to be theirs to call
    var body: some View {
        Color.primary.opacity(0.08).aspectRatio(1, contentMode: .fit)
            .overlay { if let picture { Image(picture: picture).resizable().scaledToFill().transition(.opacity) } }
            .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
            .task(id: id) { picture = nil; let p = await library.cover(id, small: small); if !Task.isCancelled { withAnimation(.easeOut(duration: 0.2)) { picture = p } } }
            .accessibilityHidden(true)
    }
}

@MainActor struct Deck: View {
    @EnvironmentObject private var player: Player
    @EnvironmentObject private var library: Library
    private let close: (() -> Void)?
    init(close: (() -> Void)? = nil) { self.close = close }
    /// beside the songs on an iPad it stops below the clock and battery, which are black there and would vanish
    private var under: Edge.Set {
        #if os(iOS)
        return close == nil ? [.bottom, .horizontal] : .all
        #else
        return .all
        #endif
    }
    var body: some View {
        VStack(spacing: 0) {
            if let close {
                Button(action: close) { Image(systemName: "chevron.down").font(.body.weight(.semibold)).frame(width: 44, height: 44).contentShape(Rectangle()) }
                    .buttonStyle(.plain).accessibilityLabel("Close the player")
                    .frame(maxWidth: .infinity, alignment: .leading).padding(.horizontal, 8)
            }
            if let song = player.song {
                HStack(spacing: 16) {
                    Cover(id: song.id).frame(width: 72, height: 72)
                    VStack(alignment: .leading, spacing: 4) {
                        Text(song.title).font(.title3.bold()).lineLimit(2).minimumScaleFactor(0.8)
                        Text(song.credit).font(.subheadline).foregroundStyle(Color.deckSoft).lineLimit(2)
                    }.accessibilityElement(children: .combine).accessibilityAddTraits(.isHeader)
                    Spacer(minLength: 0)
                }.padding(.horizontal, 16).padding(.bottom, 16).padding(.top, close == nil ? 16 : 0)
                Roll().frame(minHeight: 96, maxHeight: .infinity)
                Words(about: song.about ?? "").padding(.horizontal, 16).padding(.vertical, 12)
                Controls(song: song)
            } else {
                Spacer(); Text("Pick a song").font(.title3.bold()); Spacer()
            }
        }
        .foregroundStyle(.white)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Color.deck.ignoresSafeArea(edges: under))
        .environment(\.colorScheme, .dark)
        .dynamicTypeSize(...DynamicTypeSize.accessibility2)
    }
}

@MainActor private struct Words: View {
    @EnvironmentObject private var player: Player
    let about: String
    var body: some View {
        TimelineView(.periodic(from: .now, by: 0.1)) { _ in
            let l = player.score?.lines(at: player.now) ?? ("", ""), idle = !player.playing && player.now < 0.5
            VStack(spacing: 4) {
                Text(player.problem ?? (l.0.isEmpty ? " " : l.0)).font(.title3.bold()).lineLimit(2, reservesSpace: false).minimumScaleFactor(0.7)
                Text(idle ? about : l.1.isEmpty ? " " : l.1).font(.subheadline).foregroundStyle(Color.deckSoft).lineLimit(2).minimumScaleFactor(0.8)
            }.multilineTextAlignment(.center).frame(maxWidth: .infinity, minHeight: 64)
        }.accessibilityElement(children: .combine)
    }
}

@MainActor private struct Controls: View {
    @EnvironmentObject private var player: Player
    @EnvironmentObject private var library: Library
    @EnvironmentObject private var band: Band
    let song: Song
    @State private var drag: Double?
    var body: some View {
        VStack(spacing: 8) {
            TimelineView(.periodic(from: .now, by: 0.25)) { _ in
                let t = drag ?? player.now
                VStack(spacing: 4) {
                    Slider(value: Binding(get: { min(t, song.seconds) }, set: { drag = $0 }), in: 0...song.seconds) { editing in if !editing, let d = drag { player.seek(d); drag = nil } }
                        .tint(Kind.lead.colour).labelsHidden()
                        .accessibilityLabel("Place in the song").accessibilityValue("\(clock(t)) of \(clock(song.seconds))")
                    HStack { Text(clock(t)); Spacer(); Text(player.score?.part(at: t) ?? ""); Spacer(); Text(clock(song.seconds)) }
                        .font(.footnote.monospacedDigit()).foregroundStyle(Color.deckSoft).accessibilityHidden(true)
                }
            }
            HStack(spacing: 0) {
                round("shuffle", player.shuffle ? "Shuffle is on" : "Shuffle is off", size: .body, tint: player.shuffle ? Kind.lead.colour : .deckSoft) { player.shuffle.toggle(); player.objectWillChange.send() }
                Spacer()
                round("backward.fill", "Previous song", size: .title2) { player.back() }
                Spacer()
                Button { player.toggle() } label: {
                    Image(systemName: player.playing ? "pause.fill" : "play.fill").font(.title).foregroundStyle(Color.deck).frame(width: 64, height: 64).background(Kind.lead.colour, in: Circle())
                }.buttonStyle(.plain).accessibilityLabel(player.playing ? "Pause" : "Play")
                Spacer()
                round("forward.fill", "Next song", size: .title2) { player.next() }
                Spacer()
                ShareLink(item: song.page, subject: Text(song.title), message: Text("\(song.title). \(song.credit).")) { Image(systemName: "square.and.arrow.up").font(.body.weight(.semibold)).foregroundStyle(Color.deckSoft).frame(width: 44, height: 44).contentShape(Rectangle()) }
                    .buttonStyle(.plain).accessibilityLabel("Share this song")
            }
            HStack {
                KeepButton(song: song).font(.footnote.weight(.semibold)).foregroundStyle(Color.deckSoft)
                Spacer()
                Button { player.pause(); Task { _ = await band.remix(song, library: library); if let t = band.trouble { library.trouble = t } } } label: { Label("Remix", systemImage: "slider.horizontal.3").frame(minHeight: 44).contentShape(Rectangle()) }.buttonStyle(.plain).font(.footnote.weight(.semibold)).foregroundStyle(Color.deckSoft).disabled(band.busy)
                #if os(iOS)
                Spacer()
                AirPlay().frame(width: 44, height: 44).accessibilityLabel("Play on another speaker")
                #endif
            }.frame(minHeight: 44)
        }.padding(.horizontal, 16).padding(.bottom, 8)
    }
    private func round(_ icon: String, _ name: String, size: Font, tint: Color = .white, act: @escaping () -> Void) -> some View {
        Button(action: act) { Image(systemName: icon).font(size.weight(.semibold)).foregroundStyle(tint).frame(width: 44, height: 44).contentShape(Rectangle()) }.buttonStyle(.plain).accessibilityLabel(name)
    }
}

@MainActor struct KeepButton: View {
    @EnvironmentObject private var library: Library
    let song: Song
    var body: some View {
        if library.fetching.contains(song.id) { Label("Downloading", systemImage: "arrow.down.circle.dotted") }
        else if library.kept.contains(song.id) { Button { library.forget(song) } label: { Label("Remove download", systemImage: "checkmark.circle.fill").frame(minHeight: 44).contentShape(Rectangle()) }.buttonStyle(.plain) }
        else { Button { Task { await library.keep(song) } } label: { Label("Download", systemImage: "arrow.down.circle").frame(minHeight: 44).contentShape(Rectangle()) }.buttonStyle(.plain) }
    }
}

#if os(iOS)
@MainActor private struct AirPlay: UIViewRepresentable {
    func makeUIView(context: Context) -> AVRoutePickerView { let v = AVRoutePickerView(); v.tintColor = UIColor(Color.deckSoft); v.activeTintColor = UIColor(Kind.lead.colour); v.prioritizesVideoDevices = false; return v }
    func updateUIView(_ v: AVRoutePickerView, context: Context) {}
}
#endif
