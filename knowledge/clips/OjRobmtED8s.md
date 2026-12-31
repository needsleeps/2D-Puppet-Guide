> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# OjRobmtED8s - Live2D tutorial: Physics Basics - How to Rig Hair!

- Length 1117.8 s, watched in 720p/1080p. Lesson over 15 minutes: chapter list and all automatic captions read (they contain recognition errors), whole picture track sampled every 2 s, key parts looked at closely.
- Frames looked at: about 915 sheet cells. 559 at 2 s spacing (whole clip), about 332 closer ones (0.15-0.4 s apart), about 24 enlarged stills.
- Only MEASURED by script, not looked at one by one: every recorded frame (30 fps, some dropped) of 823.4-831 s, 879.3-884.3 s and 1088-1096 s: pendulum dots, parameter sliders, lock tips.
- Subject: a floating chibi head with red hair. No body, tail or animal ears on the lesson model. The host avatar is a masked cat-like character.
- fw = visible face skin width, about 162 px in the 960 px frames. By-eye sizes about +-0.02 fw. Colours are 5x5 averages from compressed video.

## Chapters
0:00 parts, 0:35 warp deformers, 1:20 angle X/Y, 2:00 angle Z, 4:15 physics parameters, 5:00 part shapes, 6:00 back, 6:45 side, 7:30 front, 9:00 physics, 9:45 groups, 10:00 inputs, 12:04 pendulums, 12:49 outputs, 13:50 tweaks, 15:08 brow tip.

## 1. Hair build
Files: `000s_overview_2s`, `096s_overview_2s`, `114s_angleXY_steps`
- 5 parts: top tuft, front bang, front sides, back side locks, plain dark back oval. Each has its own warp deformer.
- Two separate jobs: deformers carry the head turn (angle X/Y); the mesh shape itself carries the swing parameters. They add together, so swinging works at any head angle.
- Swing parameters run -1..0..1 with 3 key shapes: Hair Move Back, Side, Front, plus an own one for the tuft.
- The back mesh is very dense because it bends a lot. A 5-point path down the middle bends both sides at once (`366s_hair_back_side_keyforms`).

## 2. Head tilt Z (120-252 s)
Files: `139s_angleZ_steps`, `192s_overview_2s`
- With all hair simply parented to the head tilt, the long back hair turns like a stiff board (140-145 s).
- Fix: an extra warp around the back hair, keyed at Z -30/0/+30 with a COUNTER-rotation and a small shift, so long hair keeps hanging down while the head tilts. Counter angle not stated or measured.
- Speaker says a warp placed inside a rotation deformer stopped transforming for him, so he used a warp. His finding about his setup, not checked by me.

## 3. Key shapes of the swing
- BACK (`374s_386s_hair_back_key_large`): face looks left, both long lock tips swing right by about 34-38 px on that picture, roughly 0.17 fw of the turned face. Movement grows from about zero at ear height to full at the tip. The dark oval stays still; a strip of it shows beside the left lock, so no hole opens.
- SIDE (`430s_442s_hair_side_key_large`): -1 against +1. Speaker calls it a bounce in and out. The difference I see is very small, about 0.01-0.02 fw at the flick tips. Too small for a grand model.
- FRONT (`470s_bang_mesh_and_topknot_keys`): path follows the diagonal of the bang, bend is along the hair direction, not straight sideways. One end is a small upward "pop". Travel not measured.
- TUFT: its two leaves bend; built separately. Travel not measured.

## 4. Physics numbers
Files: `765s_pendulum_default_table`, `815s_output_table`, `878s_pendulum_tuned_table`, `1089s_final_settings_and_turn_large`
- Inputs: Angle X position 70 %, Angle Y position 30 %, Angle Z angle 100 %. Normalisation -10/0/10. Calculate FPS 60.
- Two pendulums in a chain. Default both: length 10 (this version labels it "Duration"), shaking 0.95, reaction 1.0, acceleration 1.0.
- Tuned: first unchanged; second length 8.0, shaking 0.8.
- Outputs: Hair Back from pendulum 1; Front, Side and Top from pendulum 2. All 100 %, scale 1.0. Later Top reduced to 50 % because it was too bouncy.

