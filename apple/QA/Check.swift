// Presses the real buttons of the Mac app and says what happened. Built only by apple/QA/check.sh, never part of the app you ship.
// The clicks are sent to the app's own window, so nobody's mouse moves.
import AppKit
import SwiftUI

@MainActor enum Check {
    private static var bad = 0
    private static func say(_ ok: Bool, _ what: String) { if !ok { bad += 1 }; FileHandle.standardError.write(((ok ? "ok    " : "FAIL  ") + what + "\n").data(using: .utf8)!) }
    private static func wait(_ s: Double) async { try? await Task.sleep(for: .seconds(s)) }
    private static var main: NSWindow { NSApp.windows.first { $0.isVisible && $0.contentView != nil && $0.frame.width > 400 && $0.sheetParent == nil }! }

    private struct Thing { let name: String, frame: NSRect, role: String, it: NSObject }
    /// everything VoiceOver can reach. Asked by selector, because SwiftUI's own pieces answer without saying which protocol they follow
    private static func all(_ o: AnyObject, _ out: inout [Thing], _ depth: Int = 0) {
        guard depth < 80, let a = o as? NSObject else { return }
        func text(_ s: String) -> String { let q = NSSelectorFromString(s); return a.responds(to: q) ? (a.perform(q)?.takeUnretainedValue() as? String ?? "") : "" }
        func value(_ n: String) -> Any? { let q = NSSelectorFromString("accessibilityAttributeValue:"); return a.responds(to: q) ? a.perform(q, with: n)?.takeUnretainedValue() : nil }
        var frame = NSRect.zero; if let e = a as? NSAccessibilityProtocol { frame = e.accessibilityFrame() } else if let e = a as? NSAccessibilityElementProtocol { frame = e.accessibilityFrame() }
        var name = text("accessibilityLabel"); if name.isEmpty { name = text("accessibilityTitle") }; if name.isEmpty { name = value("AXDescription") as? String ?? "" }
        out.append(Thing(name: name, frame: frame, role: text("accessibilityRole"), it: a))
        let q = NSSelectorFromString("accessibilityChildren"); let kids = (a.responds(to: q) ? a.perform(q)?.takeUnretainedValue() as? [AnyObject] : nil) ?? value("AXChildren") as? [AnyObject] ?? []; for c in kids { all(c, &out, depth + 1) }
    }
    static func thing(_ name: String, in w: NSWindow) -> NSObject? { var list: [Thing] = []; all(w, &list); return list.first { $0.name == name && $0.frame.width > 1 }?.it }
    /// where something is on the screen, by the name VoiceOver reads out
    static func find(_ name: String, in w: NSWindow) -> NSRect? { var list: [Thing] = []; all(w, &list); return list.first { $0.name == name && $0.frame.width > 1 }?.frame }
    static func names(_ w: NSWindow) -> [String] { var list: [Thing] = []; all(w, &list); return list.map { "\($0.role) \($0.name) \(Int($0.frame.minX)),\(Int($0.frame.minY)) \(Int($0.frame.width))x\(Int($0.frame.height))" } }
    private static func send(_ t: NSEvent.EventType, _ p: NSPoint, _ w: NSWindow) {
        let e = NSEvent.mouseEvent(with: t, location: w.convertPoint(fromScreen: p), modifierFlags: [], timestamp: ProcessInfo.processInfo.systemUptime, windowNumber: w.windowNumber, context: nil, eventNumber: 0, clickCount: 1, pressure: t == .leftMouseUp ? 0 : 1)!; NSApp.postEvent(e, atStart: false)
    }
    static func drag(_ a: NSPoint, _ b: NSPoint, _ w: NSWindow) async {
        send(.leftMouseDown, a, w); await wait(0.06)
        for i in 1...10 { let k = Double(i) / 10; send(.leftMouseDragged, NSPoint(x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k), w); await wait(0.03) }
        send(.leftMouseUp, b, w); await wait(0.35)
    }
    static func click(_ p: NSPoint, _ w: NSWindow) async { send(.leftMouseDown, p, w); await wait(0.05); send(.leftMouseUp, p, w); await wait(0.35) }
    static func press(_ name: String, _ w: NSWindow) async -> Bool { guard let f = find(name, in: w) else { say(false, "can't find \"\(name)\""); return false }; await click(NSPoint(x: f.midX, y: f.midY), w); return true }

