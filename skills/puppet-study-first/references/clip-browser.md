# Studying a clip in the browser

Tested in the last round: on a local film with a known movement (72 frames, largest tracking error 0.7 px at 960 px width, repeated pictures all found) and on K4x8-4TtywE on YouTube (sheet and frame memory; tracking not repeated there).

## 1. Open

1. Open the clip in an own new tab. Do not touch the user's tabs. Do not sign in, like, comment or accept anything.
2. Paste `scripts/clip-sheet.js` whole into the javascript tool of that tab. It puts its functions on `window`, because plain variables were lost between two calls.
3. `await clipReady()` and read the answer:
   - `advert: true` -> let it finish, call again. A sheet of the advert was once taken for the clip.
   - `length` must be the length of the clip. `size` 0,0 -> not loaded yet, call again. On the test the first call came back empty and the second was fine.
   - `size` smaller than 1920x1080 -> wait some seconds, call again. If it stays small write the real size into the note.
   - `tabHidden: true` -> bring the tab to the front; the browser may stop decoding in the background.

## 2. Look

```js
await sheet(span(0, 24, 1), 5)                       // overview, 1 per second, 5 columns -> screenshot
await sheet(span(27.2, 28.5, .1), 5)                 // the move
await sheet(span(27.6, 28.0, 1/30), 4, [.3,.1,.4,.5]) // turning point, enlarged: left, top, width, height as shares of the picture
sheetOff()
```

- The answer names `failedSeeks`, `sameAsBefore` (picture equal to the one before it) and `fitsWindow`. A cell that is both failed and same is an old picture, not a hold: take it again. This happened at 59.10 s in the test, while the clip was still loading.
- A `?` behind the time means the browser did not tell the time of the picture. The first pass over an unloaded span had many; the second pass over the same span had none. Go over a span twice before measuring.
- About 25 cells per call. The first pass took about 1.2 s per cell in the test, the loaded span 0.08 s per picture.
- Cells should be at least 200 px, face crops 300 px or more. Wider sheet than the window = the screenshot cuts it.
- After roughly 20 clips in one tab YouTube seeks took about 2 s each (Study/notes/youtube.md). Open a fresh tab.

## 3. Measure

```js
await cap(27.2, 28.6, 30)      // keep grey frames, 960 px wide; answers clipFps, repeated, failedSeeks
trk(412, 236, 40, 40)          // rows: time, dx, dy, score
```

- `clipFps` below the fps you asked for -> call `cap` again with the real one, else repeats look like holds.
- Patch corner in pixels of the 960 px picture. Take a corner, a brooch, a pupil light, a hair clip. A plain patch is refused.
- Score under .6: throw the row away. Draw the track back on 5 frames and look at it before you trust it.
- Fails on: hair texture that repeats, ears and tails that change shape, hands that turn, frames with motion blur. Read those by hand from enlarged cells with a grid.
- Take at least: nose, a fixed point on the chest (collar, brooch), one near ear, one far ear, one hair tip, one shoe. Then subtract the collar for the head move and the shoe for the camera.
- Slope check: a 1.0 gain between two parts at zero lag means they are one plate. Lag = the shift in time that makes the two curves fit best, not the difference of two single frames.

A clip that lies on the disk (the user sent it): `ffprobe` for frame rate and length, then
`ffmpeg -ss 8 -t 2 -i clip.mp4 -vf "fps=6,scale=640:-1,tile=3x4" -frames:v 1 out.jpg`. For dense steps write single frames and use `puppet-frame-compare/scripts/sheet.py`.

MediaPipe face and body finders do not read drawn MiraZ pictures (tried). For real people they are fine.

## 4. Note template

```
# <id> - <title>, <channel>
Length, size, real fps. Watched muted on <date>. Seconds looked at closely: ... Not looked at: ...
fw = ... px at eye level (+-5 %)
## Clip map            second | what
## <Part>
- MEASURED 27.20-27.93: nose 58 px = .23 fw to our left, collar .50 of it, 0.10 s later, overshoot 8 %. Still: <file>
- SEEN / GUESS ...
## Do not copy
## Taken for MiraZ     what | from -> to | file and value | level (quiet, normal, strong, gag)
```

Stills: save the screenshot into the folder of the clip as `<second>s_<what>_<step>.jpg`. Put `WRONG` into the name of a bad one or delete it.

## 5. Second reader

On three or more clips let a second worker re-measure the three most useful numbers of each note without seeing how they were found. The second reading of the last round corrected among others: "shoes never move" (they do), "ears are rigid" (a physics value for them stands in the panel), "9 % squash, still after 0.2 s" (it is two dips, 10 % then 4 %, 0.55 s apart), "one hand change within 0.35 s" (0.3 s with a readable path).

## 6. Known traps in the library

| Clip | Trap |
|---|---|
| -IfyuiH_hFc | 27.97-28.40 frozen picture |
| -Pd2NhcEj4w | 43.80-43.97 frozen. Use it only for ears, tail, props, hands, timing |
| IRdxuYavps8 | 310.97-312.03 frozen: shape only, no timing |
| F1Jf_8cRzak | the saved sheet of 36 s had cells from another time |
| OhooAvJbQbQ | first ten labels of `000s_sheet_000-058...` are wrong |
| yzx_qLJgPzE | first row of `sheet_008-029s...` has wrong times |
| w7gDio_k5UM | overview labels 2-4 s late |
| ksL3x2CPTXo | cut inside 731-733 s |
| K4x8-4TtywE | 25 fps; edited camera zooms; loose shirt, says nothing about the chest |
| Zd4C037h_Yo | 356.93-357.57: the fall of the arms in one frame is a slider jump |
| b8RwK6txuKY | hair of the host follows without lag: looks glued on |
| wzFSJNIBf60, jcTyfyu9qi8 and other lessons | sliders are dragged by hand: shapes are good, timing is not acting |
| 01.md, small figure at 60 s | head stays, body shrinks to .62: a chibi switch, no body proportion for an adult |
