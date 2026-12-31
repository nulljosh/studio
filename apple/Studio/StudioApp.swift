// Studio for iPhone, iPad and Mac. Narrow windows get tabs and a small player; wide ones get the player beside the covers.
import SwiftUI
#if os(macOS)
import AppKit
#endif

@main struct StudioApp: App {
    @StateObject private var library: Library
    @StateObject private var player: Player
    @StateObject private var band = Band()
    init() { let l = Library(), p = Player(library: l); _library = StateObject(wrappedValue: l); _player = StateObject(wrappedValue: p) }
    var body: some Scene {
        WindowGroup {
            Root().environmentObject(library).environmentObject(player).environmentObject(band).fontDesign(.rounded).tint(Color("AccentColor"))
                .task { player.ready(); Rehearsal.run(player, library); await Rehearsal.make(band, library); await Rehearsal.check(band, library); await library.refresh(); player.ready() }
                .onOpenURL { url in if let id = URLComponents(url: url, resolvingAgainstBaseURL: false)?.queryItems?.first(where: { $0.name == "song" })?.value, let s = library.songs.first(where: { $0.id == id }), player.song?.id != id || !player.playing { player.play(s) } }
            #if os(macOS)
                .frame(minWidth: 480, minHeight: 560).onAppear { SpaceBar.listen(player, band); Rehearsal.window() }
            #endif
        }
        #if os(macOS)
        .defaultSize(width: 1180, height: 780)
        .commands {
            CommandGroup(replacing: .newItem) {}
            CommandMenu("Controls") {
                Button(player.playing ? "Pause" : "Play") { player.toggle() }.keyboardShortcut("p")
                Button("Next Song") { player.next() }.keyboardShortcut(.rightArrow)
                Button("Previous Song") { player.back() }.keyboardShortcut(.leftArrow)
                Divider()
                Toggle("Shuffle", isOn: Binding(get: { player.shuffle }, set: { player.shuffle = $0; player.objectWillChange.send() }))
            }
        }
        #endif
    }
}

enum Page: String, CaseIterable { case songs = "Songs", make = "Make", films = "Films" }

@MainActor struct Root: View {
    @EnvironmentObject private var player: Player
    @EnvironmentObject private var band: Band
    @State private var page = Rehearsal.page
    @State private var path: [UUID] = []   // the project that is open, if one is
    @State private var open = Rehearsal.open
    var body: some View {
        GeometryReader { g in
            if g.size.width >= 820 {
                HStack(spacing: 0) {
                    stack { switch page { case .songs: Songs(); case .make: Make(path: $path); case .films: Films() } }
                    if page != .make { Deck().frame(width: min(460, g.size.width * 0.38)) }
                }
            } else {
                narrow
            }
        }
        .onChange(of: player.playing) { on in if on { band.stop() } }
        .onChange(of: band.playing) { on in if on { player.pause() } }
        .onChange(of: band.project?.id) { id in if let id, page == .make || band.opening { page = .make; open = false; path = [id] } }
    }
    private var tabs: some View { Picker("Show", selection: Binding(get: { page }, set: { page = $0; open = false; path = [] })) { ForEach(Page.allCases, id: \.self) { Text($0.rawValue) } }.pickerStyle(.segmented).frame(width: 240) }
    private func stack<V: View>(@ViewBuilder _ inside: () -> V) -> some View {
        NavigationStack(path: $path) {
            inside().toolbar { ToolbarItem(placement: .principal) { tabs } }
                .navigationDestination(for: UUID.self) { _ in Desk() }
            #if os(iOS)
                .navigationBarTitleDisplayMode(.inline)
            #endif
        }
    }
    private var narrow: some View {
        #if os(iOS)
        TabView(selection: $page) {
            NavigationStack { Songs().safeAreaInset(edge: .bottom) { Mini { open = true } } }.tabItem { Label("Songs", systemImage: "square.grid.2x2.fill") }.tag(Page.songs)
            NavigationStack(path: $path) { Make(path: $path).navigationDestination(for: UUID.self) { _ in Desk().toolbar(.hidden, for: .tabBar) } }.tabItem { Label("Make", systemImage: "pianokeys") }.tag(Page.make)
            NavigationStack { Films().safeAreaInset(edge: .bottom) { Mini { open = true } } }.tabItem { Label("Films", systemImage: "film") }.tag(Page.films)
        }.fullScreenCover(isPresented: $open) { Deck { open = false }.fontDesign(.rounded) }
        #else
        stack {
            Group { if open { Deck { open = false } } else { switch page { case .songs: Songs(); case .make: Make(path: $path); case .films: Films() } } }
                .safeAreaInset(edge: .bottom) { if !open, page != .make { Mini { open = true } } }
        }
        #endif
    }
}

