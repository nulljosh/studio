<img src="docs/demo.gif" alt="A song playing: each instrument's notes scroll past in its own colour while the words light up">

Original songs, each in the style of a different artist. Every song is one short Python file of chords, tune, drums and words. GarageBand and Apple's recorded instruments play it.

## The songs

They are in [`web/songs`](web/songs): an MP3 and a MIDI file each. Open the MIDI in GarageBand to see every part on its own track.

<!-- songs -->
| Song | In the style of | Length |
|---|---|---|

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
