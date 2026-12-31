// Every instrument in the app, worked out from scratch: plucked strings, hammers, reeds, bows and drums. Each note is made once, kept, and played back at the right pitch.
import Foundation

/// One made note. The memory is never given back, so the sound thread can always trust it.
struct Sample {
    let data: UnsafeMutablePointer<Float>, count: Int, loopA: Int, loopB: Int   // loopB 0: it dies away by itself
    let root: Int, level: Float, ring: Double   // ring: seconds it takes to fade once the key is let go
    let whole: Bool   // drums always play to the end
}

final class Sounds: @unchecked Sendable {
    static let shared = Sounds(), rate = 44100.0
    private let lock = NSLock(); private var made: [String: Sample] = [:]
    func sample(_ v: Voice, _ pitch: Int) -> Sample {
        let root = v == .drums ? pitch : pitch / 3 * 3 + 1, id = "\(v.rawValue) \(root)"
        lock.lock(); defer { lock.unlock() }
        if let s = made[id] { return s }
        var maker = Maker(seed: UInt64(root * 131 + 7)); let s = maker.make(v, root); made[id] = s; return s
    }
}

private struct Maker {
    let sr = Sounds.rate; var s: UInt64
    init(seed: UInt64) { s = seed &* 0x9E3779B97F4A7C15 | 1 }
    mutating func noise() -> Double { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return Double(Int64(bitPattern: s)) / Double(Int64.max) }

    mutating func make(_ v: Voice, _ p: Int) -> Sample {
        let f = 440 * pow(2, Double(p - 69) / 12)
        switch v {
        case .piano: return done(piano(f), p, 0.18)
        case .keys: return done(electric(f), p, 0.16)
        case .organ: return held(organ(f), p, from: 0.4, to: 1.6, 0.06, 0.8)
        case .acoustic: return done(body(pluck(f, 3.4, bright: 0.62, hold: 0.9965)), p, 0.12)
        case .electric: return done(low(pluck(f, 3.6, bright: 0.42, hold: 0.9978), 2500), p, 0.1)
        case .crunch: return done(low(low(drive(pluck(f, 3.6, bright: 0.5, hold: 0.9988), 14), 3400), 4200), p, 0.09, 0.75)
        case .bass: return done(low(add(pluck(f, 3, bright: 0.24, hold: 0.9982), sine(f, 3, fall: 1.3), 0.75), 1500), p, 0.07, 1.15)
        case .synthBass: return held(sweep(saws(f, 2, [0, 0.03], sub: 0.8), from: 1500, to: 380, in: 0.22), p, from: 0.8, to: 1.8, 0.06, 1.1)
        case .strings: return held(low(soft(saws(f, 4, [-0.09, -0.04, 0, 0.05, 0.1]), 0.16), min(5200, 1400 + f * 2.4)), p, from: 1, to: 3.6, 0.32)
        case .choir: return held(low(throat(soft(saws(f, 4, [-0.1, -0.03, 0.04, 0.11]), 0.2)), 3800), p, from: 1, to: 3.6, 0.35)
        case .brass: return held(sweep(soft(saws(f, 2.6, [-0.02, 0.025]), 0.03), from: 500 + f, to: 1500 + f * 2.2, in: 0.09), p, from: 0.7, to: 2.3, 0.1)
        case .reed: return held(reed(f), p, from: 0.8, to: 2.6, 0.1)
        case .flute: return held(flute(f), p, from: 0.8, to: 2.6, 0.12, 0.9)
        case .lead: return held(low(soft(wobble(f, 3), 0.012), min(6000, 1500 + f * 3)), p, from: 0.9, to: 2.7, 0.12)
        case .pad: return held(low(soft(saws(f, 4.4, [-0.12, -0.05, 0.02, 0.08, 0.13]), 0.5), 900 + f), p, from: 1.4, to: 4, 0.7, 0.85)
        case .bells: return done(bells(f), p, 0.5, 0.9)
        case .drums: return drum(p)
        }
    }

