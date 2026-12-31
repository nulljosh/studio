# Matinee

Short films they never made. Each one is an original story in the style of one director, and every frame is drawn in code. No cameras, no video files, no image generators.

![The Office of Lost Umbrellas](docs/demo.gif)

The page plays the film and shows how it works as it runs: the shot, the script, the colours on screen, how closely the left half of the frame matches the right, and every instrument in the score.

| Film | In the style of | Length |
|---|---|---|
| The Office of Lost Umbrellas | Wes Anderson | 1:36 |
| With the Lid | Quentin Tarantino | 1:57 |
| Four Minutes Fast | David Fincher | 1:36 |
| Soft Boiled | Christopher Nolan | 1:42 |
| The Deep End | James Cameron | 1:48 |

## How a film is made

1. `web/films/<name>.js` draws it. A frame depends only on the time, so a film can be played, scrubbed or filmed one frame at a time.
2. `score/<name>.py` is the music, played by recorded instruments. Every cut lands on a bar line.
3. `score/<name>-foley.py` makes the sound effects from noise and sine waves.
4. `score/mix.sh` puts the two together.

`python3 tools/sheet.py umbrellas out.jpg` draws one frame of each shot. `python3 tools/film.py umbrellas out.mp4` makes a movie file.

Code is MIT. The films, characters, words and music are not: see [LICENSE](LICENSE). Directors are named only to say what style a film is in.
