> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Live 2D tutorial: Eyes, Mouth, Nose XYZ! (Inkugaki VT)
https://www.youtube.com/watch?v=wzFSJNIBf60 | 973 s | 1080p, 30 fps | Cubism Editor 4.2 screen recording with an auto-captioned voice

A LESSON on one bald chibi head: how eyes, nose and mouth ride on the head for Angle X, Y, Z. No hair, no hair physics, no tail, no body, no costume.
The last 16 s (957-972) show the finished head live, talking: the only real acting in the clip.

## How it was watched
- Longer than 15 min, so: all chapters and nearly all captions read, whole clip looked at as frames about every 0.6-1.4 s, then key parts at 4-30 frames per second.
- About 2,000 tiles looked at (about 1,900 different frames, estimate). An earlier pass with wrong time labels was thrown away and is not counted.
- Times on the saved sheets are the real frame times (+-0.03 s).
- Eyes and face edges in the editor: measured by colour on full-size frames. Nose, mouth, chin, ears, brows and all mouth sizes: read by eye from enlargements, +-0.01 FW.
- FW = face width above the ears, measured again at each zoom. Only the model area was looked at closely; parameter panels were glanced at.
- In the editor part sliders are dragged by hand, so speeds there mean nothing. Only 957-972 s gives timing.

## Chapters
0:00 eye deformer + hierarchy | 2:15 X eyes | 2:56 temporary deform tool | 4:12 Y eyes | 5:48 nose | 8:57 mouth | 9:45 Z | 10:30 XY corners | 13:00 mirroring linked keys | 15:57 live head

## 1. Pose table (the main find) - sheet 628-776s_POSES_enlarged
Travel from neutral, in FW, + = right / down.

| part | X 30 | Y down | Y up |
|---|---|---|---|
| crown | +0.13 | +0.07 | -0.03 |
| face outline centre | +0.12 | - | - |
| chin tip | +0.23 | +0.06 | -0.07 |
| eye pair | +0.26 | +0.12 | -0.09 |
| brows | not measured | +0.13 | -0.10 |
| mouth | +0.29 | +0.09 | -0.13 |
| nose | +0.30 | +0.12 | -0.13 |
| ears | far ear hidden | -0.01 | +0.01 |

- ORDER OF DEPTH in X: outline 0.12 < chin 0.23 < eyes 0.26 < mouth 0.29 < nose 0.30. The parts are NOT moved as one sheet.
- Measured against the turned face's own centre: eyes +0.14, mouth +0.17, nose +0.19.
- Ears barely move, slightly AGAINST the face, in Y. That gives the ball feeling cheaply.
- Brow and eye move together in Y (within 0.01).

### Eyes in X (651.97 s against 650.6 s)
| | neutral | near eye | far eye |
|---|---|---|---|
| eye width | 0.26 FW | 103 % | 75 % |
| iris width | 0.13 FW | 103 % | 73 % |
| iris height | 0.11 FW | same | 106 % |
| iris travel | - | 0.29 FW | 0.23 FW |

- Iris gap shrinks to 87 %. The far iris becomes a clear upright oval; its height is kept.
- The far lash tip just touches or crosses the face line. The far outline has a small dent at eye level, then bulges at the cheek.
- Near ear shows a little more (about 0.12 instead of 0.10 FW), far ear is gone.
- Left side is a mirror: same numbers within 2 %.

### Eyes in Y (309-337 s)
- First the whole eye group is slid down, then the "perspective" tool pulls the corners (296-305 s). Author: a simple touch, but it gives depth.
- Down: chin moves half as far as the eyes, so the lower face gets shorter and the forehead bigger. Up: jaw goes flat and round, forehead shrinks.
- Iris height when up: about 66-72 px against 64 (+3 to +12 %; tracker noise is similar, so weak evidence).

### Corners (650-790, 955 s)
- The automatic corner button did not give the wanted face at 662-681 s; the author builds one side by hand (time lapse 745-759 s), then mirrors.
- Finished corner X+Y-: far eye width 72 %, far iris 71 %. X+Y+: far eye 74 %, far iris 73 %. So the corner keeps the X squash and adds the Y shift; nothing is squashed twice.
- During the time lapse the author CLOSES the eyes (751.8, 752.5 s) and OPENS the mouth (757.8 s) in the corner pose to test them there.
- Mirroring must be done on the exact key, for all parts together; the wrong menu entry swaps the parameters (891-896 s).

### Tilt Z (599-631 s)
- Before parenting, the head turns and the face stays put (601.5-603.8 s): a good picture of the fault.
- After: 10 deg each way. Pivot is below the face: eye centre swings 0.05-0.06 FW sideways, crown much further.

## 2. Nose (376-537 s) - 438-460s_nose_mesh_enlarged, 432-453s_nose_lean
- TWO pieces with their own deformers: a soft pale light (egg shape, about 2.5 times as long and 4 times as wide as the line) above a tiny dark line.
- X: the line leans about 25-30 deg (top end pushed to the side the face looks to). The light is SHEARED the other way and squeezed, so the two together make a small bent shape that reads as volume.
- X: the light is also "lowered a little" in opacity (caption 450 s).
- Y down: line shrinks (less visible), light longer and stronger. Y up: line stays, light almost gone (653.97 s: only the dot is visible).
- Author sets the nose first because it marks the middle line; the mouth is then placed from it.

## 3. Mouth
### Shapes (957-970 s, enlarged) - 958-970s_mouth_teeth_tongue_enlarged. Face width about 556 px
| shape | width | height | share of FW (w x h) |
|---|---|---|---|
| closed line | 63 px | 2-3 px | 0.11 x 0.005 |
| wide open "a" | 66 px | 43 px | 0.12 x 0.08 |
| round "o" | 45 px | 43 px | 0.08 x 0.08 |
| half open | 58 px | 30 px | 0.10 x 0.055 |
| "e", lips nearly shut | 63 px | 15 px | 0.11 x 0.03 |
| "i" with both teeth rows (970.53 s) | 65 px | 23 px | 0.12 x 0.04 |

