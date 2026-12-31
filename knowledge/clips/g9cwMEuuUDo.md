> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# g9cwMEuuUDo: Head lean, body turn, shoulder shrug rigging (#live2d #vtuber)

Length 59.70 s, vertical 1080x1920. A sped-up rigging tutorial. The character has a red toy-screen box for a head, two round eyes, a real neck, T-shirt, jacket, jeans.
Viewed: about 480 sampled frames on contact sheets (some times repeat): whole clip at 1 per s, 18-33.5 s at 2 per s, 4.6-18 s at 6-8 per s, 34.7-54.5 s at 5 per s, 54.6-59.6 s at 10 per s, 55.2-58.2 s at 30 per s. Another 142 frames (54.93-59.63 s, 30 per s) were measured by a pixel script, not judged by eye one by one.
Not every one of the video's frames was viewed. No sound was used.
Unit: W = width of the head box from the front (351 px at half size, 702 px in the video). A box is wide compared with an anime face, so ratios to NECK width (0.24 W) carry over better.

## Neck (the most useful part)
- Visible neck, head edge to collar centre: about 0.18 W, or 0.75-0.8 neck widths. Neck width 0.24 W.
- Turning, looking up and looking down (54.93-58.43 s): the lower edge of the head stays between y 350 and 356 of 960. That is under 2 % of W. Looking up or down does NOT open more neck.
- Top of the neck moves sideways only +-3 px (under 1 % of W) in the turn.
- Look down: top edge of the head drops 0.06 W (84 to 104). Look up: it drops 0.09 W (84 to 114). The box is foreshortened toward the chin; it does not slide off the neck.
- Head lean: +-14.5 degrees (label on screen: -3.5 at 5.72 s, -13.5 at 5.97 s, -14.5 at 6.22 s). Pivot is inside the lower part of the head, just above the neck top, on the centre line.
- Lean, before and after (13.30 against 7.47 s): centre length of the neck 208 against 211 px, so unchanged. Side toward the raised end +25 %, other side -22 %. Top of the neck shifts 2-4 % of neck width; collar and neck base do not move.
- A warp grid holds the neck: lower rows fixed, upper rows turn with the head (7.5-13.5 s). It reaches up behind the head, so no gap opens.

## Shade and skin
- Chin shadow is a hard-edged band on the top of the neck, about 0.15 neck width high, plus a darker plane down each side with a thin orange edge line.
- At 7.47 s the lower edge of the band is still level while the head leans. From 13.9 to 18 s a second warp turns the band; at 14.72 and 17.92 s it follows the head. So shadow has its own deformer.
- Skin is pale pink with a dusty rose shadow, not grey. By eye only. Texture of skin: none.

## Shoulder shrug (34.8-47.3 s)
- Outer shoulder point rises about 0.37 neck width (0.09 W) (45.30 s up, 45.50 s rest). Collar centre: about 0. First stripe at the chest centre: about 0.1 neck width. So lift fades toward the neck.
- Shoulder line changes from sloping to nearly level; the stripes become a deeper V. Neck length stays the same in the pictures compared.
- The sleeve is a separate piece. Moving only the torso opens a wedge gap (36.9, 45.3 s); arm and sleeve are brought along afterwards (46-47 s, both shoulders shown closed at rest).
- Done with mesh points and a soft round brush first, then a grid.

## Body turn (47.4-54.7 s, result 55.3-58.2 s)
- Small: chest edges move 80 to 94 and 450 to 463, about 0.04 W. Shoulders tilt: one goes up 0.02-0.03 W while the other goes down as much.
- The near jacket panel widens, the far one narrows, the centre opening shifts. Hips and legs look still.

## Head turn
- Outline narrows from 351 to about 295 px (0.84 W) and a side face appears. Eyes slide with the box and pupils lead toward the turn side.

## Timing (video time, 30 fps samples)
- Rest to full turn 0.10-0.13 s, hold 0.13-0.25 s, back through centre in about 0.10-0.17 s. Head and body start in the same sample; no delay or overshoot was measurable.
- The demo is probably sped up, so do NOT copy these seconds.
- 58.4-59.6 s, head still: shoulders sink 6 px (0.017 W) and the arms spread 8 + 4 px, then return; repeats after about 0.8-0.9 s. Looks like breathing or a small shrug; the parameter is not shown.

## Expressions
- Blink as "> <" chevrons on both eyes: 1 sampled frame at 56.10 s, 2 frames at 57.60-57.63 s.

## Clothes and meshes (18-34.7 s)
- Mesh points follow the outlines and big folds of collar, jacket panel, sleeve and cuff, with a second ring of points outside the outline.
- 33-34.7 s: the gap between the trouser legs is closed by dragging the mesh edges together.
- No secondary cloth swing seen.

## Not in this clip
Hair, ears, tail, mouth, mouth corners, teeth, tongue, cheeks, body bounce, arm or leg poses, decorations, light effects.

## Could not judge
Real playback speed, parameter ranges in the small panel, exact deformer names, whether the shrug closes the sleeve gap at full lift (rest was shown closed), jacket behaviour during a full shrug.

## Files
- 013s_neck_rest_vs_lean_zoom.jpg and 055s_neck_all_angles_zoom.jpg are the two to open first.
- NNN-NNNs names give the time range; yellow labels in the pictures are the player time.
