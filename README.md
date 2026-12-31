<img src="docs/demo.gif" alt="A song playing: each instrument's notes scroll past in its own colour while the words light up">

Original songs, each in the style of a different artist. Every song is one short Python file of chords, tune, drums and words. GarageBand and Apple's recorded instruments play it.

## The songs

They are in [`web/songs`](web/songs): an MP3 and a MIDI file each. Open the MIDI in GarageBand to see every part on its own track.

<!-- songs -->
| Song | In the style of | Length |
|---|---|---|
| [Half a Mile of Headlights](web/songs/mayer.mp3) | John Mayer | 3:52 |
| [Winter Tires](web/songs/drake.mp3) | Drake | 3:07 |
| [The Ferryman's Receipt](web/songs/dylan.mp3) | Bob Dylan | 3:57 |
| [Paper Weather](web/songs/wilco.mp3) | Wilco | 3:06 |
| [Sunday Shoes on Monday](web/songs/stevie.mp3) | Stevie Wonder | 3:04 |
| [Keys to the Valet](web/songs/toliver.mp3) | Don Toliver | 3:16 |
| [Postman's Holiday](web/songs/beatles.mp3) | The Beatles | 2:37 |
| [Polite](web/songs/polite.mp3) | Kendrick Lamar | 3:59 |
| [Velvet Traffic](web/songs/prince.mp3) | Prince | 2:24 |
| [Quiet Alarm](web/songs/radiohead.mp3) | Radiohead | 3:02 |
| [Two Cups Out](web/songs/crows.mp3) | Counting Crows | 3:25 |
| [Soft Launch](web/songs/clairo.mp3) | Clairo | 3:11 |
| [Green Toothbrush](web/songs/amy.mp3) | Amy Winehouse | 2:59 |
| [Tuxedo Due on Monday](web/songs/andre.mp3) | André 3000 | 2:53 |
| [Save Me the Corner Piece](web/songs/armstrong.mp3) | Louis Armstrong | 2:39 |
| [Ninety Miles from the Beach](web/songs/beachboys.mp3) | the Beach Boys | 2:24 |
| [I Cut My Own Grass](web/songs/beyonce.mp3) | Beyoncé | 3:19 |
| [Three Dots](web/songs/bieber.mp3) | Justin Bieber | 3:20 |
| [Postcard from the Moon Hotel](web/songs/bowie.mp3) | David Bowie | 4:16 |
| [Still Blinking Twelve](web/songs/daftpunk.mp3) | Daft Punk | 3:12 |
| [Who's Going to Do My Zipper](web/songs/etta.mp3) | Etta James | 3:35 |
| [Separate Cars](web/songs/fleetwood.mp3) | Fleetwood Mac | 3:06 |
| [Keeper of the Light](web/songs/floyd.mp3) | Pink Floyd | 4:27 |
| [Sand in the Tent](web/songs/frankocean.mp3) | Frank Ocean | 3:56 |
| [Bathtub in the Canal](web/songs/gorillaz.mp3) | Gorillaz | 3:39 |
| [Lightning Asked Me In](web/songs/hendrix.mp3) | Jimi Hendrix | 3:26 |
| [Who's Got the Broom](web/songs/jamesbrown.mp3) | James Brown | 2:59 |
| [Map of the Lake Road](web/songs/joni.mp3) | Joni Mitchell | 3:52 |
| [Good Shoes for Church](web/songs/kanye.mp3) | Kanye West | 3:06 |
| [Overdue Since April](web/songs/lauryn.mp3) | Lauryn Hill | 3:38 |
| [Everybody Carried That Fridge](web/songs/lcd.mp3) | LCD Soundsystem | 3:11 |
| [Laundry on a Sunday](web/songs/mac.mp3) | Mac Miller | 3:02 |
| [Leave the Porch Light](web/songs/marley.mp3) | Bob Marley | 3:55 |
| [Somebody Call My Mother](web/songs/marvin.mp3) | Marvin Gaye | 3:33 |
| [Payphone at Two](web/songs/michael.mp3) | Michael Jackson | 2:45 |
| [Blue Hour, Fourth Floor](web/songs/miles.mp3) | Miles Davis | 2:40 |
| [My Father's Good Wrench](web/songs/neil.mp3) | Neil Young | 3:58 |
| [Picture Day](web/songs/nirvana.mp3) | Nirvana | 3:02 |
| [Save Me the Window Seat](web/songs/otis.mp3) | Otis Redding | 3:36 |
| [Last Bus to Saskatoon](web/songs/simon.mp3) | Simon & Garfunkel | 3:18 |
| [Leave the Bottle, Close the Blinds](web/songs/sinatra.mp3) | Frank Sinatra | 2:17 |
| [Good for It](web/songs/stones.mp3) | the Rolling Stones | 2:37 |
| [Your Cat Still Likes Me](web/songs/sugarray.mp3) | Sugar Ray | 3:04 |
| [Hold the Elevator](web/songs/timberlake.mp3) | Justin Timberlake | 2:57 |
| [Ferris Wheel, 4 A.M.](web/songs/travis.mp3) | Travis Scott | 3:34 |
| [Kevin's Birthday Cake](web/songs/tyler.mp3) | Tyler, The Creator | 3:29 |
| [The Wrong Coat](web/songs/velvet.mp3) | the Velvet Underground | 2:51 |
| [Weathervane](web/songs/zeppelin.mp3) | Led Zeppelin | 3:22 |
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