## 5. Measured movement
Files: `822s_physics_default_steps`, `823s_physics_default_graph`, `879s_physics_tuned_graph`, `1088s_physics_tuned_graph`, `574s_no_physics_steps`

| | Default (822-831 s) | Tuned (1088-1096 s) |
|---|---|---|
| Swing period, 2nd pendulum | about 0.70 s | about 0.63-0.66 s |
| Each half swing keeps | about 0.6-0.7 of the last | about 0.4-0.6 of the last |
| Successive peaks after stop (px from rest) | 42, 30, 18, 11 | 14, 6, 2.5, 1.5 |

- Mouse moves were different in the two takes, so compare the ratios, not the sizes.
- Default is still swinging 1.4 s after the head stops (826.35 to 827.7 s). Tuned is almost still about 0.9-1.0 s after.
- Chain delay (tuned): head support peaks at 1088.90 s, first pendulum 1089.03, second 1089.10. Next turn: 1089.50, 1089.53, 1089.63. So about 0.03-0.13 s, then another 0.07-0.10 s.
- Hair goes AGAINST the head first, then overshoots past it. Head slider right peak 1088.93 s; Hair Back is at its opposite end at 1088.67 and over the other way at 1089.03. Hair Front does the same at 1088.93 and 1089.37. Front therefore runs about 0.3 s behind back.
- Slider use in that fast shake: Hair Back about +-0.45, Hair Front about -0.7..+0.6 of full. Full key shape is rarely reached.
- Default take: eyes travel 0.60 fw side to side; lock tips 0.20 fw in total.
- No-physics take (575-580 s): hair follows the turn, no swing remains after the head stops. Looks like a hard shell. Good "before" reference.
- Tilt also drives the swing (`838s_tilt_physics_steps`, 844-850 s). The recording dropped frames there; not measured.

## 6. Brows visible through the bangs (908-1100 s) - useful trick
File: `1075s_1086s_brow_through_hair_large`
- Front hair and side hair are duplicated with their deformers. One copy stays solid BEHIND the eye/brow folder; the other lies in FRONT at about 60 % opacity.
- Result: brows and upper lashes show softly through the bang, hair colour stays full over the skin, and both copies move together.
- Seen at 1086 s: brow lines are a faint darker red on the bang, clearly weaker than a brow drawn on top.

## 7. Shade, texture, skin
- Crown #b1473b, lower bang #963433, lock top #ac4337, lock end #8a2d29, inner oval #3f0903. Only soft gradients, no strand texture.
- Shine: broken row of soft orange dashes and dots, mirrored on bang and sides. It moves with the hair; no sliding shine seen.
- Outline is a darker red, not black. Skin #fcd2b5, blush area #fac0ab, very soft edge. Face outline is bright red.
- A simple teaching model; used for structure and timing.

## 8. Mouth, cheeks, expression, body, decorations
- Mouth stays a small closed line. No teeth, tongue, corner or cheek movement.
- Brow and Angry/Love sliders exist in the list; no expression change was clearly shown.
- Turning: iris leads toward the look direction together with the head. In the physics window the eye sliders follow the same mouse.
- Host avatar (`906s_avatar_steps`): pops in from below with both arms raised (907.2 to 907.6 s), leaves by 908.4 s. Layered cape, rope loops, paper charms, collar and bead bracelets. Its own secondary motion was not measured.

## Could not judge
- Tail, animal ears on the lesson model, tongue, teeth, legs: not in the clip.
- Exact counter-rotation of the tilt; travel of front bang and tuft keys.
- Effect of 50 % on the tuft: frames at 898-907 s were too few to measure (`898s_top50_steps`).
- Outro 1104-1117 s seen only at 2 s spacing.
- Real render rate: the screen recording repeats frames, so times are +-0.03 s, up to +-0.1 s in 879-884 s.

## To try on our rig (suggestions, not from the clip)
1. Chain two or more springs per lock: root group on spring 1, tips/bangs on spring 2, about 0.1 s later. Period near 0.65 s, each half swing keeping about 0.45.
2. Counter-rotate long hair under head tilt.
3. Give long locks clearly more than 0.17 fw of tip travel and split them into more strands with different periods; this model has one shape for all.
4. Two-copy bangs for brows and lashes.
5. Keep a dark full back shape so gaps never show background.
