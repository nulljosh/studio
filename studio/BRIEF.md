# Writing one song

One file, `songs/<id>.py`, on the engine in `band.py`. Read `band.py` lines 60-200 first, then four finished scores: `bowie.py` and `velvet.py` (band), `armstrong.py` (swing), `floyd.py` (slow, long). Rap: `polite.py`, `mac.py`, `kanye.py` (samples one of our own songs through `chop.py`). Don't change any file that isn't your own song.

## What good means here
- **Original.** New title, tune, riff, bass line, drum pattern and words. Never a real song's title, hook, riff, chord-plus-rhythm signature, characters or catchphrases. Think of the artist's three most famous songs and stay clear of them. No artist's name in the words.
- **You can tell who it is like.** Tempo, chords, form, instruments, drum feel and way of telling a story come from that artist's records.
- **The words land.** One plain object carries the song, and nobody names the feeling. The last verse moves the object; it doesn't explain it. Two coffee cups after a breakup made the listener nearly cry. Plain speech, concrete things, dry humour welcome, real rhymes. No "neon", "echoes", "shadows", "whispers", "tapestry", "ghost". No slurs, no strong swearing, nothing sexual.
- **Not a loop.** Every verse gets its own tune, choruses come back changed, drums and guitar parts have two-bar or four-bar patterns. `repeat.py` must say under 20% exact repeats.
- **Dynamics.** Verses `vel` .78-.92, choruses 1.0-1.1, one section that drops right down. Parts join and leave. Someone always rests.
- 2:20 to 4:20 long. 8 or more sections. Title of 2 to 6 words.

## The format
- `s = Song(title, bpm, {tracks}, swing=, unit=8 for swung eighths, seed=, by="In the spirit of <Artist>")`. Copy the artist's name exactly as given to you.
- Keys: `ld` is the tune the singer will sing (program 54, or 66 sax for jazz and soul; never a piano). The bass key must be `bs`. Drums `dr`. Lead guitar `so`, `gt` or `fz` (these three get a loud amp). Backing voices `bv`.
- Instruments that sound good: programs 0 1 piano, 4 electric piano, 7 clavinet, 11 vibraphone, 16 organ, 18 church organ, 24 25 acoustic guitar, 26 27 28 clean electric, 29 30 loud electric, 32 upright bass, 33 34 electric bass, 38 39 synth bass, 40 fiddle, 48 strings, 50 synth strings, 52 53 choir and voices, 54 the tune, 56 trumpet, 57 trombone, 59 muted trumpet, 60 horn, 61 brass, 62 synth brass, 65 66 sax, 68 oboe, 71 clarinet, 73 flute, 81 synth lead, 89 90 pads. Nothing else (no harmonica, no accordion, no banjo, no sitar: use the nearest from this list).
- Drum kits: Roots, SoCal, Motown Revisited, Retro Rock, Barn, Garage, Liverpool, Portland, Neo Soul, Speakeasy (all "... Kit"). `kit(name, pan-ish gain, gm=8)`; for an 808 or drum machine `kit("Roots Kit", -9, gm=25)`.
- Drum letters: K kick, S snare, X stick, H hat, O open hat, P pedal, R ride, B bell, C crash, D second crash, T tambourine, L clap, 1 2 3 toms high to low, s shaker, G ghost snare. Hits: `x` normal, `X` loud, `o` soft, `g` ghost, `r t q` rolls. 16 characters a bar in 4/4.
- A tune is bars split by `|`, each adding up to exactly the bar (waltz: `Song(..., meter=3)`, then 12 characters a bar in the drum rows). `/D5:1` slides in (guitar and bass only). Keep the tune between A3 and D6, and leave rests to breathe: a singer sings it. About one note a syllable.
- Guitar bars: `strum` letters D d U u m p, `pick` numbers. Bass degrees R O 5 3 6 7 4 2 A a. Bass notes in a `lead` line must not go under E1.
- Rap verses: put the words in, and keep a riff, sample or horn answering; the tune plays the hooks. Eight lines to eight bars, internal rhymes. Set `s.feel = "hiphop"`.
- End with `s.end(...)`, then `s.own_drums = True; s.drums_over = -2..2; s.space = .5..1.3; s.ride = {"section": dB}` and `s.tag = "singing, ..."; s.wet = .1`. Set `s.feel` to the nearest of funk soul hiphop pop rock neworleans latin jazz afrobeat.
- Sampling: `s.record = dict(song="<one of our ids>", up=<semitones>, parts={"A": bar, ...}, cuts=[...])` and `chop.note_in(s)`, exactly as `kanye.py` does. The chords of the cut, moved up, must match the chords in your section; it stops and tells you when they don't. Sources already built: marvin stevie otis mac miles joni sinatra armstrong clairo simon. Don't use the same source with the same cuts as another song.

## Before you say a song is done
`export PATH=$HOME/.local/bin:$PATH`, then `python3 song.py --check <id>` must say faults 0, silent gaps [], tune on the chord 90% or more, and list no notes out of range; `uv run -q --with numpy repeat.py <id>` must say under 20%. **Never run `song.py` without `--check`, never run `real.py`, `gb.sh` or `batch.sh`, and never open GarageBand:** builds run on their own, one at a time.
