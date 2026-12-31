> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Eyes Rigging WIP (X3_QjTLYo9c)

https://www.youtube.com/watch?v=X3_QjTLYo9c , length 26.32 s, 720x1280 vertical, watched muted on 2026-12-29.

**What it is:** a time-lapse screen recording of ONE eye being rigged in Live2D Cubism (0-18.8 s), then the finished eye driven by the mouse (19.1-26.3 s). No hair movement, ears, tail, mouth, tongue, body, arms or legs appear, so this clip says nothing about them.

**How much was looked at:** 1135 different frames were captured at quarter speed; about 270 of them were looked at in sheets (0-18.8 s every 0.1-0.13 s, demo every 0.1 s, both blinks at 1/30 s, 20 enlarged). A script tracked the iris parts in 227 demo frames (19.2-26.2 s). Not every captured frame was viewed.
Gaps longer than 0.2 s in the capture: 5.33-5.53, 5.73-5.98, 6.12-6.37, 6.38-6.63, 6.75-7.00 (all mesh editing).

**Units:** px = pixels of the 720 px wide video in the demo zoom. Eye opening about 555 wide x 290 high; iris about 390 wide. Tracker step is 3 px. The face is never shown whole, so share of face width could NOT be measured; use share of eye opening instead.

## Steps of the rig, in order
| time | what is done | sheet |
|---|---|---|
| 0.0-3.2 | upper lash closed first; lower lash mesh then bent with a round brush to meet it. Iris still shows above the lash (3.1 s): lash and eyeball mask are separate jobs | 000-005s_lid-close_steps |
| 3.3-5.1 | eyeball/white mesh squeezed down behind the closed lash | same |
| 5.2-6.7 | upper lash cleaned point by point at high zoom, mostly along the pink outline of the top edge | closeups_lash-mesh-and-deform-path |
| 7.0-9.8 | eyelid crease flattened and lowered; first by brush, then redone with a 4-point deform path | same |
| 9.9-10.3 | small lid highlight gets its own closed position | 005-010s_lash-crease_steps |
| 10.4-10.9 | open/close test | 010-014s_gaze-warp_steps |
| 11.0-13.0 | iris in a warp box moved sideways; upper lash adjusted for side gaze | same |
| 13.1-14.5 | lower lash, then white of the eye, adjusted for side gaze | same |
| 14.8-15.6 | up/down gaze for the iris warp | 014-018s_lids-follow-gaze_steps |
| 15.7-17.2 | look up: upper lash and lower lash re-shaped | same |
| 17.3-18.8 | look down: eyeball mask and lower lash re-shaped | same |
| 18.88-19.15 | red light leak, white, fade in (about 0.27 s): video editing, not a rig effect | 018s_flash_transition |

## Eyelids and blink
- Closing is a change of SHAPE, not a slide. The arch (centre high, left tip low) becomes a nearly flat line with a slight sag. Measured at x=240, the lash top goes down 288 px, about the full opening height.
- The tall centre spike and the outer spikes fold over: at 20.5 s they point DOWN. Halfway (20.43, 24.60 s) they are shortened and lie flat. This hides the flip.
- Lash stays a thick dark band when closed and keeps its small pink triangle highlight and blue streaks.
- Crease goes down about 108 px (37 % of lid travel) and flattens, so the lid skin looks like it unfolds.
- Lower lash rises 33-36 px at its centre (12 % of opening) to meet the upper one.
- Closed lid is not plain skin: a soft pink bloom (#f3b7f5 on skin #fce7f8) sits on the outer half, plus two small pale highlights.
- Blink 1: open 20.40, half 20.43, closed 20.47-20.53, half 20.57-20.63, open 20.67 = about 0.27 s.
- Blink 2: open 24.57, half 24.60-24.63, closed 24.67, two thirds open 24.70-24.77, open 24.80 = about 0.23 s. Last 9-12 px of lid settle by about 24.93, no overshoot seen.
- The picture inside the recording only changes every 0.07-0.1 s, so these times are +-0.05 s and the curve between is unknown.
- To check in our rig (20.47-20.53): the closed lash does not cover everything; a slice of eye white and half of the round highlight show below it, because the eye was looking up while closing.

## Gaze and lids that follow it
- Pupil travel seen: 174 px sideways (-81..+93, 45 % of iris width, 31 % of opening width) and 126 px vertically (42 down, 84 up, 43 % of opening height).
- Look up: lower lash CENTRE rises about 42 px (14 % of opening) while its outer end moves only 3 px. Upper lash rises about 6-9 px. Both match look down with the opposite sign but smaller (lower lash +9 px).
- Side gaze: lashes move 3-6 px only.
- Fastest sweep: 126 px in about 0.26 s (24.07-24.33).
- At far left the iris is cut by the inner lash and stays round; it is not squashed to fit.

## Layers inside the iris (depth)
- Parts that can be told apart: dark blue rim, light swirl rings, four-lobed dark pupil, glowing pupil base with tiny white dot, white heart highlight (80 px, 20 % of iris), white oval (54 px, 14 %) at the bottom, two 4-point sparkles, small oval lower right, dark shade from the lid.
- Sideways all move nearly as one: heart 0.99, sparkle 0.93, oval 0.97, iris edge 0.98 of the pupil's travel.
- Vertically they separate: heart moves 0.78 of the pupil (r 0.90, 164 frames), oval 0.47 (r 0.77, only 46 frames), iris edge 0.46 (r 0.68, weak). That is where the depth comes from.
- Look up (23.0 s): heart is mostly hidden by the lash, oval fully visible, the lower half of the iris glows. Look down (23.8 s): the top is almost black with a thin blue ring, oval hidden, glow sinks behind the lower lid. The eye gets a different light mood with gaze.
- During the blinks the heart is also lost behind the lid: no part is drawn on top of the lash.
- Lag or springy wobble of the highlights: could not be judged, source steps too coarse.

## Colour, shade, texture (sampled from a JPEG screenshot, approximate)
- skin #fce7f8, skin below eye #f4dbee; lash #210738 with violet-blue streaks and a thin bright pink-violet outline; shade under lash #030214.
- iris rim #321888 / #1c1173, pupil top #2b0a5a, ring #6620c5, pupil base glow #e589fd, iris bottom #f9d0fe. Very dark top to nearly skin-light bottom.
- White of the eye is NOT white: #ce9ae2 near the middle, #f9dff4 at the bottom, darkest under the lash.
- Outlines are coloured (pink-violet), never black. The lower lid is a fine line with three to four spikes, thickest at the outer corner.

## Cheeks and decoration
- Two hearts on the cheek under the outer half of the eye (pink about 58 px, dark violet about 75 px wide). They do not move in the blink or gaze.

## Expressions
- Only open, half, closed and gaze. No smile eye, anger or surprise. Brow is visible to 18.8 s and is never rigged here.

## Could not judge
Face-width shares, both eyes together, smile shape, brow, highlight physics, exact blink curve, parameter values and names (text too small), sound.
