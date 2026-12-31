// Where you type a change, and what happens next. The words themselves are read in Wish.swift.
import SwiftUI
#if canImport(FoundationModels)
import FoundationModels
#endif

extension Band {
    func ask(_ text: String, library: Library) async -> String {
        guard let p = project else { return "" }; busy = true; defer { busy = false }
        let artist: (String) -> String? = { words in let w = words.lowercased().trimmingCharacters(in: .whitespacesAndNewlines); guard w.count > 2 else { return nil }; let all = library.songs; return (all.first { w.contains($0.like.lowercased()) } ?? all.first { s in s.like.lowercased().split(separator: " ").contains { $0.count > 3 && w.contains($0) } || s.like.lowercased().hasPrefix(w) })?.id }
        var wishes = Ask.read(text, p, artist: artist); if wishes.isEmpty, let plain = await Self.plainer(text, p) { wishes = Ask.read(plain, p, artist: artist) }
        guard !wishes.isEmpty else { return "I didn't get that. Try \"make the chorus bigger\" or \"drums like Kanye\"." }
        var said: [String] = [], quick: [Wish] = []
        for w in wishes {
            switch w {
            case .take(let s): for i in s.sorted() { await again(i, library: library) }; said.append(s.count == 1 ? "New take on \(p.lanes[s.first!].name.lowercased())" : "\(s.count) new takes")
            case .drums(let id): if await drums(like: id, library: library) { said.append("Drums like \(library.songs.first { $0.id == id }?.like ?? "")") } else { said.append("Couldn't use those drums here") }
            case .song(let id): guard let s = library.songs.first(where: { $0.id == id }) else { continue }; _ = await write(like: s, drums: nil, library: library); return "A new song like \(s.like)"
            case .add(let v): said.append(await add(v, library: library) ? "Added \(v.rawValue.lowercased())" : "Added an empty \(v.rawValue.lowercased()) track")
            default: quick.append(w)
            }
        }
        if !quick.isEmpty { change { p in for w in quick { said.append(p.grant(w)) } } }
        return said.joined(separator: ". ")
    }
    private func drums(like id: String, library: Library) async -> Bool {
        guard let p = project, let s = try? await library.study(id), s.meter == p.meter, let k = s.tracks.firstIndex(where: { $0.kind == .drums }) else { return false }
        let seed = UInt64.random(in: 1...999_999), l = await Task.detached { () -> Lane in var w = Writer(main: s, seed: seed); return w.lane(k, of: s, in: p) }.value
        change { p in let old = p.lanes.first { $0.kind == .drums }; p.lanes.removeAll { $0.kind == .drums }; var l = l; if let old { l.volume = old.volume }; p.lanes.append(l) }; return true
    }
    /// Apple's model on the device, asked only to put it in words the app knows
    private static func plainer(_ text: String, _ p: Project) async -> String? {
        #if canImport(FoundationModels)
        if #available(iOS 26, macOS 26, *), case .available = SystemLanguageModel.default.availability {
            let session = LanguageModelSession(instructions: "You control a music app. Rewrite the request as one to four short commands separated by commas, using only these: faster, slower, sadder, happier, higher key, lower key, add Y, X louder, X quieter, remove X, only X, new take of X, change X to Y, make the PART bigger, make the PART quieter. X is one of: \(p.lanes.map(\.name).joined(separator: ", ")). Y is one of: \(Voice.allCases.map { $0.rawValue.lowercased() }.joined(separator: ", ")). PART is intro, verse, chorus, bridge or outro. Answer with the commands and nothing else.")
            return try? await session.respond(to: text).content
        }
        #endif
        return nil
    }
}

@MainActor struct AskBar: View {
    @EnvironmentObject private var band: Band
    @EnvironmentObject private var library: Library
    @State private var words = Rehearsal.ask
    @State private var said = ""
    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            if !said.isEmpty { Text(said).font(.footnote).foregroundStyle(Kind.lead.colour).padding(.horizontal, 16).transition(.opacity) }
            HStack(spacing: 8) {
                Image(systemName: "wand.and.stars").foregroundStyle(Color.deckSoft).accessibilityHidden(true)
                TextField("", text: $words, prompt: Text("Make the chorus bigger, drums like Kanye").foregroundColor(Color.deckSoft)).textFieldStyle(.plain).submitLabel(.go).onSubmit(go).accessibilityLabel("Ask for a change")
                if band.busy { ProgressView().controlSize(.small) } else if !words.isEmpty { Button(action: go) { Image(systemName: "arrow.up.circle.fill").font(.title2).foregroundStyle(Kind.lead.colour).frame(width: 32, height: 44).contentShape(Rectangle()) }.buttonStyle(.plain).accessibilityLabel("Change it") }
            }.padding(.horizontal, 16).frame(height: 44).background(.white.opacity(0.08), in: Capsule())
        }.padding(.horizontal, 16).padding(.top, 8)
            .task { if !words.isEmpty { try? await Task.sleep(for: .seconds(3)); go() } }
    }
    private func go() {
        let t = words.trimmingCharacters(in: .whitespacesAndNewlines); guard !t.isEmpty, !band.busy else { return }
        Task { let s = await band.ask(t, library: library); withAnimation(.easeOut(duration: 0.2)) { said = s }; if !s.hasPrefix("I didn't") { words = "" }; if #available(macOS 14, *) { AccessibilityNotification.Announcement(s).post() } }
    }
}
