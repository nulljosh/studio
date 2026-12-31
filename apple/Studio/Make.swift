// Your own songs: the list, and the sheet where you pick who a new one should sound like.
import SwiftUI

@MainActor struct Make: View {
    @EnvironmentObject private var band: Band
    @EnvironmentObject private var player: Player
    @Binding var path: [UUID]
    @State private var naming: Project?
    @State private var picking = CommandLine.arguments.contains("-pick")
    var body: some View {
        Group {
            if band.projects.isEmpty {
                VStack(spacing: 16) {
                    Image(systemName: "pianokeys").font(.system(.largeTitle)).foregroundStyle(Color("AccentColor")).accessibilityHidden(true)
                    Text("Make a song").font(.title2.bold())
                    Text("Pick an artist from the library. You get a new song in their style, with every instrument on its own track to change.").foregroundStyle(.secondary).multilineTextAlignment(.center).frame(maxWidth: 380)
                    Button { picking = true } label: { Text("New song").font(.headline).padding(.horizontal, 16).frame(minHeight: 32) }.buttonStyle(.borderedProminent).foregroundStyle(Color("OnAccent"))
                }.padding(32).frame(maxWidth: .infinity, maxHeight: .infinity)
            } else {
                List {
                    ForEach(band.projects) { p in
                        Button { player.pause(); band.open(p); path = [p.id] } label: {
                            HStack(spacing: 12) {
                                Small(project: p).frame(width: 88, height: 48).background(Color.deck, in: RoundedRectangle(cornerRadius: 8, style: .continuous)).accessibilityHidden(true)
                                VStack(alignment: .leading, spacing: 0) { Text(p.title).font(.headline).lineLimit(1); Text(p.about).font(.subheadline).foregroundStyle(.secondary).lineLimit(2) }
                                Spacer(minLength: 0); Text(clock(p.seconds)).font(.subheadline.monospacedDigit()).foregroundStyle(.secondary)
                            }.padding(.vertical, 4).contentShape(Rectangle())
                        }.buttonStyle(.plain).contextMenu { Button("Rename") { naming = p }; Button("Delete", role: .destructive) { band.delete(p) } }
                    }.onDelete { for p in $0.map({ band.projects[$0] }) { band.delete(p) } }
                }.listStyle(.plain)
            }
        }
        .navigationTitle("Make").modifier(Rename(project: $naming))
        .toolbar { ToolbarItem(placement: .primaryAction) { Button { picking = true } label: { Label("New song", systemImage: "plus") } } }
        .sheet(isPresented: $picking) { Pick { path = [$0] }.fontDesign(.rounded).tint(Color("AccentColor")) }
    }
}

/// the whole song in a stamp: one row of dashes for each instrument
@MainActor struct Small: View {
    let project: Project
    var body: some View {
        Canvas { pen, size in
            let row = (size.height - 8) / Double(max(1, project.lanes.count)), wide = (size.width - 8) / max(1, project.beats)
            for (i, l) in project.lanes.enumerated() { var line = Path(); for n in l.notes { line.addRect(CGRect(x: 4 + n.start * wide, y: 4 + Double(i) * row + row * 0.2, width: max(0.7, n.length * wide), height: row * 0.6)) }; pen.fill(line, with: .color(l.kind.colour.opacity(l.muted ? 0.3 : 0.9))) }
        }
    }
}

@MainActor private struct Pick: View {
    @EnvironmentObject private var library: Library
    @EnvironmentObject private var band: Band
    @EnvironmentObject private var player: Player
    @Environment(\.dismiss) private var dismiss
    let made: (UUID) -> Void
    @State private var style: Song?
    @State private var drums: Song?
    @State private var words = ""
    private var found: [Song] { library.songs.filter { words.isEmpty || $0.matches(words) }.sorted { $0.like.localizedCaseInsensitiveCompare($1.like) == .orderedAscending } }
    var body: some View {
        NavigationStack {
            ScrollView {
                LazyVGrid(columns: [GridItem(.adaptive(minimum: 104, maximum: 160), spacing: 12, alignment: .top)], spacing: 16) {
                    ForEach(found) { s in
                        let on = style?.id == s.id
                        Button { style = on ? nil : s } label: {
                            VStack(spacing: 8) {
                                Cover(id: s.id).overlay { RoundedRectangle(cornerRadius: 12, style: .continuous).strokeBorder(Color("AccentColor"), lineWidth: on ? 4 : 0) }
                                    .overlay(alignment: .bottomTrailing) { if on { Image(systemName: "checkmark.circle.fill").font(.title2).foregroundStyle(Color("OnAccent"), Color("AccentColor")).padding(8) } }
                                Text(s.like).font(.footnote.weight(.semibold)).lineLimit(2).multilineTextAlignment(.center)
                            }.contentShape(Rectangle())
                        }.buttonStyle(.plain).accessibilityLabel(s.like).accessibilityAddTraits(on ? .isSelected : [])
                    }
                }.padding(16)
            }
            #if os(iOS)
            .searchable(text: $words, placement: .navigationBarDrawer(displayMode: .always), prompt: "Artist or kind of music")
            #else
            .safeAreaInset(edge: .top, spacing: 0) {
                VStack(alignment: .leading, spacing: 12) { Text("Who should it sound like?").font(.title3.bold()); HStack(spacing: 12) {
                    HStack(spacing: 8) { Image(systemName: "magnifyingglass").foregroundStyle(.secondary).accessibilityHidden(true); TextField("Artist or kind of music", text: $words).textFieldStyle(.plain) }.padding(.horizontal, 12).frame(height: 32).background(.quaternary, in: Capsule())
                    Button("Cancel") { dismiss() }.keyboardShortcut(.cancelAction)
                } }.padding(16).background(.bar)
            }
            #endif
            .safeAreaInset(edge: .bottom) {
                VStack(spacing: 12) {
                    if let t = band.trouble { Text(t).font(.footnote).foregroundStyle(.red) }
                    HStack {
                        Text("Drums").foregroundStyle(.secondary); Spacer()
                        Menu(drums?.like ?? "The same artist") { Button("The same artist") { drums = nil }; ForEach(library.songs.sorted { $0.like < $1.like }) { s in Button(s.like) { drums = s } } }.fixedSize()
                    }.font(.subheadline)
                    Button { guard let style else { return }; player.pause(); Task { if await band.write(like: style, drums: drums, library: library), let id = band.project?.id { dismiss(); made(id) } } } label: {
                        HStack(spacing: 8) { if band.busy { ProgressView().controlSize(.small) }; Text(style.map { "Write one like \($0.like)" } ?? "Pick an artist").lineLimit(1).minimumScaleFactor(0.7) }.font(.headline).foregroundStyle(style == nil ? Color.primary : Color("OnAccent")).frame(maxWidth: .infinity, minHeight: 48).background(style == nil ? Color.primary.opacity(0.1) : Color("AccentColor"), in: Capsule()).contentShape(Capsule())
                    }.buttonStyle(.plain).disabled(band.busy).accessibilityHint(style == nil ? "Choose one from the pictures above first" : "")
                }.padding(16).background(.background)
            }
            #if os(iOS)
            .navigationTitle("Who should it sound like?")
            .toolbar { ToolbarItem(placement: .cancellationAction) { Button("Cancel") { dismiss() } } }
            .navigationBarTitleDisplayMode(.inline)
            #endif
        }
        #if os(macOS)
        .frame(width: 640, height: 640)
        #endif
        .onAppear { band.trouble = nil }
    }
}