@MainActor struct Mini: View {
    @EnvironmentObject private var player: Player
    let open: () -> Void
    var body: some View {
        if let song = player.song {
            HStack(spacing: 4) {
                Button(action: open) {
                    HStack(spacing: 12) {
                        Cover(id: song.id, radius: 8).frame(width: 44, height: 44)
                        VStack(alignment: .leading, spacing: 0) { Text(song.title).font(.subheadline.weight(.semibold)).lineLimit(1); Text(song.credit).font(.caption).foregroundStyle(Color.deckSoft).lineLimit(1) }
                        Spacer(minLength: 0)
                    }.contentShape(Rectangle())
                }.buttonStyle(.plain).accessibilityLabel("\(song.title), \(song.credit)").accessibilityHint("Opens the player")
                Button { player.toggle() } label: { Image(systemName: player.playing ? "pause.fill" : "play.fill").font(.title3).foregroundStyle(Kind.lead.colour).frame(width: 44, height: 44).contentShape(Rectangle()) }.buttonStyle(.plain).accessibilityLabel(player.playing ? "Pause" : "Play")
                Button { player.next() } label: { Image(systemName: "forward.fill").font(.body).frame(width: 44, height: 44).contentShape(Rectangle()) }.buttonStyle(.plain).accessibilityLabel("Next song")
            }
            .foregroundStyle(.white).padding(8).background(Color.deck, in: RoundedRectangle(cornerRadius: 16, style: .continuous))
            .overlay { RoundedRectangle(cornerRadius: 16, style: .continuous).strokeBorder(.white.opacity(0.12)) }
            .frame(maxWidth: 560).padding(.horizontal, 12).padding(.bottom, 8).dynamicTypeSize(...DynamicTypeSize.accessibility1)
        }
    }
}

/// Puts the app in a set place for pictures: -song crows -at 62 -page Films -open 1. Never makes a sound.
enum Rehearsal {
    private static let d = UserDefaults.standard, on = CommandLine.arguments.contains("-song")
    static var page: Page { CommandLine.arguments.contains("-page") ? Page(rawValue: d.string(forKey: "page") ?? "") ?? .songs : .songs }
    static var open: Bool { CommandLine.arguments.contains("-open") && d.bool(forKey: "open") }
    /// presses every button: only in the build apple/QA/check.sh makes
    @MainActor static func check(_ band: Band, _ library: Library) async {
        #if LOCALQA
        await Check.run(band, library)
        #endif
    }
    static var ask: String { d.string(forKey: "ask") ?? "" }
    static var edit: Int? { CommandLine.arguments.contains("-edit") ? d.integer(forKey: "edit") : nil }
    /// -make crows writes a song in that style and opens it, always the same one. -edit 0 opens its first instrument
    @MainActor static func make(_ band: Band, _ library: Library) async {
        guard CommandLine.arguments.contains("-make"), let s = library.songs.first(where: { $0.id == d.string(forKey: "make") }) else { return }
        band.quiet = true; for p in band.projects { band.delete(p) }; band.opening = true
        if await band.write(like: s, drums: nil, library: library, seed: 11) { band.seek(d.double(forKey: "beat")); try? await Task.sleep(for: .seconds(1.5)); band.play(); print("REHEARSAL made", band.project?.title ?? ""); if CommandLine.arguments.contains("-export"), let u = await band.export() { print("REHEARSAL file", u.path) } } else { print("REHEARSAL failed", band.trouble ?? "") }
    }
    #if os(macOS)
    /// -theme Dark and -small 1, so pictures don't depend on how that Mac is set up
    @MainActor static func window() {
        if let t = d.string(forKey: "theme") { NSApp.appearance = NSAppearance(named: t == "Dark" ? .darkAqua : .aqua) }
        if CommandLine.arguments.contains("-small") { DispatchQueue.main.asyncAfter(deadline: .now() + 1) { NSApp.windows.first?.setContentSize(NSSize(width: 520, height: 720)) } }
    }
    #endif
    @MainActor static func run(_ player: Player, _ library: Library) {
        guard on, let s = library.songs.first(where: { $0.id == d.string(forKey: "song") }) else { return }
        player.quiet = true; if player.song?.id != s.id || !player.playing { player.play(s) }
        Task { try? await Task.sleep(for: .seconds(2)); player.seek(d.double(forKey: "at")); print("REHEARSAL", s.id) }
    }
}

#if os(macOS)
/// The space bar plays and pauses, unless you are typing.
@MainActor enum SpaceBar {
    private static var ear: Any?
    static func listen(_ player: Player, _ band: Band) {
        guard ear == nil else { return }
        ear = NSEvent.addLocalMonitorForEvents(matching: .keyDown) { e in
            guard e.charactersIgnoringModifiers == " ", e.modifierFlags.intersection([.command, .option, .control]).isEmpty, !(NSApp.keyWindow?.firstResponder is NSText) else { return e }
            if band.shown { band.toggle() } else { player.toggle() }; return nil
        }
    }
}
#endif
