// render <events.json> <out.wav>: plays the parts through Apple's built-in orchestra, faster than real time.
import AVFoundation
let a = CommandLine.arguments
let j = try JSONSerialization.jsonObject(with: Data(contentsOf: URL(fileURLWithPath: a[1]))) as! [String: Any]
let band = j["band"] as! [String: [Double]], length = j["length"] as! Double
let bank = URL(fileURLWithPath: "/System/Library/Components/CoreAudio.component/Contents/Resources/gs_instruments.dls")
let fmt = AVAudioFormat(standardFormatWithSampleRate: 44100, channels: 2)!
let engine = AVAudioEngine(), bus = AVAudioMixerNode(), hall = AVAudioUnitReverb()
engine.attach(bus); engine.attach(hall)
hall.loadFactoryPreset([.largeHall, .mediumRoom, .plate, .mediumHall][(j["room"] as? Int) ?? 0]); hall.wetDryMix = Float((j["wet"] as? Double) ?? 26)
engine.connect(bus, to: hall, format: fmt); engine.connect(hall, to: engine.mainMixerNode, format: fmt)
try engine.enableManualRenderingMode(.offline, format: fmt, maximumFrameCount: 256)
var players: [String: AVAudioUnitSampler] = [:]
let used = Set((j["notes"] as! [[Any]]).map { $0[0] as! String })
for (name, b) in band where used.contains(name) {
  let s = AVAudioUnitSampler(); engine.attach(s); engine.connect(s, to: bus, format: fmt); players[name] = s
}
engine.mainMixerNode.outputVolume = 0.35
try engine.start()
for (name, s) in players {
  let b = band[name]!
  // Apple's recorded orchestra when GarageBand's sounds are installed, the plain system bank otherwise
  let exs = (j["samples"] as? [String: String])?[name].map { URL(fileURLWithPath: $0) }
  if let u = exs, FileManager.default.fileExists(atPath: u.path) {
    do { try s.loadInstrument(at: u) } catch { print("fallback", name, error.localizedDescription)
      try s.loadSoundBankInstrument(at: bank, program: UInt8(b[0]), bankMSB: 0x79, bankLSB: 0) }
  } else { try s.loadSoundBankInstrument(at: bank, program: UInt8(b[0]), bankMSB: name == "pc" ? 0x78 : 0x79, bankLSB: 0) }
  if exs != nil, let up = (j["lift"] as? [String: Double])?[name] { s.overallGain = Float(up) }
  s.pan = Float(b[1]); s.volume = Float(b[2])
}
struct Ev { let t: Double; let on: Bool; let s: AVAudioUnitSampler; let p: UInt8; let v: UInt8; let key: String }
var evs: [Ev] = []
for n in j["notes"] as! [[Any]] {
  let i = n[0] as! String, t = (n[1] as! NSNumber).doubleValue, d = (n[2] as! NSNumber).doubleValue
  let p = UInt8((n[3] as! NSNumber).intValue), v = UInt8((n[4] as! NSNumber).intValue)
  evs.append(Ev(t: t, on: true, s: players[i]!, p: p, v: v, key: "\(i)\(p)")); evs.append(Ev(t: t + d, on: false, s: players[i]!, p: p, v: 0, key: "\(i)\(p)"))
}
struct CC { let t: Double; let s: AVAudioUnitSampler; let v: UInt8 }
var ccs = (j["cc"] as! [[Any]]).compactMap { c -> CC? in
  guard let s = players[c[0] as! String] else { return nil }
  return CC(t: (c[1] as! NSNumber).doubleValue, s: s, v: UInt8((c[2] as! NSNumber).intValue)) }.sorted { $0.t < $1.t }
var q = 0
var bends = ((j["pb"] as? [[Any]]) ?? []).compactMap { c -> (Double, AVAudioUnitSampler, UInt16)? in
  guard let s = players[c[0] as! String] else { return nil }
  return ((c[1] as! NSNumber).doubleValue, s, UInt16(max(0, min(16383, (c[2] as! NSNumber).intValue)))) }.sorted { $0.0 < $1.0 }
var w = 0
evs.sort { $0.t != $1.t ? $0.t < $1.t : (!$0.on && $1.on) }
var held: [String: Int] = [:]
let buf = AVAudioPCMBuffer(pcmFormat: engine.manualRenderingFormat, frameCapacity: 256)!
let out = try AVAudioFile(forWriting: URL(fileURLWithPath: a[2]), settings: fmt.settings)
var k = 0
let total = AVAudioFramePosition(length * 44100)
while engine.manualRenderingSampleTime < total {
  let now = Double(engine.manualRenderingSampleTime) / 44100
  while q < ccs.count && ccs[q].t <= now { ccs[q].s.sendController(11, withValue: ccs[q].v, onChannel: 0); q += 1 }
  while w < bends.count && bends[w].0 <= now { bends[w].1.sendPitchBend(bends[w].2, onChannel: 0); w += 1 }
  while k < evs.count && evs[k].t <= now {
    let e = evs[k]; k += 1
    if e.on { held[e.key, default: 0] += 1; e.s.startNote(e.p, withVelocity: e.v, onChannel: 0) }
    else { held[e.key, default: 1] -= 1; if held[e.key]! == 0 { e.s.stopNote(e.p, onChannel: 0) } }
  }
  if try engine.renderOffline(256, to: buf) == .success { try out.write(from: buf) }
}
