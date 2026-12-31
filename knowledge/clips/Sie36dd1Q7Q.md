> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 【8】Body rig XYZ+ steppies

https://www.youtube.com/watch?v=Sie36dd1Q7Q - 561 s, 1920x1080, a Live2D lesson (Cubism). Watched 2026-12-29.

**Looked at:** 702 frame views in contact sheets (281 for the whole clip, one per 2 s; 421 for details, some moments seen twice), plus 99 frames measured by pixel colour at 30 fps (no picture kept). Every frame time was checked against the decoded frame. All auto captions read. No sound heard.
Chapters: 0:00 upper body XY / 2:37 arm layer change / 3:42 lower body XY / 5:34 body Z + hip / 6:36 physics / 8:14 leg steppies.

Model: a standing boy, animal ears, white waistcoat, long two-pointed cape, tattooed arm hanging on the screen right, other hand on the hip. He is NOT the style target; only the motion is useful.
Scale for the numbers: figure height H = about 718 px. Face width about 85 px is an estimate by eye. "Left/right" below = screen side. Pixel error about +-2 px, +-1 frame (0.033 s).
**Input is the author's mouse drag, so speeds are his hand speed, not a designed timing. Delays between parts are the rig's.**

## Body sway, one fast swing left > right > left (547.83 > 548.33 > 548.87, measured)
| part | travel | share of H | note |
|---|---|---|---|
| belt (hips) | 64 px | 8.9 % | travels MORE than the head |
| hair/head centre | 53 px | 7.4 % | about 0.83 of the belt |
| left shoe | 27 px | 3.7 % | about 0.4 of the belt |
| right shoe | 12 px | 1.6 % | about 0.2 of the belt |
- 0.50 s and 0.53 s per crossing. Head and belt reach the end in the same frame (+-1): no lag there.
- Hanging hand reaches its left end about 0.13 s after the belt. On the right it is hidden behind the body, so its return peak (548.60, 0.27 s after the belt) is less certain.
- Belt also dips about 20 px (2.8 % H) between the extremes, but he moved the mouse up and down too, so do not copy that as a rule.

## Steppies (small foot lift) - the main lesson
- Left shoe lifts 10 px at most (770 > 760, **1.4 % H**), and slides 27 px. Right shoe stays planted (768-770).
- The lift comes **while crossing the middle, not at the end**: lowest value at 548.17-548.27, body end at 548.33, foot down again by 548.43. So up about 0.1 s before the end, planted about 0.1 s after. Second swing (549.37) the same.
- Why: the lift is driven by a pendulum on Body X position, so it follows speed, not position.
- Physics group "leg up l" (520 s, readable): input Body X, type Position X, 100 %; Body Z, Body Y, Breath 0; normalisation -10..10; one pendulum: length 10.0 (column is labelled "Duration"), shaking influence 0.65, reaction time 1.0, acceleration 1.0. Output only leg up l, scaled up with Increase Output.
- Version 1 (0..1): foot lifts only when going left. Version 2 (-1..1, the same lifted form copied to both ends): lifts both ways. Author prefers version 2 and says the other leg can have it as well; in the clip only one leg does it.
- It is a blend shape on the leg's own warp deformer, added on top of Body X/Y.

## Legs in Body X / Y (3:42-5:30)
- One long warp deformer per leg, 3 x 3 key forms on Body X and Body Y. The other leg is the same deformer copied and reflected, with Body X reversed.
- Feet stay on the floor while hips move: legs become slanted lines that reach away from the hips.
- First try failed (277-285 s): outward reach worked only one way, and knees bending inward in the squat did not suit masculine legs. He says every model needs trial and error. For a feminine model the inward knee may suit; not shown.
- Strap on the thigh is deformed on its own mesh to follow the leg's turn.

## Squat (Body Y down, 553.3 > 553.7 > 553.9, measured)
- Head top drops 32 px (**4.5 % H**), belt 26 px (**3.6 %**), shoes move 1-3 px. Legs only shorten and widen; no visible knee fold.
- Down 0.27 s (head), back up 0.23 s. The belt starts about 0.15 s before the head top moves.
- Cape: points spread from about 176-185 px to **191 px at the widest (553.57), 0.13 s before the lowest body point**, then close quickly while rising (about 147 px at 553.77). Rest width was not cleanly measurable (hand and tattoo have the same colour), so treat the size of the flare as "clear to the eye".

