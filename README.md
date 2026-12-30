<img src="docs/demo.gif" alt="A song playing: each instrument's notes scroll past in its own colour while the words light up">

Original songs, each in the style of a different artist. Every song is one short Python file of chords, tune, drums and words. GarageBand and Apple's recorded instruments play it.

## The songs

They are in [`web/songs`](web/songs): an MP3 and a MIDI file each. Open the MIDI in GarageBand to see every part on its own track.

<!-- songs -->
| Song | In the style of | Length |
|---|---|---|
| [Half a Mile of Headlights](web/songs/mayer.mp3) | John Mayer | 3:51 |
| [Winter Tires](web/songs/drake.mp3) | Drake | 3:06 |
| [The Ferryman's Receipt](web/songs/dylan.mp3) | Bob Dylan | 3:56 |
| [Paper Weather](web/songs/wilco.mp3) | Wilco | 3:05 |
| [Sunday Shoes on Monday](web/songs/stevie.mp3) | Stevie Wonder | 3:03 |
| [Keys to the Valet](web/songs/toliver.mp3) | Don Toliver | 3:15 |
| [Postman's Holiday](web/songs/beatles.mp3) | The Beatles | 2:36 |
| [Polite](web/songs/polite.mp3) | Kendrick Lamar | 3:59 |
| [Velvet Traffic](web/songs/prince.mp3) | Prince | 2:23 |
| [Quiet Alarm](web/songs/radiohead.mp3) | Radiohead | 3:01 |
| [Two Cups Out](web/songs/crows.mp3) | Counting Crows | 3:25 |
| [Soft Launch](web/songs/clairo.mp3) | Clairo | 3:10 |
| [Three Dots](web/songs/bieber.mp3) | Justin Bieber | 3:19 |
| [Postcard from the Moon Hotel](web/songs/bowie.mp3) | David Bowie | 4:16 |
| [Separate Cars](web/songs/fleetwood.mp3) | Fleetwood Mac | 3:06 |
| [Lightning Asked Me In](web/songs/hendrix.mp3) | Jimi Hendrix | 3:26 |
| [Map of the Lake Road](web/songs/joni.mp3) | Joni Mitchell | 3:52 |
| [Good Shoes for Church](web/songs/kanye.mp3) | Kanye West | 3:06 |
| [Laundry on a Sunday](web/songs/mac.mp3) | Mac Miller | 3:01 |
| [Leave the Porch Light](web/songs/marley.mp3) | Bob Marley | 3:55 |
| [Somebody Call My Mother](web/songs/marvin.mp3) | Marvin Gaye | 3:32 |
| [Blue Hour, Fourth Floor](web/songs/miles.mp3) | Miles Davis | 2:40 |
| [My Father's Good Wrench](web/songs/neil.mp3) | Neil Young | 3:58 |
| [Picture Day](web/songs/nirvana.mp3) | Nirvana | 3:02 |
| [Save Me the Window Seat](web/songs/otis.mp3) | Otis Redding | 3:36 |
| [Last Bus to Saskatoon](web/songs/simon.mp3) | Simon & Garfunkel | 3:18 |
| [Your Cat Still Likes Me](web/songs/sugarray.mp3) | Sugar Ray | 3:03 |
| [Hold the Elevator](web/songs/timberlake.mp3) | Justin Timberlake | 2:57 |
| [Ferris Wheel, 4 A.M.](web/songs/travis.mp3) | Travis Scott | 3:34 |
<!-- /songs -->

Nobody sings yet. An instrument plays the singer's part.

## How a song gets made

1. Write the score in `studio/songs`. This is a whole verse:

   ```python
   s.sec("Verse 1", "D | F#m7 | Gmaj7 | Em7 A7sus4", 2, drums=D1, bass=BV,
         lead=("ld", TUNE), words="There's a light on in your kitchen ...")
   ```

2. `song.py` opens it in GarageBand, sets the faders, colours the tracks and saves the project.
3. `real.py` plays each part on recorded instruments and mixes them. The backing dips under the tune, and the bass dips under the kick.
4. `tinny.py` compares the mix with eight released recordings and says if it is tinny or muffled.

## Make one yourself

You need a Mac with GarageBand and its sound library, `ffmpeg` and `uv`. Let your terminal control the Mac in System Settings, under Accessibility.

```sh
cd studio
python3 song.py --check mayer      # reads the score, no GarageBand
./batch.sh mayer                   # builds and mixes it
python3 ../tools/publish.py        # puts it on the site
```

## Licence

The code is [MIT](LICENSE). The songs are not: see [NOTICE](NOTICE). The artists named had nothing to do with this and don't endorse it.
