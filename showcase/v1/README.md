# BURDEN: trailer (v1)

A 72.6 second trailer, English on screen, music only. 1920x1080, 30 fps. Every picture is recorded live from the game, frame by frame, and the music is written for this video.

**No spoilers.** Nothing from crossing 9 or the endings is shown, and no caption says who the walker or the other light is. Keep it that way when changing a line (see `story-v2.md`).

| File | What it is |
|---|---|
| `burden-trailer.mp4` | the finished video (not in git, make it with the steps below) |
| `thumbnail.jpg` / `thumbnail.png` | the thumbnail (1280x720 / 1920x1080), also the first scene |
| `shots.mjs` | the timeline: order, length in bars, words |
| `acts.mjs` | what happens in each shot (camera, walker, cues) |
| `stage.mjs` | the film set inside the game: own clock, own dice, helpers |
| `shoot.mjs`, `sheet.py` | records the shots, or makes one contact sheet of all of them |
| `captions.mjs` | the animated words |
| `score.py` | the music, computed from nothing: no samples |
| `edit.py` | ice transitions, words and music joined into the video |
| `thumb.mjs`, `stills/` | the thumbnail and the live frame in it |
| `fonts/` | Cormorant Garamond and Anton (both SIL Open Font License) |

## Make it again

Needs Node with Playwright and Chromium, Python with NumPy and Pillow, and ffmpeg. No server: the game is opened from `index.html`. In this folder:

```bash
node shoot.mjs --sheet     # four frames per shot in preview/sheet.jpg, to check the framing
node shoot.mjs             # records everything into clips/ (about 45 minutes on 4 cores without a graphics card)
node thumb.mjs
node captions.mjs
python3 -I score.py music_raw.wav
ffmpeg -y -i music_raw.wav -af "volume=2.6dB,alimiter=limit=0.86:attack=4:release=80:level=false" music.wav
python3 edit.py --out burden-trailer.mp4
```

Record single shots again with `--only S05,S11`. A look at one part of the edit: `python3 edit.py --from 450 --to 520 --out part.mp4`. After changing when or where a line appears, run `captions.mjs` without `--only`.

## How it keeps time

One bar is 2.2 s = 66 frames, and every cut lands on a downbeat. Cues in `acts.mjs` are placed so that the break, the splashes and the spark land on a beat too. Each of the four things is one layer of the music, and that layer leaves in the shot where the thing is let go: song = music box, colours = thirds in the strings, lantern = bass and cello, letter = piano. They all come back together at `S11`.

A fresh browser profile is used, so your own save is never touched.