    // ---- finishing
    private func done(_ x: [Double], _ p: Int, _ ring: Double, _ level: Double = 1) -> Sample { pack(x, p, 0, 0, ring, level) }
    /// a held note goes round and round: the end of the loop is blended into the part before its start, so there is no click
    private func held(_ x: [Double], _ p: Int, from: Double, to: Double, _ ring: Double, _ level: Double = 1) -> Sample {
        var x = x; let a = Int(from * sr), b = min(x.count - 1, Int(to * sr)), mixIn = min(a, Int(0.25 * sr))
        for i in 0..<mixIn { let k = Double(i) / Double(mixIn); x[b - mixIn + i] = x[b - mixIn + i] * cos(k * .pi / 2) + x[a - mixIn + i] * sin(k * .pi / 2) }
        return pack(Array(x[0...b]), p, a, b, ring, level)
    }
    private func pack(_ x: [Double], _ p: Int, _ a: Int, _ b: Int, _ ring: Double, _ level: Double, whole: Bool = false) -> Sample {
        // equally loud to begin with: measured over the first half second
        let n = min(x.count, Int(0.5 * sr)); let loud = sqrt(x[0..<n].reduce(0) { $0 + $1 * $1 } / Double(max(1, n))), peak = x.map(abs).max() ?? 1
        let g = whole ? 0.8 / max(peak, 1e-6) : min(0.17 / max(loud, 1e-6), 0.95 / max(peak, 1e-6)), d = UnsafeMutablePointer<Float>.allocate(capacity: x.count + 1), tail = min(400, x.count)
        for i in x.indices { d[i] = Float(x[i] * g * (b == 0 && i >= x.count - tail ? Double(x.count - i) / Double(tail) : 1)) }
        d[x.count] = b > 0 ? d[a] : 0
        return Sample(data: d, count: x.count, loopA: a, loopB: b, root: p, level: Float(level), ring: ring, whole: whole)
    }

    // ---- building blocks
    private func low(_ x: [Double], _ cut: Double) -> [Double] { var a = 0.0, b = 0.0; let k = 1 - exp(-2 * .pi * min(cut, 18000) / sr); return x.map { a += k * ($0 - a); b += k * (a - b); return b } }
    private func high(_ x: [Double], _ cut: Double) -> [Double] { let l = low(x, cut); return zip(x, l).map { $0 - $1 } }
    private func drive(_ x: [Double], _ g: Double) -> [Double] { x.map { tanh($0 * g) } }
    private func add(_ a: [Double], _ b: [Double], _ g: Double) -> [Double] { (0..<min(a.count, b.count)).map { a[$0] + b[$0] * g } }
    private func soft(_ x: [Double], _ rise: Double) -> [Double] { let n = max(1, Int(rise * sr)); return x.enumerated().map { $0 < n ? $1 * (0.5 - 0.5 * cos(.pi * Double($0) / Double(n))) : $1 } }
    private func sine(_ f: Double, _ sec: Double, fall: Double) -> [Double] { (0..<Int(sec * sr)).map { let t = Double($0) / sr; return sin(2 * .pi * f * t) * exp(-t * fall) * min(1, t * 300) } }
    private func band(_ x: [Double], _ f: Double, _ q: Double) -> [Double] {
        let w = 2 * .pi * min(f, 15000) / sr, al = sin(w) / (2 * q), a0 = 1 + al, b = al / a0, a1 = -2 * cos(w) / a0, a2 = (1 - al) / a0; var x1 = 0.0, x2 = 0.0, y1 = 0.0, y2 = 0.0
        return x.map { v in let y = b * (v - x2) - a1 * y1 - a2 * y2; x2 = x1; x1 = v; y2 = y1; y1 = y; return y }
    }
    /// saw waves a little out of tune with each other, with the corners rounded so they don't buzz
    private mutating func saws(_ f: Double, _ sec: Double, _ cents: [Double], sub: Double = 0) -> [Double] {
        var out = [Double](repeating: 0, count: Int(sec * sr))
        for c in cents {
            let dt = f * pow(2, c / 12) / sr; var ph = abs(noise())
            for i in out.indices { var v = 2 * ph - 1; if ph < dt { let t = ph / dt; v -= t + t - t * t - 1 } else if ph > 1 - dt { let t = (ph - 1) / dt; v -= t * t + t + t + 1 }; out[i] += v; ph += dt; if ph >= 1 { ph -= 1 } }
        }
        if sub > 0 { for i in out.indices { out[i] += sub * Double(cents.count) * sin(.pi * 2 * f * Double(i) / sr) } }
        return out
    }
    private func sweep(_ x: [Double], from: Double, to: Double, in time: Double) -> [Double] {
        var a = 0.0, b = 0.0; return x.enumerated().map { i, v in let cut = to + (from - to) * exp(-Double(i) / sr / time), k = 1 - exp(-2 * .pi * min(cut, 15000) / sr); a += k * (v - a); b += k * (a - b); return b }
    }

