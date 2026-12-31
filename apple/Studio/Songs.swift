// The wall of covers, with search and shelves.
import SwiftUI

@MainActor struct Songs: View {
    @EnvironmentObject private var library: Library
    @EnvironmentObject private var player: Player
    @AppStorage("shelf") private var shelf = ""
    @State private var look = ""
    @ScaledMetric(relativeTo: .subheadline) private var tile: CGFloat = 156
    private var found: [Song] { library.songs.filter { (shelf.isEmpty || $0.shelf == shelf) && (look.isEmpty || $0.matches(look)) } }
    var body: some View {
        let list = found
        ScrollView {
            if library.shelves.count > 1 {
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: 8) { chip("All", ""); ForEach(library.shelves, id: \.self) { chip($0, $0) } }.padding(.horizontal, 16)
                }.padding(.vertical, 8)
            }
            if let t = library.trouble { Label(t, systemImage: "wifi.slash").font(.subheadline).foregroundStyle(.secondary).frame(maxWidth: .infinity, alignment: .leading).padding(.horizontal, 16).padding(.bottom, 8) }
            if list.isEmpty {
                VStack(spacing: 8) {
                    Image(systemName: "music.note.list").font(.largeTitle).foregroundStyle(.secondary).accessibilityHidden(true)
                    Text(library.songs.isEmpty ? "The songs didn't load" : "No songs like that").font(.title3.bold())
                    Text(library.songs.isEmpty ? "Check your connection, then try again." : "Try an artist, a title or a mood.").foregroundStyle(.secondary)
                    Button(library.songs.isEmpty ? "Try again" : "Show every song") { if library.songs.isEmpty { Task { await library.refresh() } } else { look = ""; shelf = "" } }.buttonStyle(.borderedProminent).padding(.top, 8)
                }.multilineTextAlignment(.center).padding(32).frame(maxWidth: .infinity)
            }
            LazyVGrid(columns: [GridItem(.adaptive(minimum: tile), spacing: 16, alignment: .top)], alignment: .leading, spacing: 24) {
                ForEach(list) { s in Tile(song: s, list: list) }
            }.padding(.horizontal, 16).padding(.bottom, 24)
        }
        .searchable(text: $look, prompt: "Artist, title or mood")
        .refreshable { await library.refresh() }
        .navigationTitle("Studio")
    }
    private func chip(_ name: String, _ value: String) -> some View {
        let on = shelf == value
        return Button { withAnimation(.easeOut(duration: 0.2)) { shelf = value } } label: {
            Text(name).font(.subheadline.weight(.semibold)).padding(.horizontal, 16).frame(minHeight: chipHeight)
                .foregroundStyle(on ? AnyShapeStyle(Color("OnAccent")) : AnyShapeStyle(Color.primary)).background(on ? AnyShapeStyle(Color("AccentColor")) : AnyShapeStyle(Color.primary.opacity(0.08)), in: Capsule())
        }.buttonStyle(.plain).accessibilityAddTraits(on ? .isSelected : [])
    }
    #if os(macOS)
    private let chipHeight: CGFloat = 32
    #else
    private let chipHeight: CGFloat = 44
    #endif
}

@MainActor private struct Tile: View {
    @EnvironmentObject private var library: Library
    @EnvironmentObject private var player: Player
    let song: Song, list: [Song]
    @State private var over = false
    var body: some View {
        let on = player.song?.id == song.id
        Button { player.play(song, from: list) } label: {
            VStack(alignment: .leading, spacing: 4) {
                Cover(id: song.id, radius: 12)
                    .overlay(alignment: .bottomTrailing) {
                        if on || over { Image(systemName: on && player.playing ? "pause.fill" : "play.fill").font(.body).foregroundStyle(Kind.lead.colour).frame(width: 40, height: 40).background(Color.deck, in: Circle()).padding(8) }
                    }
                    .overlay { if on { RoundedRectangle(cornerRadius: 16, style: .continuous).strokeBorder(Color("AccentColor"), lineWidth: 3).padding(-5) } }
                    .padding(.bottom, 4)
                Text(song.title).font(.subheadline.weight(.semibold)).lineLimit(2)
                Text(song.credit).font(.caption).foregroundStyle(.secondary).lineLimit(2)
                if library.kept.contains(song.id) { Label("Downloaded", systemImage: "checkmark.circle.fill").font(.caption).foregroundStyle(.secondary) }
            }.multilineTextAlignment(.leading).contentShape(Rectangle())
        }
        .buttonStyle(.plain).onHover { over = $0 }
        .accessibilityElement(children: .ignore).accessibilityLabel("\(song.title), in the style of \(song.like), \(clock(song.seconds))").accessibilityAddTraits(on ? [.isButton, .isSelected] : .isButton)
        .accessibilityHint(on && player.playing ? "Pauses it" : "Plays it").accessibilityAction { player.play(song, from: list) }
        .contextMenu {
            Button { player.play(song, from: list) } label: { Label(on && player.playing ? "Pause" : "Play", systemImage: on && player.playing ? "pause" : "play") }
            ShareLink(item: song.page)
            if library.kept.contains(song.id) { Button(role: .destructive) { library.forget(song) } label: { Label("Remove download", systemImage: "trash") } } else { Button { Task { await library.keep(song) } } label: { Label("Download", systemImage: "arrow.down.circle") } }
        }
    }
}