    static func run(_ band: Band, _ library: Library) async {
        NSApp.activate(ignoringOtherApps: true); await wait(2); var w = main; w.makeKeyAndOrderFront(nil)
        guard let start = band.project else { say(false, "no project opened: \(band.trouble ?? "?")"); exit(1) }
        band.stop(); let lead = start.lanes[0].name
        if ProcessInfo.processInfo.environment["DUMP"] != nil { for n in names(w) { FileHandle.standardError.write((n + "\n").data(using: .utf8)!) }; NSEvent.addLocalMonitorForEvents(matching: [.leftMouseDown, .leftMouseDragged, .leftMouseUp]) { e in FileHandle.standardError.write("event \(e.type.rawValue) \(e.locationInWindow) win \(e.window?.windowNumber ?? -1)\n".data(using: .utf8)!); return e } }
        say(names(w).count > 20, "VoiceOver can name \(names(w).count) things on the project screen")
        // mute, solo, volume, tempo
        _ = await press("Mute \(lead)", w); say(band.project!.lanes[0].muted, "mute"); _ = await press("Mute \(lead)", w); say(!band.project!.lanes[0].muted, "mute off")
        _ = await press("Solo \(lead)", w); say(band.project!.lanes[0].solo && band.project!.loudness(band.project!.lanes[1]) == 0, "solo quiets the rest"); _ = await press("Solo \(lead)", w)
        // Apple's sliders follow the real mouse button, which nobody is holding, so this one is moved the way VoiceOver moves it
        if let k = thing("Volume of \(lead)", in: w) { let was = band.project!.lanes[0].volume; for _ in 0..<2 { _ = k.perform(NSSelectorFromString("accessibilityPerformDecrement")); await wait(0.2) }; say(band.project!.lanes[0].volume < was - 0.05, String(format: "volume slider: %.2f to %.2f", was, band.project!.lanes[0].volume)); band.change { $0.lanes[0].volume = was } } else { say(false, "no volume slider") }
        if ProcessInfo.processInfo.environment["MOUSE"] != nil, let f = find("Volume of \(lead)", in: w) {   // one real drag. It borrows the pointer for a second and puts it back
            let was = band.project!.lanes[0].volume, tall = NSScreen.screens[0].frame.height, home = CGEvent(source: nil)!.location, y = tall - f.midY, x0 = f.minX + 10 + (f.width - 20) * was, x1 = f.minX + f.width * 0.3
            let post: @Sendable (CGEventType, Double) -> Void = { t, x in CGEvent(mouseEventSource: nil, mouseType: t, mouseCursorPosition: CGPoint(x: x, y: y), mouseButton: .left)?.post(tap: .cghidEventTap) }
            await Task.detached { let step = { usleep(25_000) }; post(.mouseMoved, x0); step(); post(.leftMouseDown, x0); step(); for i in 1...12 { post(.leftMouseDragged, x0 + (x1 - x0) * Double(i) / 12); step() }; post(.leftMouseUp, x1); step(); CGWarpMouseCursorPosition(home) }.value
            await wait(0.4); let now = band.project!.lanes[0].volume; say(now < was - 0.2, String(format: "volume with the real mouse: %.2f to %.2f", was, now)); band.undo(); await wait(0.2); say(abs(band.project!.lanes[0].volume - was) < 0.001, "one undo puts it back")
        }
        let tempo = band.project!.bpm; band.seek(20); _ = await press("Faster", w); say(band.project!.bpm == tempo + 2 && abs(band.beat - 20) < 0.3, "faster, on the same beat (\(band.beat))"); _ = await press("Slower", w); say(band.project!.bpm == tempo, "slower")
        // playing
        band.seek(16); await wait(0.4); let b0 = band.beat; _ = await press("Play", w); await wait(3); let went = band.beat - b0, want = 3.35 * tempo / 60; say(band.playing && abs(went - want) < 0.9, String(format: "plays in time: %.1f beats, expected %.1f", went, want))
        _ = await press("Pause", w); let held = band.beat; await wait(0.5); say(!band.playing && band.beat == held, "pause holds"); _ = await press("Back to the start", w); say(band.beat < 0.01, "back to the start")
        // the note editor
        band.seek(17); await wait(0.3); let strip = "\(lead), \(band.project!.lanes[0].notes.count) notes"
        if let f = find(strip, in: w) { await click(NSPoint(x: min(f.midX, w.frame.maxX - 60), y: f.midY), w) } else { say(false, "no strip for \(lead)") }
        await wait(1.2)
        if let sheet = w.attachedSheet, let f = find("Notes of \(lead)", in: sheet) {
            say(true, "pressing a track opens its notes"); let l = { band.project!.lanes[0] }, side = 40.0, beats = 16.0, from = 16.0
            let low = l().notes.map(\.pitch).min()!, high = l().notes.map(\.pitch).max()!, pad = max(2, (18 - (high - low)) / 2), top = min(108, high + pad), rows = top - max(12, low - pad) + 1
            let wide: Double = (Double(f.width) - side) / beats, tall: Double = Double(f.height) / Double(rows)
            func spot(_ beat: Double, _ pitch: Int) -> NSPoint { let x: Double = Double(f.minX) + side + (beat - from) * wide, y: Double = Double(f.maxY) - (Double(top - pitch) + 0.5) * tall; return NSPoint(x: x, y: y) }
            let before = l().notes, freePitch = high - 1
            var freeBeat = 30.5; for k in 0..<15 { let b = from + Double(k) + 0.5; if !before.contains(where: { abs($0.start - b) < 1.2 }) { freeBeat = b; break } }
            await click(spot(freeBeat + 0.05, freePitch), sheet); let added = l().notes.filter { !before.contains($0) }; say(added.count == 1 && added[0].pitch == freePitch && abs(added[0].start - freeBeat) < 0.01, "press an empty square: a note at beat \(added.first?.start ?? -1), pitch \(added.first?.pitch ?? 0), wanted \(freeBeat), \(freePitch)")
            _ = await press("Delete note", sheet); say(l().notes == before, "delete note"); _ = await press("Undo", sheet); say(l().notes.count == before.count + 1, "undo brings it back"); _ = await press("Undo", sheet); say(l().notes == before, "undo again")
            if let i = before.indices.first(where: { before[$0].start >= from + 1 && before[$0].start < from + 11 && before[$0].length < 0.8 && before[$0].pitch < high - 2 && before[$0].pitch > low + 2 }) {
                let n = before[i], a = spot(n.start + n.length * 0.4, n.pitch); await drag(a, spot(n.start + n.length * 0.4 + 1, n.pitch + 2), sheet); let new = l().notes.filter { !before.contains($0) }
                say(new.count == 1 && new[0].pitch == n.pitch + 2 && abs(new[0].start - n.start - 1) < 0.01, "drag a note: \(n.start) to \(new.first?.start ?? -1), pitch \(n.pitch) to \(new.first?.pitch ?? 0)"); _ = await press("Undo", sheet); say(l().notes == before, "one undo puts the drag back")
            } else { say(false, "no note to drag") }
            if let i = before.indices.first(where: { before[$0].start >= from && before[$0].start < from + 12 && before[$0].length >= 0.9 }) {
                let n = before[i]; await drag(spot(n.start + n.length - 0.06, n.pitch), spot(n.start + n.length - 0.06 + 1, n.pitch), sheet); let new = l().notes.filter { !before.contains($0) }; say(new.count == 1 && new[0].start == n.start && abs(new[0].length - n.length - 1) < 0.01, "drag its end: \(n.length) to \(new.first?.length ?? -1) beats"); _ = await press("Undo", sheet)
            }
            _ = await press("New take", sheet); await wait(1.5); say(l().notes != before && l().notes.count > 20, "new take: \(l().notes.count) new notes"); _ = await press("Undo", sheet); say(l().notes == before, "undo the new take")
            _ = await press("Done", sheet); await wait(0.8); say(w.attachedSheet == nil, "done closes it")
        } else { say(false, "the note editor didn't open"); if let s = w.attachedSheet { print(names(s)) } }
        // asking in words
        func ask(_ t: String, _ test: (Project, Project) -> Bool) async { let was = band.project!, s = await band.ask(t, library: library); say(test(was, band.project!), "\"\(t)\": \(s)"); while band.canUndo && band.project!.lanes != was.lanes { band.undo() } }
        let kind = { (p: Project, k: Kind) in p.lanes.first { $0.kind == k } }
        await ask("a bit faster") { $1.bpm > $0.bpm }; await ask("make it sadder") { !$0.minor && $1.minor }; await ask("no drums in the bridge") { kind($1, .drums)!.notes.count < kind($0, .drums)!.notes.count }
        await ask("change the piano to an organ") { a, b in b.lanes.first { $0.name == "Piano" }?.voice == .organ }; await ask("add a flute") { $1.lanes.count == $0.lanes.count + 1 && $1.lanes.contains { $0.voice == .flute && $0.notes.count > 20 } }
        // a new part is picked by chance, so once proves nothing: every sound, four times each
        var thin: [String] = []; for v in Voice.allCases { for _ in 0..<4 { let was = band.project!; _ = await band.add(v, library: library); let n = band.project!.lanes.first { l in !was.lanes.contains { $0.id == l.id } }?.notes.count ?? 0; if n <= 20 { thin.append("\(v.rawValue) \(n)") }; band.undo() } }
        say(thin.isEmpty, "every new track really plays: \(Voice.allCases.count) sounds, four times each \(thin.joined(separator: ", "))")
        await ask("give me a different bass line") { kind($1, .bass)!.notes != kind($0, .bass)!.notes }; await ask("drums like Drake") { kind($1, .drums)!.from == "drake" }; await ask("turn the guitars down a little and the bass up") { kind($1, .guitar)!.volume < kind($0, .guitar)!.volume && kind($1, .bass)!.volume > kind($0, .bass)!.volume }
        await ask("bigger chorus please") { $1.lanes.map(\.notes.count).reduce(0, +) > $0.lanes.map(\.notes.count).reduce(0, +) }; await ask("fold my laundry") { $0.lanes == $1.lanes }
        // tracks, names, saving
        let n = band.project!.lanes.count; band.copy(1); say(band.project!.lanes.count == n + 1 && Set(band.project!.lanes.map(\.name)).count == n + 1, "copy a track"); band.remove(2); say(band.project!.lanes.count == n, "delete a track"); band.rename(band.project!.id, "Test Song"); await wait(1.2)
        let file = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0].appendingPathComponent("Studio/Projects/\(band.project!.id.uuidString).json"), kept = try? JSONDecoder().decode(Project.self, from: Data(contentsOf: file)); say(kept?.title == "Test Song" && kept?.lanes == band.project!.lanes, "saved by itself, and reads back the same")
        // out to the list and back in
        let id = band.project!.id; band.close(); await wait(0.3); say(band.project == nil && band.projects.contains { $0.id == id }, "closed, still in the list"); w = main
        if let s = library.songs.first(where: { $0.id == "beatles" }) { band.opening = true; say(await band.remix(s, library: library), "remix one of the songs"); await wait(1); say(band.project?.lanes.count ?? 0 > 4, "it opens with \(band.project?.lanes.count ?? 0) tracks") }
        for p in band.projects { band.delete(p) }; say(band.projects.isEmpty, "delete songs"); FileHandle.standardError.write("\(bad == 0 ? "PASSED" : "FAILED \(bad)")\n".data(using: .utf8)!); exit(bad == 0 ? 0 : 1)
    }
}
