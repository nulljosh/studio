// The mixing desk. It runs on the sound thread, so it never waits, never makes anything, and never frees anything.
import Foundation
import os

struct Hit { let at, length, lane: Int; let sample: Sample; let rate: Double; let gain: Float }
/// Every note of a song in playing order, already turned into sound positions.
final class Reel: Sendable { let hits: [Hit], end: Int; init(hits: [Hit], end: Int) { self.hits = hits; self.end = end } }

final class Core: @unchecked Sendable {
    static let lanes = 32
    private struct Sounding { var on = false, lane = 0, wait = 0, left = 0; var data: UnsafeMutablePointer<Float>?; var count = 0, loopA = 0, loopB = 0; var at = 0.0, rate = 1.0; var gain: Float = 0, env: Float = 1, fall: Float = 1 }
    private let many = 128, voices: UnsafeMutablePointer<Sounding>, level: UnsafeMutablePointer<Float>, now: UnsafeMutablePointer<Float>, spot: UnsafeMutablePointer<Int>, send: UnsafeMutablePointer<Float>
    private let lock: UnsafeMutablePointer<os_unfair_lock>
    // left for the sound thread to pick up, behind the lock
    private var fresh: Reel?, jump = -1, wanted = false, taps: [Hit] = [], old: [Reel] = []
    // the sound thread's own
    private var reel: Reel?, cursor = 0, running = false, turn = 0, room = Room()

    init() {
        voices = .allocate(capacity: many); voices.initialize(repeating: Sounding(), count: many)
        level = .allocate(capacity: Self.lanes * 2); level.initialize(repeating: 0, count: Self.lanes * 2); now = .allocate(capacity: Self.lanes * 2); now.initialize(repeating: 0, count: Self.lanes * 2)
        spot = .allocate(capacity: 1); spot.initialize(to: 0); send = .allocate(capacity: 8192); send.initialize(repeating: 0, count: 8192); lock = .allocate(capacity: 1); lock.initialize(to: os_unfair_lock()); taps.reserveCapacity(64)
    }
    deinit { voices.deallocate(); level.deallocate(); now.deallocate(); spot.deallocate(); send.deallocate(); lock.deallocate(); room.free() }

    private func hold(_ f: () -> Void) { os_unfair_lock_lock(lock); f(); os_unfair_lock_unlock(lock) }
    func load(_ r: Reel) { hold { fresh = r; old.append(r); if old.count > 6 { old.removeFirst() } } }   // the last few are kept, so none is freed on the sound thread
    func seek(_ frame: Int) { hold { jump = max(0, frame) }; spot.pointee = max(0, frame) }
    func run(_ on: Bool) { hold { wanted = on } }
    func tap(_ h: Hit) { hold { if taps.count < 60 { taps.append(h) } } }
    func set(_ lane: Int, volume: Double, pan: Double) { guard lane < Self.lanes else { return }; let a = (max(-1, min(1, pan)) + 1) * .pi / 4; level[lane * 2] = Float(volume * cos(a) * 1.41); level[lane * 2 + 1] = Float(volume * sin(a) * 1.41) }
    var frame: Int { spot.pointee }

    private func find(_ f: Int) -> Int { guard let reel else { return 0 }; var lo = 0, hi = reel.hits.count; while lo < hi { let m = (lo + hi) / 2; if reel.hits[m].at < f { lo = m + 1 } else { hi = m } }; return lo }
    private func start(_ h: Hit, _ wait: Int) {
        let v = voices + turn; turn = (turn + 1) % many; let s = h.sample
        v.pointee = Sounding(on: true, lane: h.lane, wait: wait, left: s.whole ? Int.max : h.length, data: s.data, count: s.count, loopA: s.loopA, loopB: s.loopB, at: 0, rate: h.rate, gain: h.gain * s.level, env: 1, fall: Float(exp(-5 / max(200, s.ring * Sounds.rate))))
    }
    private func hush() { for i in 0..<many where voices[i].on { voices[i].left = 0; voices[i].fall = 0.995; if voices[i].wait > 0 { voices[i].on = false } } }

    private var under: (Float, Float) = (0, 0), top: (Float, Float) = (0, 0)
    private func finish(_ x: Float, _ side: Int) -> Float {
        if side == 0 { under.0 += 0.0212 * (x - under.0); top.0 += 0.35 * (x - top.0); return 1.05 * (x * 0.45 + top.0 * 0.55) + 0.5 * under.0 }
        under.1 += 0.0212 * (x - under.1); top.1 += 0.35 * (x - top.1); return 1.05 * (x * 0.45 + top.1 * 0.55) + 0.5 * under.1
    }