    // ---- the instruments
    /// a string: a burst of noise going round a loop as long as one wave, losing a little top each time
    private mutating func pluck(_ f: Double, _ sec: Double, bright: Double, hold: Double) -> [Double] {
        let want = sr / f - 0.5, n = max(2, Int(want)), frac = want - Double(n), keep = pow(hold, 110 / max(60, f) * 1.6 + 0.4); var line = [Double](repeating: 0, count: n + 1), last = 0.0
        for i in 0...n { last += bright * (noise() - last); line[i] = last }
        let spot = max(1, Int(Double(n) * 0.18)), dry = line; for i in 0...n { line[i] = dry[i] - 0.85 * dry[(i + spot) % (n + 1)] }   // plucked near the bridge
        let mean = line.reduce(0, +) / Double(n + 1); for i in line.indices { line[i] -= mean }
        var out = [Double](repeating: 0, count: Int(sec * sr)), at = 0, before = 0.0
        for i in out.indices { let a = line[at], next = line[(at + 1) % (n + 1)], v = a * (1 - frac) + next * frac; out[i] = v; line[at] = keep * (0.5 * v + 0.5 * before); before = v; at = (at + 1) % (n + 1) }
        return out
    }
    private func body(_ x: [Double]) -> [Double] { let a = band(x, 105, 3), b = band(x, 210, 4), c = band(x, 400, 3); return x.indices.map { x[$0] * 0.75 + a[$0] * 1.1 + b[$0] * 0.9 + c[$0] * 0.5 } }
    private mutating func piano(_ f: Double) -> [Double] {
        let sec = f < 500 ? 5.0 : 3.2, stiff = 0.00012 + f * 0.0000006; var out = [Double](repeating: 0, count: Int(sec * sr))
        for n in 1...16 {
            let fn = f * Double(n) * sqrt(1 + stiff * Double(n * n)); if fn > 9000 { break }
            let amp = pow(Double(n), -1.15) * (n % 7 == 0 ? 0.35 : 1) * exp(-fn / 4200), fall = 0.5 + f / 420 + Double(n) * 0.28
            for (d, g) in [(0.9997, 0.5), (1.0004, 0.5)] { let w = 2 * .pi * fn * d / sr; for i in out.indices { let t = Double(i) / sr, e = 0.72 * exp(-t * fall * 1.7) + 0.28 * exp(-t * fall * 0.45); out[i] += amp * g * e * sin(w * Double(i)) } }
        }
        var knock = (0..<Int(0.06 * sr)).map { _ in noise() }; knock = low(knock, 900 + f); for i in knock.indices { out[i] += knock[i] * 0.45 * exp(-Double(i) / sr * 90) }
        return soft(out, 0.0025)
    }
    private func electric(_ f: Double) -> [Double] {
        (0..<Int(4 * sr)).map { i in let t = Double(i) / sr, w = 2 * .pi * f * t; let tine = 0.22 * exp(-t * 14) * sin(w * 14.02), bite = (0.9 * exp(-t * 3.2) + 0.18) * sin(w); return (sin(w + bite + tine) + 0.25 * sin(w * 2) * exp(-t * 2)) * exp(-t * (0.75 + f / 900)) * min(1, t * 500) }
    }
    private func organ(_ f: Double) -> [Double] {
        let bars: [(Double, Double)] = [(0.5, 0.7), (1, 1), (1.5, 0.5), (2, 0.55), (3, 0.25), (4, 0.2)]
        return soft((0..<Int(1.7 * sr)).map { i in let t = Double(i) / sr, turn = 1 + 0.0012 * sin(2 * .pi * 5.8 * t); return bars.reduce(0) { $0 + $1.1 * sin(2 * .pi * f * $1.0 * t * 1.0 + 0.12 * $1.0 * turn * sin(2 * .pi * 5.8 * t)) } }, 0.008)
    }
    private func wobble(_ f: Double, _ sec: Double) -> [Double] {
        var ph = 0.0; return (0..<Int(sec * sr)).map { i in let t = Double(i) / sr, dt = f * (1 + 0.005 * min(1, max(0, t - 0.25) * 3) * sin(2 * .pi * 5.5 * t)) / sr; ph += dt; if ph >= 1 { ph -= 1 }
            var v = 2 * ph - 1; if ph < dt { let k = ph / dt; v -= k + k - k * k - 1 } else if ph > 1 - dt { let k = (ph - 1) / dt; v -= k * k + k + k + 1 }; return v * 0.6 + 0.5 * sin(2 * .pi * ph) }
    }
    private mutating func reed(_ f: Double) -> [Double] {
        let x = wobble(f, 2.8); let air = low((0..<x.count).map { _ in noise() }, 3000); let a = band(x, 620, 1.4), b = band(x, 1350, 2)
        return soft(low(x.indices.map { x[$0] * 0.4 + a[$0] * 1.2 + b[$0] * 0.4 + air[$0] * 0.05 }, min(3000, 800 + f * 1.6)), 0.035)
    }
    private mutating func flute(_ f: Double) -> [Double] {
        let air = band((0..<Int(2.8 * sr)).map { _ in noise() }, f * 2, 1.2)
        return soft(air.indices.map { i in let t = Double(i) / sr, w = 2 * .pi * f * t + 0.35 * min(1, t * 2) * sin(2 * .pi * 5 * t); return sin(w) + 0.22 * sin(2 * w) + 0.06 * sin(3 * w) + air[i] * (0.12 + 0.5 * exp(-t * 18)) }, 0.05)
    }
    private func throat(_ x: [Double]) -> [Double] { let a = band(x, 640, 4), b = band(x, 1080, 5), c = band(x, 2500, 6), l = low(x, 500); return x.indices.map { l[$0] * 0.5 + a[$0] * 1.5 + b[$0] * 0.9 + c[$0] * 0.12 } }
    private func bells(_ f: Double) -> [Double] { (0..<Int(4 * sr)).map { i in let t = Double(i) / sr, w = 2 * .pi * f * t; return (sin(w) * exp(-t * 1.3) + 0.35 * sin(w * 3.98) * exp(-t * 5) + 0.12 * sin(w * 9.2) * exp(-t * 16)) * (1 + 0.18 * sin(2 * .pi * 5 * t)) * min(1, t * 700) } }

