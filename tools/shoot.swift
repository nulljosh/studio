// shoot: web pages drawn by the Mac's own WebKit with no window on screen, driven by qa.py.
// One JSON command per line in, one JSON reply per line out. Works with the screen locked.
import AppKit
import WebKit

final class Page: NSObject, WKNavigationDelegate {
    let view: WKWebView
    let window: NSWindow
    var loaded: ((String?) -> Void)?
    init(width: Double, height: Double, zoom: Double, script: String, dark: Bool) {
        let config = WKWebViewConfiguration()
        config.websiteDataStore = .nonPersistent()
        config.mediaTypesRequiringUserActionForPlayback = []
        if !script.isEmpty { config.userContentController.addUserScript(WKUserScript(source: script, injectionTime: .atDocumentStart, forMainFrameOnly: false)) }
        let frame = NSRect(x: 0, y: 0, width: width, height: height)
        view = WKWebView(frame: frame, configuration: config)
        window = NSWindow(contentRect: NSRect(x: -30000, y: -30000, width: width, height: height), styleMask: [.borderless], backing: .buffered, defer: false)
        super.init()
        window.isReleasedWhenClosed = false   // closing a page otherwise frees it twice and crashes
        view.pageZoom = zoom
        view.appearance = NSAppearance(named: dark ? .darkAqua : .aqua)
        view.navigationDelegate = self
        // without this an offscreen page skips animations and repaints
        let sel = NSSelectorFromString("_setWindowOcclusionDetectionEnabled:")
        if view.responds(to: sel) { typealias F = @convention(c) (AnyObject, Selector, Bool) -> Void; unsafeBitCast(view.method(for: sel), to: F.self)(view, sel, false) }
        window.contentView = view
        window.orderBack(nil)
    }
    func done(_ error: String?) { let f = loaded; loaded = nil; f?(error) }
    func webView(_: WKWebView, didFinish _: WKNavigation!) { done(nil) }
    func webView(_: WKWebView, didFail _: WKNavigation!, withError e: Error) { done(e.localizedDescription) }
    func webView(_: WKWebView, didFailProvisionalNavigation _: WKNavigation!, withError e: Error) { done(e.localizedDescription) }
}

var pages: [Int: Page] = [:]

func reply(_ n: Int, _ error: String? = nil, value: Any? = nil) {
    var out: [String: Any] = ["n": n]
    if let error { out["error"] = error }
    if let value, JSONSerialization.isValidJSONObject([value]) { out["value"] = value }
    FileHandle.standardOutput.write(try! JSONSerialization.data(withJSONObject: out) + Data("\n".utf8))
}

func run(_ c: [String: Any]) {
    let n = c["n"] as! Int, op = c["op"] as! String, id = c["page"] as! Int
    if op == "open" {
        let p = Page(width: c["w"] as! Double, height: c["h"] as! Double, zoom: c["zoom"] as! Double, script: c["script"] as? String ?? "", dark: c["dark"] as? Bool ?? false)
        pages[id] = p
        p.loaded = { reply(n, $0) }
        p.view.load(URLRequest(url: URL(string: c["url"] as! String)!))
        return
    }
    guard let p = pages[id] else { return reply(n, "no page \(id)") }
    switch op {
    case "eval":
        p.view.callAsyncJavaScript("return await (\(c["js"] as! String))", arguments: [:], in: nil, in: .page) { result in
            switch result {
            case .failure(let e): reply(n, "\((e as NSError).userInfo["WKJavaScriptExceptionMessage"] ?? e.localizedDescription)")
            case .success(let v): reply(n, value: v)
            }
        }
    case "shot":
        p.view.takeSnapshot(with: nil) { image, error in
            guard let cg = image?.cgImage(forProposedRect: nil, context: nil, hints: nil) else { return reply(n, "no picture: \(String(describing: error))") }
            let out = c["out"] as! String
            let rep = NSBitmapImageRep(cgImage: cg)
            let data = out.hasSuffix(".png") ? rep.representation(using: .png, properties: [:]) : rep.representation(using: .jpeg, properties: [.compressionFactor: 0.95])
            do { try data!.write(to: URL(fileURLWithPath: out)); reply(n) } catch { reply(n, error.localizedDescription) }
        }
    default:
        p.window.close(); pages[id] = nil; reply(n)
    }
}

let app = NSApplication.shared
app.setActivationPolicy(.prohibited)
DispatchQueue.global().async {
    while let line = readLine(strippingNewline: true) {
        guard let c = try? JSONSerialization.jsonObject(with: Data(line.utf8)) as? [String: Any] else { continue }
        DispatchQueue.main.async { run(c) }
    }
    exit(0)
}
app.run()
