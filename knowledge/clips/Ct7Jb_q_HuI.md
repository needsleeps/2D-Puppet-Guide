> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 【4】Eye Rig part 2 Physics + Eyebrow + copy-pasting

https://www.youtube.com/watch?v=Ct7Jb_q_HuI , 875.2 s (14:35), 1920x1080. Watched 2026-12-29.
Chapters: 0:00 eye physics, 8:20 eyebrow + glue, 10:51 copy to the other eye.

## How it was watched
- Whole clip: 438 frames, one every 2 s (`*_overview.jpg`). Whole English auto-caption transcript read. No sound.
- Enlarged: 298 more tiles (some times repeat). The blinks are at 1/30 s.
- Total 736 tiles viewed. A further 165 frames (281.7-283.2 s and 480-484 s, step 1/30) were not viewed one by one: a script read the slider dots in them. The last 20 of those rows were cut from the output and not read.
- 8 seeks timed out in the sheets 036-106 and 108-178, 1 in 828-874, 1 each in the brow, 480-482 and 852-875 sheets. Such a tile may show a neighbouring frame.
- The screen recording repeats frames, so times are good to about +-1/30 s, and a peak between two frames can be missed.
- Lesson subject: only eye, lashes, brow. The model is a young man with red eyes, brown hair, no fringe.

## Numbers read from the screen
Physics inputs (207 s): EyeR Open 50, Eyeball X 10, Eyeball Y 20, EyeL Open 0, all "Position X". Physics runs from eye opening and gaze.

Three pendulums in a chain, one output parameter each (all -30..0..+30, blend shape):

| | duration | shaking influence | reaction | acceleration | scale |
|---|---|---|---|---|---|
| start (228 s) | 10 / 8.5 / 10 (being edited) | 0.95 | 1.0 | 1.0 | 50 (said) |
| 266 s | 9.8 / 6.1 / 4.1 | 0.8 | 1.0 | 1.0 | 40 |
| 314 s | 9.8 / 6.1 / 4.1 | 0.8 | 1.0 | 0.6 | 40 |
| final (498, 850 s) | 9.8 / 6.1 / 3.7 | 0.8 / 0.8 / 0.97 | 1.0 | 0.6 | 50 / 50 / 60 |

Calculate FPS 30. The other eye gets its own copy with the same values and its own eye-open input.

## What each parameter moves
- P1 (first pendulum): iris holder deformer narrower / wider; highlight small / big; big lower light pale / bright (by opacity, on-screen note at 164 s); pupil tall slit / round; upper lash squashed / raised; lower lash the OPPOSITE way; single lash hair flat / upright; outer eye corner follows so it does not come loose.
- P2 (second): same holder from the side borders; highlight tilts left / right; upper lash TIP down / up.
- P3 (third): only the small scattered lights slide sideways, with more jiggle on the main light. It rings longest.
- Eyelid and lash sit in one extra "eyelid physics" deformer above the normal lid deformers.

Sizes, measured by eye on the stills, so about +-2 % of eye width:
- iris holder width at P1 extremes about +9 % / -10 %, height nearly unchanged (157-167 s)
- highlight about 0.3x to 1.3x of rest size (117-126 s)
- highlight shift by P2 about +-6 % of iris width (129-137 s)
- single lash hair: about 17 % of eye width tall upright, nearly 0 when flat (372-376 s)

## Blink, 1/30 s steps
Slider positions as share of full range (P: +-100 %, eye: 0 closed, 100 open).

Blink at 481.2 s (P3 already rings longer; exact scale at that moment not read):

| t from start | eye | P1 | P2 | P3 |
|---|---|---|---|---|
| 0.00 (481.23) | 100 | 0 | 0 | -11 |
| 0.04 | 90 | +13 | -14 | +4 |
| 0.07 | 18 | +80 | -43 | -13 |
| 0.10 | 67 | -12 | +69 | -24 |
| 0.14 | 93 | -48 | +82 | +1 |
| 0.17 | 100 | -43 | +22 | +24 |
| 0.27 | 100 | -7 | -36 | -26 |
| 0.40 | 100 | +6 | +7 | +42 |
| 0.57 | 100 | 0 | 0 | -23 |
| 0.74 | 100 | 0 | 0 | +9 |
| 0.84 | 100 | 0 | 0 | 0 |

- Lid down about 0.07 s, up about 0.10 s, whole blink about 0.17 s. This is the editor's quick preview blink (next ones come after 0.6-1.4 s), not a natural pace.
- Settling after the lid is fully open: P1 about 0.3 s, P2 about 0.4 s, P3 about 0.75 s. P3 swings with a period of about 0.34 s.
- The slower blink at 281.87 s (older settings): down 0.13 s, held low 0.07 s, up 0.13 s.
- P1 overshoot here: one big swing back (-48 %), then a small one (+6 %). In the blink at 480.6 s: +86 %, -50 %, +7 %.

What is seen (4811-4821s_final_blink_30fps.jpg):
1. closing: lower light turns brighter cyan, iris wider;
2. lid opens to 67-93 %: the big light is pale, pupil narrow, highlight a thin sliver, iris narrower;
3. 0.14-0.20 s: eye open, single lash hair still lies flat on the lash line;
4. 0.27-0.34 s: hair stands up, light returns; 0.4 s small overshoot; then only the small lights still slide.

Gaze (431-436 s, 0.2 s steps): fast gaze changes trigger the same swelling, highlight growth and light change without a blink.

## Eyebrow
- BrowY: brow and shadow move about 11-12 % of eye width down and the same up (592-602, 626 s), roughly 4 % of face width.
- BrowForm: one side is a frown (outer start raised, middle sags, inner end low), other side a rounded surprised arch (632-644 s). The four corner combinations are made too.
- Shadow below the brow is a separate piece GLUED to the brow. The brow mesh is pasted into the shadow mesh so points match; weight is all on the brow. At 582 s the shadow stretches along when the brow is dragged far.
- Mesh points in the middle of the shadow were deleted because the shadow poked through (605-620 s).
- Brow transparency lets things show through; the author leaves it.

## Copy to the other eye
- Everything reflected, except the asymmetric highlight, which is kept out and put back (658-708 s).
- At far gaze the iris passed the lid, because it is clipped to the eye white; the lower eye white was reduced through a temporary deformer, so all four keys changed at once (717-762 s).
- At 863 and 867 s one eye is closed while the other stays open: physics is separate per eye.

## By area
- Hair, ears, tail, body, arms, legs, clothes, tongue, teeth, mouth corners, cheeks: nothing taught, nothing moves. No animal ears or tail on this model. Mouth stays a small closed downward line.
- Skin and shade seen: warm cream skin; pink-brown shadow between brow and lid; peach blush under the eye with 3-4 thin white scratch lines; white rim under the lower lash; white oval nose highlight with a short red-brown line below.
- Eye colour layers seen: dark red top, red middle with small darker marks, mint lower light, white highlight, violet spot on the navy lash line, brown outer lash end.
- Texture: soft brush edges, lash line not one flat colour (navy centre, brown ends).
- Expressions: frown, surprised brow, one-eye close. No others.
- Effects: none apart from the lights inside the iris.

## Could not judge
- Sound and tone. Natural blink rate. The author's exact deformer values. Which physics values were active in the exact second 481 s.
- Percent sizes come from different zooms of the editor and from stills with several parameters moved.