    func render(_ n: Int, _ L: UnsafeMutablePointer<Float>, _ R: UnsafeMutablePointer<Float>) {
        guard n <= 8192 else { return }
        for i in 0..<n { L[i] = 0; R[i] = 0; send[i] = 0 }
        if os_unfair_lock_trylock(lock) {
            if let f = fresh { reel = f; fresh = nil; cursor = find(spot.pointee) }
            if jump >= 0 { spot.pointee = jump; jump = -1; hush(); cursor = find(spot.pointee) }
            if wanted != running { running = wanted; if !running { hush() } }
            for h in taps { start(h, 0) }; taps.removeAll(keepingCapacity: true)
            os_unfair_lock_unlock(lock)
        }
        if running, let reel {
            let p = spot.pointee, to = p + n
            reel.hits.withUnsafeBufferPointer { h in while cursor < h.count, h[cursor].at < to { start(h[cursor], max(0, h[cursor].at - p)); cursor += 1 } }
            spot.pointee = to
        }
        let step = 1 / Float(n)
        for i in 0..<many where voices[i].on {
            var v = voices[i]; let d = v.data!, a = now[v.lane * 2], b = now[v.lane * 2 + 1], da = (level[v.lane * 2] - a) * step, db = (level[v.lane * 2 + 1] - b) * step
            var k = v.wait; v.wait = 0
            while k < n {
                let w = Int(v.at); if w >= v.count { v.on = false; break }
                let x = (d[w] + (d[w + 1] - d[w]) * Float(v.at - Double(w))) * v.gain * v.env, l = x * (a + da * Float(k)), r = x * (b + db * Float(k))
                L[k] += l; R[k] += r; send[k] += l + r
                v.at += v.rate; if v.loopB > 0, v.at >= Double(v.loopB) { v.at -= Double(v.loopB - v.loopA) }
                v.left -= 1; if v.left < 0 { v.env *= v.fall; if v.env < 0.0002 { v.on = false; break } }
                k += 1
            }
            voices[i] = v
        }
        for i in 0..<Self.lanes * 2 { now[i] = level[i] }
        room.add(n, send, L, R)
        // the finish: a little more weight underneath, the glare above 3 kHz eased back, and a soft ceiling
        for i in 0..<n { L[i] = tanhf(finish(L[i], 0)); R[i] = tanhf(finish(R[i], 1)) }
    }
}

/// A small wooden room, so nothing sounds like it was played inside a computer.
private struct Room {
    private struct Line { let d: UnsafeMutablePointer<Float>, n: Int; var i = 0, last: Float = 0; init(_ n: Int) { self.n = n; d = .allocate(capacity: n); d.initialize(repeating: 0, count: n) } }
    private var left = [1557, 1277, 1422, 1188].map { Line($0) }, right = [1580, 1300, 1445, 1211].map { Line($0) }, smear = [556, 225, 579, 248].map { Line($0) }
    mutating func add(_ n: Int, _ x: UnsafeMutablePointer<Float>, _ L: UnsafeMutablePointer<Float>, _ R: UnsafeMutablePointer<Float>) {
        for k in 0..<n {
            let v = x[k] * 0.05
            var a: Float = 0, b: Float = 0
            for j in 0..<4 { a += Self.comb(&left[j], v); b += Self.comb(&right[j], v) }
            a = Self.pass(&smear[1], Self.pass(&smear[0], a)); b = Self.pass(&smear[3], Self.pass(&smear[2], b)); L[k] += a; R[k] += b
        }
    }
    private static func comb(_ l: inout Line, _ x: Float) -> Float { let y = l.d[l.i]; l.last += 0.55 * (y - l.last); l.d[l.i] = x + l.last * 0.8 + 1e-18; l.i += 1; if l.i == l.n { l.i = 0 }; return y }
    private static func pass(_ l: inout Line, _ x: Float) -> Float { let y = l.d[l.i], out = y - x; l.d[l.i] = x + y * 0.5; l.i += 1; if l.i == l.n { l.i = 0 }; return out }
    func free() { for l in left + right + smear { l.d.deallocate() } }
}

extension Project {
    /// turns the notes into sound positions, making any sound that isn't there yet
    func reel() -> Reel {
        let beat = 60 / bpm * Sounds.rate; var hits: [Hit] = []; hits.reserveCapacity(lanes.reduce(0) { $0 + $1.notes.count })
        for (i, l) in lanes.enumerated().prefix(Core.lanes) { for b in l.notes { hits.append(Self.hit(l.voice, b.pitch, b.force, at: Int(b.start * beat), length: Int(b.length * beat), lane: i)) } }
        hits.sort { $0.at < $1.at }; return Reel(hits: hits, end: Int(beats * beat))
    }
    static func hit(_ v: Voice, _ pitch: Int, _ force: Double, at: Int, length: Int, lane: Int) -> Hit {
        let s = Sounds.shared.sample(v, pitch); return Hit(at: at, length: length, lane: lane, sample: s, rate: s.whole ? 1 : pow(2, Double(pitch - s.root) / 12), gain: Float(pow(force, 1.5)))
    }
    func levels(_ core: Core) { for (i, l) in lanes.enumerated() { core.set(i, volume: loudness(l), pan: l.pan) } }
}
