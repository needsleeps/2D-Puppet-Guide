> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# pNKJZ6GbqkY - Live2D Tutorial: How to Rig / Animate Eyes! Full Process

- Length 1252 s (20 min 52 s), a lesson. Chapters and English auto-captions read whole.
- Looked at about 1,150 sheet cells: about 580 covering the whole clip at one per 2 s, about 570 dense ones (5-30 per second) at the parts that move. The cells were read at sheet size, not full screen; only 12 single frames were enlarged.
- Whole-clip pass had small holes; the listed ones were filled in `gap_fill_186-1094s`. A few holes of up to 3 s can remain in the talking parts.
- Model: a bald practice head with one eye drawn, then a second eye made by copying. Purple iris, dark wine lashes. The finished model with hair shows only at 3-7 s.
- Contains NO hair, ear, tail, mouth, tongue, cheek, body or decoration rigging. Those areas have nothing to report.

Units: ew = width of the white of one eye, eo = height of the open eye at the iris, iw = iris width, fw = face width at eye level. Measured by eye on enlarged frames, about +-5 % (+-10 % for fw). "Key" values are the author's own (captions).

## 1. Upper lid (main lesson)
Files: `703-706s_lid_steps_enlarged`, `280-333s`, `334-389s`, `390-466s`
- Author's keys on the open/close slider: 1.0, 0.8, 0.6, 0.2, 0.0. Five shapes, not two. Order made: 1.0 and 0.0 first (4:37), then 0.6 (5:47), 0.8 (6:14), 0.2 (6:44).
- Lash is bent along a line of 5 control points (4:14), not moved as a flat picture.
- Whole lash with corner tips = 1.19 ew wide. Band about 0.11 ew thick in the middle, about 0.18 ew at the outer corner.
- Lid position at the iris centre, share of eo still open:

| Frame | Open | Shape of the lid |
|---|---|---|
| 706.41 | 1.00 | arch, highest just outside the iris |
| 704.60 | about 0.90 | arch flatter |
| 704.80 | 0.45 | almost straight, falls toward the nose; covers the top of the centre light |
| 704.90 | 0.26 | already hangs down in the middle |
| 704.00 | 0 | deep bowl |
- The arch turns over into a bowl. The straight moment sits near half open. A plain two-key blend would pass through a wrong straight line at the wrong height, this is why the middle keys exist.
- Closed line sits at 0.97 of the way DOWN, on the lower lid, not in the middle of the eye.
- Closed bowl: depth about 0.49 of its width; outer half steep, nose half nearly flat.
- Outer lash root hardly moves (about 0.02 eo). It is the hinge.
- Outer extra lash turns over: points up when open, points out and down when closed; travel about 0.9 eo.
- Two short lashes at the nose corner stay on the end of the line and turn from down to nearly level.
- The red gloss patch stays at the same place on the lash in every step.

## 2. Lower lid, crease, brow
Files: `580-634s`, `636-700s`, `703-706s_lid_steps_enlarged`
- Lower line is short: 0.47 ew, only from the outer corner to below the iris; very thin, about 0.015 ew.
- Lower edge rises about 0.04 eo when nearly closed. Author first left it still, then came back because it looked dead (9:14).
- When closed, the lower line, outer side lash and extra lash are all tucked behind the closed upper line. The author made the upper lash half transparent to place them (608-628 s, 646-652 s).
- Crease line above the lid drops 0.17 eo at its outer end and 0.22 eo at its nose end when closed. It follows, but only about a fifth as far as the lid.
- Brow did not move at all in the blink. It is kept out of the eye group on purpose (14:28).

## 3. White of the eye, hiding the iris
Files: `390-466s`, `470-522s`, `524-578s`
- The iris is cut by the white. Closing squashes the white into a thin line under the lash; the iris then disappears by itself. The iris is not squashed.
- Fault shown at 8:17 (502-516 s): with only two keys the white did not match the lash in between. Fix: give the white the same 0.8 / 0.6 / 0.2 keys and match it to the lash at each one.
- Extra mesh points inside the white were needed first (7:11).

