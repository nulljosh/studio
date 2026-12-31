// Plays the songs, and tells the lock screen, headphones and media keys what is on.
import AVFoundation
import Combine
import MediaPlayer
import SwiftUI

@MainActor final class Player: ObservableObject {
    @Published private(set) var song: Song?
    @Published private(set) var score: Score?
    @Published private(set) var playing = false
    @Published private(set) var problem: String?
    @AppStorage("shuffle") var shuffle = false
    @AppStorage("lastSong") private var last = ""
    let library: Library
    private let av = AVPlayer(); private var list: [Song] = [], played: [Song] = [], bag = Set<AnyCancellable>(), watch: AnyCancellable?, loading: Task<Void, Never>?, target: Double?, seeks = 0

    init(library: Library) {
        self.library = library
        #if os(iOS)
        try? AVAudioSession.sharedInstance().setCategory(.playback, mode: .default)
        NotificationCenter.default.publisher(for: AVAudioSession.interruptionNotification).receive(on: RunLoop.main).sink { [weak self] n in
            guard let raw = n.userInfo?[AVAudioSessionInterruptionOptionKey] as? UInt, AVAudioSession.InterruptionOptions(rawValue: raw).contains(.shouldResume) else { return }
            self?.av.play()
        }.store(in: &bag)
        #endif
        av.publisher(for: \.timeControlStatus).receive(on: RunLoop.main).sink { [weak self] s in
            guard let self else { return }
            let on = s != .paused; if on != playing { playing = on }; tell()
        }.store(in: &bag)
        NotificationCenter.default.publisher(for: .AVPlayerItemDidPlayToEndTime).receive(on: RunLoop.main).sink { [weak self] n in
            guard let self, n.object as? AVPlayerItem === av.currentItem else { return }
            next()
        }.store(in: &bag)
        let c = MPRemoteCommandCenter.shared()
        c.playCommand.addTarget { [weak self] _ in self?.start(); return .success }
        c.pauseCommand.addTarget { [weak self] _ in self?.av.pause(); return .success }
        c.togglePlayPauseCommand.addTarget { [weak self] _ in self?.toggle(); return .success }
        c.nextTrackCommand.addTarget { [weak self] _ in self?.next(); return .success }
        c.previousTrackCommand.addTarget { [weak self] _ in self?.back(); return .success }
        c.changePlaybackPositionCommand.addTarget { [weak self] e in
            guard let e = e as? MPChangePlaybackPositionCommandEvent else { return .commandFailed }
            self?.seek(e.positionTime); return .success
        }
    }
    /// where the song is now, in seconds. While a jump is on its way it says where it is going.
    var now: Double { let t = target ?? av.currentTime().seconds; return t.isFinite ? max(0, t) : 0 }
    var length: Double { song?.seconds ?? 1 }
    var quiet: Bool { get { av.isMuted } set { av.isMuted = newValue } }

    /// gets a song ready without making a sound: the last one you heard, or the first on the list
    func ready() { if song == nil, let s = library.songs.first(where: { $0.id == last }) ?? library.songs.first { load(s) } }
    func play(_ s: Song, from songs: [Song]? = nil) {
        if let songs { list = songs }
        if s.id == song?.id { toggle(); return }
        if let song { played.append(song) }
        load(s); start()
    }
    func toggle() { playing ? av.pause() : start() }
    func pause() { av.pause() }
    private func start() {
        guard song != nil else { return }
        if av.currentItem?.status == .failed, let song { load(song) }
        #if os(iOS)
        try? AVAudioSession.sharedInstance().setActive(true)
        #endif
        av.play()
    }
    private var order: [Song] { list.isEmpty ? library.songs : list }
    func next() {
        guard let song, !order.isEmpty else { return }
        let i = order.firstIndex { $0.id == song.id } ?? -1
        let s = shuffle ? order.filter { $0.id != song.id }.randomElement() ?? song : order[(i + 1) % order.count]
        played.append(song); load(s); start()
    }
    func back() {
        guard let song, !order.isEmpty else { return }
        if now > 4 { seek(0); return }
        let was = playing, i = order.firstIndex { $0.id == song.id } ?? 0
        load(played.popLast() ?? order[(i - 1 + order.count) % order.count]); if was { start() }
    }
    func seek(_ t: Double) {
        let t = min(max(0, t), length - 0.2); target = t; seeks += 1; let mine = seeks; objectWillChange.send()
        av.seek(to: CMTime(seconds: t, preferredTimescale: 600), toleranceBefore: .zero, toleranceAfter: .zero) { [weak self] _ in
            Task { @MainActor [weak self] in
                guard let self, seeks == mine else { return }   // only the newest jump decides
                target = nil; objectWillChange.send(); tell()
            }
        }
    }
    private func load(_ s: Song) {
        loading?.cancel(); song = s; score = nil; problem = nil; target = nil; last = s.id
        let item = AVPlayerItem(url: library.sound(s))
        watch = item.publisher(for: \.status).receive(on: RunLoop.main).sink { [weak self] st in if st == .failed { self?.problem = "This song wouldn't play. Check your connection and press play again."; self?.av.pause() } }
        av.replaceCurrentItem(with: item); art = nil; tell()
        loading = Task {
            async let picture = library.cover(s.id, small: false)
            if let got = try? await library.score(s), !Task.isCancelled { score = got }
            if let p = await picture, !Task.isCancelled { art = MPMediaItemArtwork(boundsSize: p.size) { _ in p }; tell() }
        }
    }
    private var art: MPMediaItemArtwork?
    private func tell() {
        guard let song else { return }
        var i: [String: Any] = [MPMediaItemPropertyTitle: song.title, MPMediaItemPropertyArtist: song.credit, MPMediaItemPropertyAlbumTitle: "Mixtape", MPMediaItemPropertyPlaybackDuration: song.seconds, MPNowPlayingInfoPropertyElapsedPlaybackTime: now, MPNowPlayingInfoPropertyPlaybackRate: playing ? 1.0 : 0.0]
        i[MPMediaItemPropertyArtwork] = art
        MPNowPlayingInfoCenter.default().nowPlayingInfo = i
        #if os(macOS)
        MPNowPlayingInfoCenter.default().playbackState = playing ? .playing : .paused
        #endif
    }
}
