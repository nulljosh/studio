// The short films, drawn in code like the songs are written in it.
import AVKit
import SwiftUI

struct Film: Identifiable { let id, title, like, length: String; let shape: CGFloat }
@MainActor struct Films: View {
    @EnvironmentObject private var player: Player
    static let all = [Film(id: "umbrellas", title: "The Office of Lost Umbrellas", like: "Wes Anderson", length: "1:36", shape: 1200 / 876), Film(id: "lid", title: "With the Lid", like: "Quentin Tarantino", length: "1:57", shape: 1200 / 502),
        Film(id: "clock", title: "Four Minutes Fast", like: "David Fincher", length: "1:36", shape: 1200 / 502), Film(id: "egg", title: "Soft Boiled", like: "Christopher Nolan", length: "1:42", shape: 1200 / 838),
        Film(id: "deep", title: "The Deep End", like: "James Cameron", length: "1:48", shape: 1200 / 502),
        Film(id: "number", title: "Now Serving", like: "Stanley Kubrick", length: "1:36", shape: 1200 / 722),
        Film(id: "cloud", title: "Zero Percent Chance", like: "Steven Spielberg", length: "1:36", shape: 1200 / 648),
        Film(id: "fork", title: "The Tuner", like: "Denis Villeneuve", length: "1:36", shape: 1200 / 502),
        Film(id: "butter", title: "Unsalted", like: "the Coen brothers", length: "1:36", shape: 1200 / 648)]
    var body: some View {
        ScrollView {
            LazyVGrid(columns: [GridItem(.adaptive(minimum: 320), spacing: 24, alignment: .top)], spacing: 24) { ForEach(Self.all) { FilmCard(film: $0) } }.padding(16)
        }.navigationTitle("Films")
    }
}
@MainActor private struct FilmCard: View {
    @EnvironmentObject private var player: Player
    let film: Film
    @State private var screen: AVPlayer?
    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            ZStack {
                Color.black
                if let screen { VideoPlayer(player: screen) } else {
                    AsyncImage(url: Library.site.appendingPathComponent("films/\(film.id).jpg")) { $0.resizable().scaledToFit() } placeholder: { Color.clear }
                    Button { player.pause(); let p = AVPlayer(url: Library.site.appendingPathComponent("films/\(film.id).mp4")); screen = p; p.play() } label: {
                        Image(systemName: "play.fill").font(.title).foregroundStyle(Color.deck).frame(width: 64, height: 64).background(Kind.lead.colour, in: Circle())
                    }.buttonStyle(.plain).accessibilityLabel("Play \(film.title)")
                }
            }.aspectRatio(film.shape, contentMode: .fit).clipShape(RoundedRectangle(cornerRadius: 12, style: .continuous)).padding(.bottom, 4)
            Text(film.title).font(.headline)
            Text("In the style of \(film.like). \(film.length)").font(.subheadline).foregroundStyle(.secondary)
        }
        .onChange(of: player.playing) { on in if on { screen?.pause() } }
        .onDisappear { screen?.pause() }
    }
}