- Corners: they move IN by about 30 % for "o" and out for "a/e/i". The upper lip lifts in the middle (a hill) while corners stay lower: a trapezoid with round bottom, never an ellipse.
- Closed line is not straight: ends curl up a little.
- Tongue: one bright pink mound, always at the bottom, 40-50 % of the mouth height, soft round top. Changes size with opening; it never leaves the mouth, no separate tongue acting seen.
- Upper teeth: one white strip without gaps, 6-8 px (15-20 % of height), only on wide shapes; gone on "o". Lower teeth only in "i".
- Colours by eye: line very dark wine, inside deep wine, tongue pink-red. Line about 2-3 px = 0.005 FW all round.

### On the turned head (558-570 s) - 560-579s_mouth_mesh_enlarged
- The mouth gets its own grid. In X its top middle is pushed to the far side, so the peak of the lip is off-centre and the far half is shorter.
- The author plays the open shapes WHILE at the side angle, because a mouth that looks right shut can break when talking.
- Y up: the grid is narrowed at the bottom / widened at the top corners (579 s).

### Talking rhythm (957-970 s, 0.1 s steps)
- Shape changes nearly every 0.1-0.2 s, with full closes (line) at 957.2-957.7, 959.7, 960.7, 962.0, 964.9, 965.8, 966.9 s: a rest about every 1-3 s, 0.1-0.5 s long.
- Open and round shapes alternate; the mouth almost never repeats the same opening twice in a row.

## 4. Live head: blink and movement (957-972 s, webcam tracking)
### Three full blinks and one half-lid (957.1, 961.1, 965.1, 969.5 s; 4.0-4.4 s apart). EVERY one sits on a head dip or turn
| blink | closing | shut | opening | head |
|---|---|---|---|---|
| 957.1 | 1 frame | 957.10-957.20 (0.13 s) | 1 frame | dips 0.26 FW in 0.5 s |
| 961.1 | 1 frame | 961.07-961.27 (0.23 s) | 961.30 half, 961.33 most, 961.40 full | dips, then swings right 0.30 FW in 0.5 s |
| 965.1 (HALF only) | lids sink from 965.07 | never shut; lowest, about half, 965.17-965.23 | open again about 965.40 | swings 0.29 FW right in 0.2 s |
| 969.5 | 2 frames | 969.53-969.60 (0.10 s) | half 969.63, open 969.70 | dips 0.13 FW in 0.2 s |

- Shut eye = one thick wine curve, deepest in the middle, outer lash flicks up; a thin pink rim is left under it. The lid crease line stays and tilts.
- The new direction starts UNDER the shut lids; eyes open already facing it. This is the strongest acting idea here.
- 965.1-965.3 s: lids stay half down through the whole swing, brows calm: reads as haughty. Best single cue for a villainess (965.1s_half-lid_swing_30fps).

### Head is never still
- 957.0-958.4: down 143 px (0.26 FW) in 0.5 s, holds 0.2 s, back up in 0.7 s and ends lower than it began.
- Small drift of 5-40 px continues in the "quiet" parts (958.2-958.8, 968.1-968.6).
- Sideways turn and tilt come together: -5 deg at the left end, +3 deg in the other glance.
- Overshoot: none clear. Tracking input, no springs visible.

## 5. Skin, shade, cheeks (editor, 650.6 s, RGB sampled)
- crown 249,176,161 | forehead 250,198,174 | between eyes 248,210,178 | cheeks 251,199,174 | chin 251,210,182.
- So: a big soft PINK GRADIENT from the crown down to mid forehead (hair shade), warm peach face, blush only about 11 steps down in green. Quiet, not a sticker.
- Blush = wide soft cloud under each eye, about one eye wide, partly under the lower lid. It moves with the head in X and Y.
- Outline red, about 0.01 FW, instead of black: keeps the skin warm. In the live scene the skin is lighter and the line orange-red.
- No texture, no hard face shadow, no ear shading.

## 6. Eyes as drawn
- Lash: thick wine band with a red patch in the middle of the upper edge, 2-3 outer spikes and inner spikes; separate thin brown crease above; thin lower line on the outer half only.
- Iris: dark upper half, violet lower, 4-5 pink bars at the bottom, big white light upper left plus a small white dot in the middle. Pale grey shadow on the white under the lid.
- Highlights keep their place in the eye when the head turns (no separate slide seen).

## 7. Decorations and effects
Only the stream background (night fence) and a small walking pixel mascot in the corner. Nothing to copy.

## Rules to take for MiraZ
1. Use the depth order of table 1, with nose / mouth / eyes / chin / outline each on its own number.
2. Far eye: 75 % wide, iris 73 % wide, height kept; near eye 103 %.
3. Ears nearly fixed in Y, slightly opposite.
4. Nose in two parts that shear against each other; swap light and line for up / down.
5. Test every corner with eyes shut AND every mouth shape.
6. Tie blinks to head turns; 1-2 frames to shut, 0.10-0.23 s shut, 1-4 frames to open.
7. Corners as real keys; do not add X and Y blindly.

## Could not judge
- Hair, cat ears, tail, hair physics, body bounce, arms, legs, poses, clothes: not in this clip.
- Sound was not heard (muted); captions are automatic and have mistakes.
- Exact slider values are not read frame by frame; "X 30 / Y 30" follows the captions and the end stops.
- Small far-side details behind the lash.