    // ---- drums, by their usual numbers
    private mutating func drum(_ p: Int) -> Sample {
        func hit(_ sec: Double, _ level: Double, _ make: (Double) -> Double) -> Sample { pack((0..<Int(sec * sr)).map { make(Double($0) / sr) }, p, 0, 0, 0.05, level, whole: true) }
        func rush(_ sec: Double) -> [Double] { (0..<Int(sec * sr)).map { _ in noise() } }
        let at = { (x: [Double], t: Double) -> Double in let i = Int(t * Sounds.rate); return i < x.count ? x[i] : 0 }
        switch p {
        case 35, 36: let click = low(rush(0.02), 4000); return hit(0.55, 1.05) { t in let turn: Double = 50 * t + 5.2 * (1 - exp(-t * 32)), boom: Double = sin(2 * Double.pi * turn) * exp(-t * 7.5); return boom + at(click, t) * exp(-t * 260) * 0.7 }
        case 37: let n = band(rush(0.12), 1750, 3); return hit(0.12, 0.5) { t in at(n, t) * exp(-t * 60) + 0.5 * sin(2 * .pi * 880 * t) * exp(-t * 90) }
        case 38, 40: let n = high(low(rush(0.4), 8500), 900); return hit(0.4, 0.78) { t in let turn: Double = 186 * t + 0.8 * (1 - exp(-t * 60)), skin: Double = sin(2 * Double.pi * turn) * 0.75 + 0.4 * sin(2 * Double.pi * 331 * t); return skin * exp(-t * 20) + at(n, t) * 0.75 * exp(-t * 14) }
        case 39: let n = band(rush(0.35), 1300, 1.3); return hit(0.35, 0.6) { t in let r = t < 0.033 ? exp(-(t.truncatingRemainder(dividingBy: 0.011)) * 240) : exp(-(t - 0.033) * 17); return at(n, t) * r }
        case 42, 44: let n = high(rush(0.09), 6500); return hit(0.09, 0.3) { t in at(n, t) * exp(-t * 62) }
        case 46: let n = high(rush(0.6), 6000); return hit(0.6, 0.32) { t in at(n, t) * exp(-t * 7.5) }
        case 49, 57, 55, 52: let n = high(rush(2.2), 3200); return hit(2.2, 0.46) { t in at(n, t) * (exp(-t * 2.1) + 0.8 * exp(-t * 18)) }
        case 51, 53, 59: let n = high(rush(1.2), 4200), bronze = (0..<18).map { _ in 2300 + abs(noise()) * 7400 };   // many small tones, so no single one whistles
            return hit(1.2, 0.3) { t in var ring = 0.0; for f in bronze { ring += sin(2 * Double.pi * f * t + f) }; let wash: Double = at(n, t) * 0.4 * exp(-t * 4), stick: Double = 0.035 * exp(-t * 3.4) + 0.09 * exp(-t * 40); return wash + ring * stick }
        case 41, 43, 45, 47, 48, 50: let f = 70 * pow(2, Double(p - 41) / 11); return hit(0.7, 0.85) { t in let turn: Double = f * t + 1.5 * (1 - exp(-t * 26)); return sin(2 * Double.pi * turn) * exp(-t * 6.5) }
        case 54, 69, 70, 82: let n = high(rush(0.16), 5000); return hit(0.16, 0.28) { t in at(n, t) * min(1, t * 120) * exp(-t * 24) }
        case 56: return hit(0.3, 0.35) { t in let a: Double = sin(2 * Double.pi * 562 * t) > 0 ? 1 : -1, b: Double = sin(2 * Double.pi * 845 * t) > 0 ? 1 : -1; return (a + b) * exp(-t * 14) }
        case 60...68: let f = 190 * pow(2, Double(68 - p) / 9); return hit(0.4, 0.55) { t in let turn: Double = f * t + 0.5 * (1 - exp(-t * 60)); return sin(2 * Double.pi * turn) * exp(-t * 13) }
        default: let f = 700 + Double(p % 12) * 90; return hit(0.12, 0.35) { t in sin(2 * .pi * f * t) * exp(-t * 55) }
        }
    }
}