## Upper body (0:00-2:37)
- Order: arm on the screen right = rotation deformer at the shoulder; arm with hand on hip = warp deformer that includes the hand (it is attached to the torso, so it cannot rotate freely); torso + accessories = one warp "torso XY". Arms are children of the torso.
- 3 key forms each on Body X and Body Y, then "synthesize corners" for the diagonals.
- An extra rotation deformer over the whole model with its pivot at the chest just MOVES the whole figure with Body X/Y. This gives most of the sway.
- Hanging arm: 3 keys on Body X, angle opens on one side, closes on the other.

## Arm passes behind the body (2:37-3:17)
- Arm layers duplicated into a second folder below the lower body, and draw order one lower at the far right key of Body X. In the measured swing the hand vanishes behind the hip from about 548.10 to 548.43 and comes out again. Strong depth for very little work.
- He says without the back hair, changing the draw order alone would have been enough.

## Body Z and hip (5:34-6:36)
- Body Z is a separate deformer above breathing. He REVERSES it: the body leans against the head tilt. He calls it cooler ("more swag"). 364-371 s shows both versions.
- Hip = blend shape on the Z deformer, driven by physics (391 s, readable): Body X Angle 50, Body Z Angle 50 reflected, Body Y 0, Breath 0; angle normalisation -20..20; length 10.0, shaking 0.64, reaction 0.8, acceleration 1.5. So hips answer sooner and stronger than the leg lift.

## Hanging arm as a pendulum (6:50-7:43)
- Three rotation deformers (upper arm, lower arm, hand), parameters generated by Modeling > Skinning > Generate parameters for rotation deformer, range 40 ("40 is fine").
- Final input: Body X Position 66, Body Z Angle 100 reflected, Body Y Position 25, Breath 0. Three pendulums: length 9.8 / 6.1 / 4.1, shaking 0.67 (first try 0.8), reaction 1.0, acceleration 1.0.
- First-try output scale 30 on all three; largest output 25.3 / 17.1 / 12.6, so each lower joint turns less. Final output scale not shown.
- 457-460 s: the arm swings visibly away from the body and the wrist bends after the elbow.

## Cape / cloth
- One warp for perspective with Body X/Y, and above it physics parameters body x1, x2, x3, y1, y2 with different speeds. The brush selection at 408 s is strong at the hem and fades to nothing at the hip: hem moves most, waist none.
- When the body goes right, the cape trails left: one long triangle on the left, the right one hides behind the leg (548.33). Reverses on the other side.

## Decorations
- Chest chain cut into two meshes: hanging string (skinning, bends) and the curved loops (physics blend shapes). Same texture copied, unwanted part erased in each. The finished chain motion is skipped in the clip.
- White shoulder locks/fur fly far out after the turn and are the most lively secondary motion in the picture (548.33, 548.60). Not measured.

## Ears
- Round ears flatten or rise with head movement at 350-355 s and 520-560 s. On screen: "I recorded this clip after done ear rigging". Rig is the subject of the next lesson. Parameters visible: ear trigger, ear down, ear in/out, ear 1-3 per side.

## Hair
- Parameter list shows head x1-x3, y1-y2 and a second set 2head x1-x3, y1-y2. Rig itself is in lesson 7. Fringe keeps moving after the head stops; not measured.

## Skin, shade, texture
- Nothing taught. Seen: warm light skin with soft pink edge at the arm, full tattoo texture that follows the arm bend without visible swimming; white trousers get their shape only from pale grey folds. No shadow changes with the pose were visible.

## Mouth, tongue, teeth, cheeks, expressions, effects, tail
- Nothing to learn here. Mouth stays closed, neutral face, no tail, no effects. A blush toggle exists in the list but is never shown.

## Not seen / could not judge
- Physics numbers of the body x/y set and of the cape are never shown. Leg lift output scale not shown.
- The struggle to find the leg physics numbers is cut out.
- Only one leg lifts; a real two-foot step is only mentioned.
- Overshoot could not be separated from mouse movement, so no overshoot value is given.
- One lapse in the overview: talk-only and dialog frames were seen small; key dialogs were enlarged.
