> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# head angles xyz rig + easy aug physics, live2d step by step guide (1pFJuldwlOQ)

- URL: https://www.youtube.com/watch?v=1pFJuldwlOQ (channel chupuko), length 2921 s, 1080p. Lesson; the model is a full-body girl with grey/navy hair, two pigtails, human ears.
- Viewed 2026-12-29. All chapters and the whole auto-caption track were read. Sound was not listened to.
- About 950 frames looked at on sheets. **Not every 2 s**: 2-343 s every 11 s (plus 2-107 s every 3 s), 332-520 s every 4 s, 540-2620 s every 8 s, 2628-2712 s every 4 s, 2762-2914 s every 5 s. Dense: 40.2-43.9 s every 0.1 s, 2730-2752 s about every 0.27 s, 2819.9-2831.5 s about every 0.066 s, 2733.4-2735.57 s and 2826.85-2828.48 s every 1/30 s. 55 stills enlarged from 1080p.
- Time stamps: sheets made by seeking are exact. The sheets `2730s_turn_physics_steps` and `2825s_bounce_steps_66ms` were taken during play and their labels run about 0.5 s early (compare 2827.00 there with 2827.55 on `2826s_release_steps_33ms`).

Unit FW = bald face width at rest, front view. "By eye" = read off enlarged stills, about +-0.02 FW. "Measured" = centre of all skin-coloured pixels per frame; hair covers part of the skin, so take the percentages as +-5 points.

## Order of work (chapters)
| time | step |
|---|---|
| 110 | own parameters "angle X/Y/Z physics" (-30, 0, 30) separate from the tracker inputs angle X/Y/Z. Art is rigged on the physics ones |
| 211-322 | face skin and face LINE are two layers with the same mesh, glued together |
| 322-740 | angle X on the bald face: one warp, 5-6 rows of handles, 10x10 divisions, smooth handles. Then the outline itself is corrected by hand |
| 743-838 | angle Y |
| 839-1044 | corners: made from X+Y automatically, then the far forehead is pushed IN by hand |
| 1044-1322 | eyes, brows, nose, mouth, each in its own warp |
| 1346-1620 | ears with inverted mask |
| 1625-2085 | front hair, side/tied hair, flicks, pigtails |
| 2085-2150 | second warp over the eyes so they bulge |
| 2150-2310 | jaw line hidden when looking up |
| 2313-2630 | angle Z: rotation, neck, hair fall |
| 2631-2860 | physics |

## Face shape (404s_face_shapes_large.jpg, by eye)
- Rest: face height 1.29 FW. Neck visible under the chin 0.21 FW, neck width about 0.25 FW.
- Full angle X (544 s): chin moves **0.29 FW** sideways, middle of the skull only about 0.04 FW, total width stays 1.0 FW. So the turn is made by the chin and the inner lines, not by sliding the head.
- Far side outline has 3 bends: forehead out, dip at eye level, cheek out, then a straight run to the chin. Near side stays one long clean curve.
- Lumps on the outline (588-652 s) are removed with a point on each peak and a point between, then smoothed.
- Looking up (824 vs 840 s): chin rises 0.06-0.09 FW and skull top drops about 0.05 FW, so the face gets shorter. All cross lines arch up. Looking down (812 s): cross lines sag.
- Corners (876, 892 s): skull top drops about 0.2 FW, chin moves 0.34 FW sideways. Up-corner chin height nearly unchanged; down-corner chin 0.09 FW lower.
- The teacher shows the automatic corner first and says it is wrong because the far forehead sticks out; it must go in, as on a ball.

## Neck (matters for a neck that looks too long)
- Looking up the chin line is hidden by an invisible round patch the size of the chin that masks only the face LINE, not the skin (2150-2310 s). The jaw then melts into the neck and the neck shadow edge reads as the chin.
- Looking up, visible neck grows from 0.21 to about 0.37 FW (2300 s, by eye). It still looks right because the lower face is shortened, the chin is tucked and the top of the neck carries a dark slanted shadow.
- 2284 s: with a side turn the near jaw line stays drawn and only the part under the chin fades. She notes that a patch in the wrong place at rest makes the jaw vanish when turning.
- Tilt (2436-2540 s): neck has its own warp. The top rows are rotated with the head and made a little WIDER under the jaw, the bottom row at the collar does not move. Without it the neck looks broken.