## 4. Iris drawing
File: `137-1172s_details_iris_underlay_shadow_box` (first picture)
- Iris 0.51 ew wide, 1.3 times as tall as wide, more a rounded box than an oval. Top just hidden by the lash, bottom touches the lower lid.
- Dark ring pupil 0.53 iw. Big light upper left 0.25 iw. Centre light 0.21 iw wide, 0.27 iw tall. Three pink marks in the lower part in a fan.
- Colours sampled from the video (compressed, so +- a few steps): iris top #370051, iris low #8c00c3, pupil #35014f, marks #fb3ba2, white #f9fef8, shadow on the white #edf0ea, lash and brow #54001e, lash gloss #ad0043, crease #c58065, skin #fbc9ac.
- Lash, brow and crease are never black: wine for lash and brow, warm brown for the crease.
- Lights do not move against the iris. No wobble or shine rig in this lesson.

## 5. Eye shadow layer
Files: `636-700s` (682-696 s), `694-700s_shadow_and_blink_5fps`
- A large see-through shape above and behind the lash also gets keys and follows the lid down. In the open eye it makes the pale grey band under the lash, about 0.25-0.3 eo deep.

## 6. Gaze
Files: `757-765s`, `765-773s`, `774-784s`, `826-839s`, `839-849s`
- Three keys per direction. Travel at the limits: left and right about 0.25 ew (= half an iris width) each way; up and down about 0.25 iris height each way.
- Looking down hides the pink marks; looking up shows white below the iris and hides the big light under the lash.
- Diagonals are made from the four sides ("synthesize corners", 13:16), so they also work.
- No lid movement with the gaze in this rig: lid stays still when the iris goes up or down.
- With the lid at about 0.6 and full look-up the pupil is hidden (838 s) and at 852.25 the iris is almost gone and the eye is only white. The author calls it no big deal but says to check it (13:49).
- Mesh centre of the iris must be on the pupil centre, or tracking will aim wrong (2:07-2:57).

## 7. Second eye
Files: `998-1052s`, `1054-1112s`, `1077-1094s_*`, `1114-1168s`, `1134-1141s`
- Copy, then mirror. Three separate steps are needed: mirror the shape; mirror the X values of the iris holder, or the eyes go apart and cross (17:56, seen 1085-1092 s); mirror the iris picture back so the light sits on the same side in both eyes (19:02).
- Author's advice: finish expressions on one eye first, copy last (19:58).
- Heart or star irises can go in the same holder and get the gaze for free (12:03).
- Eye with lashes about 0.39 fw, white about 0.33 fw, gap between the nose-side lash tips about 0.21 fw (frame 1172, stylised head with a big forehead).

## 8. Blink timing
Files: `003.4-004.7s_blink_30fps_eyes`, `003.0-005.3s_blink_15fps_face`, `005.3-007.6s_blink_open_15fps_face`

| | Close | Shut | Open |
|---|---|---|---|
| Blink 1 | 3.40-3.74 = 0.33 s | 3.74-3.97 = 0.25 s | 3.98-4.60 = 0.6 s |
| Blink 2 | 4.74-5.00 = 0.26 s | 5.00-5.34 = 0.34 s | 5.34-5.61 = 0.27 s |
- Probably a slider moved by hand, so NOT a target for natural blinking; it is slower than a normal blink. Useful for shapes only.
- No overshoot, no squash of the iris, no brow or cheek reaction seen.

## 9. Expression value
- At about 0.45 open the straight lid falling to the nose, with the brow still, already reads as cold and haughty (704.80; 3.50-3.60 with the finished face). This is my reading, not the author's.

## Tips for working
- Mesh: one row of points just outside the edge, one further out, one inside, then fill (0:42-1:22).
- Darken the canvas behind white parts to see the edge (3:12).
- Name and group everything right after copying (16:53).

## Not judged
- Sound and voice; only captions were read.
- Exact slider value in each enlarged frame: the panel was too small to read, so openness was measured from the picture.
- Whether the iris gets narrower at the far left or right: it is cut by the white there, no clear answer.
- Shadow layer opacity.
