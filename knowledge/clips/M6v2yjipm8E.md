> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# M6v2yjipm8E: 【2】Head tilt(angle Z) rigging + Live2D basics

- Length 417.8 s, 30 fps, watched at 1080p. Live2D editor lesson on a full-body male anime character with mouse ears.
- Chapters: 0:00 preparation and clipping, 1:41 head Z, 2:54 neck Z, 3:55 blend modes, 4:20 basics recap.
- Frames looked at: about 810 (385 in the whole-clip pass, 407 in close step sheets, about 20 large stills), many near-duplicates because the screen often stands still. Most were contact-sheet size; only the "large" and "zoom" files were studied enlarged. Auto captions were read for the whole clip.
- Largest gaps between looked-at frames: about 2.5 s (152.3 to 154.9 s, slider close-up) and about 2 s (104.7 to 106.9 s, mesh dialog).
- FW = face width at cheek height. Numbers were read by eye from screenshots, so expect about +/-0.03 FW and +/-2 degrees.
- All motion is the author dragging a slider. There is NO physics and no acted timing in this clip. Do not copy seconds, delay or overshoot from it.

## Neck and head tilt (the useful part)

| What | Neutral (156.4 s) | Head tilted, neck untouched (157.7 / 158.0 s) | Head tilted, neck fitted (223.5 s) |
|---|---|---|---|
| Head angle | 0 | 22.9 degrees (shown by the editor) | about the same |
| Chin tip | on the pivot | does not move (pivot is ON the chin tip) | not measured |
| Visible neck edge, open side (jaw to collar) | 0.21 FW | 0.35 to 0.39 FW | about 0.30 FW |
| Neck lean | 0 | 0 | about 14 degrees, so about 0.6 of the head |
| Neck root in the collar | fixed | fixed | fixed |
| Neck width | 0.44 FW | same | not measured, no visible pinch |

- With the head tilted and the neck left straight, the neck edge on the open side shows 1.7 to 1.9 times its neutral length. It reads as a long neck, although the neck picture has not changed. Fitting the neck brings that down only partly.
- Method: rotation deformer "head Z", centre dragged to the chin tip (133 to 141 s). Three keys: left, 0, right. Pose one side, then Reflect Motion (162 to 167 s).
- Neck: own warp deformer with neck and neck tattoo together, bezier 5 x 10 divisions (more rows along the height) (180 to 212 s). Select only the UPPER HALF of the grid and tilt it to fit the head; the bottom rows stay in the collar (220 to 223 s). Reflect again.
- Eyes at 22.9 degrees: low-side eye moves about 0.25 FW sideways and 0.15 FW down; high-side eye about 0.27 FW sideways and 0.09 FW up. Pure rotation, no squash.
- Shoulders, collar, tie and chains stay completely still. Nothing here shows a body answer to the tilt.

### Faults shown on purpose
- 391.4 to 393.6 s: head Z put inside neck Z. The head is carried away and the bare neck column with its cut top edge shows beside or under the head. 391.9 and 392.4 s look like a giraffe neck; at 393.2 s the head drops onto the shoulder. Captions: a rotation deformer inside a warp is only moved and rotated by the parent, not bent.
- 354 to 360 s: on-screen text says warp deformers do not handle rotation well.
- 399 to 407 s: only the neck warp drives the head and does not cover all of it. The face becomes a sheared diamond (401.5 s). Parent warp must be bigger than everything in it.

## Hair
- The long back hair is rigidly fixed to the head, so at full tilt it swings out sideways to shoulder height like a wing (157.7, 231.1 s). Author says others move hair with the tilt but he leaves that for physics later. The rigid state is a step in the lesson, not the end result.
- Front lock drawn as its own long pointed mesh (315 to 319 s) with extra points around the outline (310.5 s). Auto mesh cut parts of the lock; it was repaired with the manual mesh and full cover (304 to 319 s).
- Look (247, 304 s): highlight is a broken row of about 6 to 8 patches across the crown, mint edge with peach centre, not one white band. Base tan runs to darker brown at the tips. Some locks are white. Fine brown strand lines inside each lock; line colour is brown, not black.

## Ears
- Mouse ears, pink inside, white tufts at the base, small dark studs and hooks on the edge (233.7 s). They move only with the head; no ear motion in this clip.

## Skin, shade, texture
- Warm cream face, diffuse peach cheeks, three thin white strokes on the cheek (156.4, 61.1 s).
- Fringe casts a soft mauve-peach shadow with a blurred edge, close to the lock and offset down to the right (156.4, 247.4 s).
- Under the chin the neck turns mauve and fades to skin colour lower down. In the head-only step the shade stays with the neck.
- Face outline is red-brown, darker at the chin. Nose is one white round light plus a thin red-brown line that fades.
- Clipping: face shadow into face base, iris and highlights into eye white, nose line into nose mask, mouth parts into inner mouth, tattoo into neck (28 to 90 s). 61.1 s shows the iris spilling over the lid when it is not clipped.

## Eyes
- Iris: dark wine-red top, teal lower half, small dark marks in the red. 247.4 s has both states in one frame: left eye with the lower light set to additive is pale glowing mint, right eye in normal mode is flat teal.
- Captions: blend modes can fall back to normal on import; check them. The clip says only additive and multiply exist in the version used; not checked against current documentation.

## Mouth, tongue, teeth, cheeks
- Mouth stays a closed small downturned line. Corners taper to points. No opening, tongue, teeth or corner motion shown. Cheeks do not move.

## Decorations
- Two dark hair clips, white rose brooch, mouse-face collar pin with two thin gold chains, diamond tie pin, broken gold flecks along red lapels, tattoos on neck and arms (156.4, 231.1 s). All static.

## Not in the clip or not judged
- Tail, body bounce, arm and leg motion, expressions, blinks, effects, physics: not shown.
- Real speed, delay, overshoot of a tilt: cannot be judged from slider drags.
- Neck width after fitting and exact final key angle: grid lines and changed zoom cover them.

## Use for our model
1. Tilt around the chin tip or just under it, neck root fixed, neck top follows. Start at about 0.6 of the head angle, then judge by eye.
2. Test number: open-side jaw-to-collar length. Neutral here 0.21 FW; fitted 0.30 FW at 23 degrees. Above about 0.35 FW it starts to read as a long neck. This limit is my judgement from one model, not a rule from the lesson.
3. If the neck looks long at one angle, compare head pivot position with neck top position at that angle first. 391 to 393 s shows what a mismatch looks like. This is a lead, not a proven cause in our rig.

## Files
- sheet_*.jpg: whole clip, about 1 frame per second. *_overview.jpg: from an earlier interrupted run.
- 156s_neck_before_after_large, 158s_223s_neck_zoom, 221s_neck_grid_large: neck.
- 156s, 167s, 226s, 276s *_steps: tilt steps. 353s, 385s, 399s *_steps: faults.
- 304s_393s_hair_neckbreak_eye, 247s_eye_additive_and_front, 231s_tilt_extremes_large: details. In the 247s file the lower cells are empty (seek failed); those hair frames are in the 304s file.