## Eyes, brows, nose, mouth, cheeks
- Far eye gets narrower, about half the near one at full turn (1540, 1572 s, by eye); its outer lashes almost touch the outline.
- Extra warp on top of the eye (2085-2125 s) pushes the eye outward at a side turn, mostly on the iris, because the first version looked concave.
- Brow: 4 columns of handles so it can bend over the brow bone.
- Nose: a dot at rest. Its shine becomes a longer slanted stroke at the turn (1244-1300 s), three points along it pull the little colour into a line.
- Cheeks: blush is a separate layer. At the turn the near patch widens, the far one is squeezed to a thin strip at the outline, and she uses it as a guide for eye placement. There are 3 short hatch strokes on the near cheek.
- Mouth: only moved and squeezed with the turn. One open mouth is seen at 1324 s. No mouth-corner, teeth or tongue lesson.

## Ears (human ears; 1346-1620 s)
- Ear art lies ABOVE the face and is masked by an inverted, invisible copy of the face. At the turn that copy is pushed back on the near side, so the near ear appears in front of the head (1572 s), and the far ear is covered. No draw-order switch, so no pop.
- Several earrings per ear move with it. Ears do not bounce by themselves.

## Hair
- Layers: front hair (one shared warp plus one per lock), tied side hair in skull shape with a braid, small flicks, pigtails. She says front plus back only looks flat; a middle layer must appear at the turn.
- Front hair puffs OUT on the turning side and tucks in on the other. The parting stays the anchor.
- Side locks move more than the centre fringe, for depth.
- Look down: fringe slides further over the face. Look up: less. Pigtails go the other way: up when looking down, down when looking up.
- Tilt: each pigtail has its own warp and is turned so it hangs toward the floor (2588 s). Same for the rest of the hair.
- 1756-1900 s shows the bald skull behind the hair during turns: a middle layer is needed there.
- Hair colour: grey with navy roots and navy tips, one dark curved lock across the fringe. Drawn, not discussed.

## Tilt
- Rotation centre is moved from the face centre down to the mouth/chin (2356-2412 s). Final tilt about 27 deg to each side (eye line, 2516 and 2588 s, +-3 deg).

## Bounce physics (2631-2860 s, 2676s_physics_settings.jpg)
- One pendulum per axis. Input angle X, type ANGLE, effect 100. Output angle X physics. Duration 10 (as spoken), shaking 0.8, reaction 1, overall acceleration 1. Same for Y and Z.
- Type ANGLE keeps the head at the new angle. Type POSITION swings and always returns to 0 (good for hair or wind).
- The output does not quite reach the drawn maximum; effect 50 gives clearly less.
- Measured at 1/30 s:

| event | travel | overshoot | back swing | calm after |
|---|---|---|---|---|
| left to full right, 2733.70-2734.30 | 98 px | 8 px = 8 % | 4 px = 4 % | about 0.5 s |
| right back to centre, 2734.67-2735.00 | 48 px | 10 px = 21 % | none seen | about 0.3 s |
| wild shaking let go, 2827.55-2828.2 | 38 px | 11 px = 29 % | 3 px = 8 % | about 0.6 s |

- The jump itself takes one or two frames (33-66 ms) because the slider jumps. All the softness is in the settling.
- Hair crown shifts less than the face: about 0.36-0.40 of the face travel in the first two rows.
- Intro demo (40-44 s): tilt from one side to the other in about 0.3 s (43.10-43.40), settled by about 43.8; one blink at 42.5. Shoulders and clothes stay still.

## Not in this clip or not judged
- Tail, cat ears, legs, arms, body bounce, teeth, tongue, texture and effects: not shown. The body is still.
- Skin: flat peach with blush and one brown-red neck shadow; shading is not discussed.
- Pigtail lag was not measured. Hair physics is left for the next lesson.
- Slider positions were not logged, so delay between input and head was not measured.
- An advert interrupted the viewing; its frames were dropped.

## Pictures
002s, 332s, 540s, 1116s, 1372s, 1908s, 2404s = overviews. 404s, 764s, 1108s, 1996s, 2308s = enlarged. 040s, 2730s, 2733s, 2825s, 2826s = movement steps. 2676s = settings.
