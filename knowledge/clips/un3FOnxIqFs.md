> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# un3FOnxIqFs - "【7】Flowy bouncy 2 types of Hair physics" (Merely.wufeii)

https://www.youtube.com/watch?v=un3FOnxIqFs
Length 939.7 s, 1920x1080, 30 fps. A LESSON (Live2D Cubism 5.0 screen recording) longer than 15 minutes. All chapters and the whole auto caption track were read; key parts were looked at closely.

Chapters: 0:00 XY physics parameters / 4:36 Skinning (long hair) / 7:54 Breath / 9:06 rest of the short hair rigging (author says "can skip"; no speech after 9:28).

Model: young man, anime style, full body, brown hair with white locks, long thin white side tails, round animal ears. Not our character; used only for hair physics.

## Frames
- Whole clip: at least 1 frame in every 2 s, about 500 frames looked at as small thumbnails (overview files).
- About 250 more looked at closer (key shapes, step sequences 1/15 s apart, settings panels, art close-ups). Some repeat a moment.
- 1,150 frames in six demo parts (182-189, 234-243.5, 361-373, 508-526, 526-532, 926-938 s) read by script: the red slider dots of the physics window were turned into values -1..+1. The five parts with curves or tables below use 918 of them; 361-373 was only viewed.
- Labels: READ = number shown on screen. MEASURED = from pixels. SEEN = by eye. SAID = captions. GUESS = mine.
- Dropped frames: 926-938 has 26.5 frames per second; 239-243 and 508-526 have holes, so no timing is taken from 239-243.
- Whether the author changed the speed of the demo recording cannot be known. The 3.0 s breath suggests normal speed at 508-526.

## 1. Parameter layout (0-60 s, READ + SAID)
- 10 hair parameters, all -30 / 0 / +30, blend shape: set 1 = head X1 X2 X3 Y1 Y2; set 2 = 2head X1 X2 X3 Y1 Y2.
- X = left/right, Y = up/down. X1 X2 X3 = top, middle, tip of the strand. So each strand bends in three places, one after another.
- Two sets because "I don't want all my hair to move in one motion". Set 2 is slower and goes to longer strands. On-screen note: more than two sets is even better.
- Physics deformer goes INSIDE the head-angle deformer, so hair keeps the head perspective.

## 2. How a strand is drawn at the ends (68-130 s; 074-107s_bang_key_shapes.jpg)
- Warp deformer on one bang; bent with a soft brush (weight 74 %, stiffness 37 %, READ at 111 s).
- X1 bends from the upper part and the whole lock swings: at 80-83 s the lock moves far enough to bare the forehead and the brow. X2 bends the middle, X3 mostly the tip. Root line stays still. SEEN.
- Y (diagram at 114-125 s): NEVER only move hair straight up and down. Head goes up -> strands pull together, long and thin. Head goes down -> strands spread out and tips flick outward and up. A side strand swings sideways. SAID + SEEN.

## 3. Physics numbers (READ)
Inputs:
| group | Angle X (position) | Angle Y (position) | Angle Z (angle) | Breath |
|---|---|---|---|---|
| head X | 100 | 0 | 100 | 0 |
| head Y | 0 | 100 | 0 | 10 (angle), later 20 on 2head Y |
| long hair, first | 64 | 36, Reflect ON for left | 100 | 0 |
| long hair, final | 64 | 36, left Reflect ON, right OFF | 90 | 10 (angle), left Reflect ON |

Pendulums ("Duration" column, longest first):
| group | lengths | shaking influence | reaction time | acceleration |
|---|---|---|---|---|
| head X | 9.6 / 6.1 / 4.1 | 0.8 | 1.0 | 1.0 |
| head Y | 9.6 / 6.1 / 4.1 | 0.7 | 1.0, later 1.2 | 1.3 at the end |
| 2head X | 9.6 / 6.1 / 4.1 | 0.76 | 1.2 | 0.9 |
| 2head Y | 11.2 / 6.1 / 4.1 | 0.7 | 1.0 | 1.3 |
| long hair l | 11.3 / 9.9 / 7.7 / 6.9 / 4.7 / 4.1 / 3.1 | 0.8 | 1.2 | 1.0 |
| long hair l(2), second tail | same first four | 0.8, later 0.78 | 1.0 | 1.0 |
| long hair r 2 | same first four | 0.78 | 1.0 | 1.0 |
- Output scale 50. Author shakes the head, then uses "Increase output" so each segment uses its range: X1/X2/X3 at the same scale 50 reached 113 / 82 / 60 %, then scales 50 / 61 / 83 gave 117 / 104 / 106 %. Without this the tips move least.
- Left/right long hair and both layers have slightly different numbers on purpose, so they never move as a pair.
- Captions say the slower set gets "reduced reaction time"; the table shows 1.0 -> 1.2.

## 4. What the motion does (926-938 s, MEASURED; 926-938s_curves_final.jpg)
Values are share of full parameter range.

Side turn, head -0.45 -> +0.60 in about 0.35 s (starts 935.2 s):
| segment | small move first | main swing | swing back | next |
|---|---|---|---|---|
| X1 | none | -0.61 at 0.23 s | +0.20 at 0.47 s | -0.04 at 0.77 s |
| X2 | +0.25 at 0.20 s | -0.43 at 0.37 s | +0.22 at 0.60 s | -0.07 at 0.80 s |
| X3 | +0.19 at 0.23 s | -0.43 at 0.43 s | +0.28 at 0.63 s | -0.11 at 0.83 s |
- Hair swings AGAINST the head move, then over the middle by 33 % (X1), 51 % (X2), 65 % (X3). Then nearly still: at rest about 0.4-0.5 s after the head stops.
- Middle and tip first go the OTHER way for about 0.2 s. That makes the S shape. This is the clearest "soft" cue.
- Delay over the 12 s: X1 -> X2 about 0.11 s, X1 -> X3 about 0.15 s. Set 2: 0.15 and 0.19 s.
- Set 2 against set 1: X1 at the same time, X2 and X3 only one frame (about 0.04 s) later, and tip range 0.36 against 0.48. The difference between sets is small.
- While the head HOLDS a turn, hair goes back to 0. A turn gives only a passing swing.
- Head TILT is different: with tilt +0.91 held (528.0-528.9 s) X1 stays at +0.27 and set 2 at +0.34; tilt -0.80 gives -0.22 / -0.32. Hair keeps hanging down by gravity.

Nodding, about 0.7 s per nod (926.2-930.2 s):
- 2head Y1 reaches 0.8-0.95, Y2 0.4-0.5, Y2 follows about 0.19 s later. head Y1 0.4-0.5, Y2 0.2. So long strands move twice as much as short ones in a nod.
- Both side tails open like wings when the head is lowest (927.20 s), and close behind the shoulders when it is up (927.43 s). Tip-to-tip at the widest about 3.7 face widths. By eye from 927s_nod_flare_large.jpg.

Long tail whip (930.6-931.4 s; 930.6s_whip_large.jpg, 930.7s_long_hair_whip.jpg):
- Head goes from full left to right. At 930.77 the tail still hangs on the old side. At 931.03 the other tail is thrown out to about 1.5 face widths from its root, nearly level with the shoulder. At 931.13 the root already comes back while the tip still points out and curls up. At 931.43 it lies on the shoulder. Swing about 0.4 s, return about 0.4 s. By eye.
- The tail is fan shaped when it flies: root thin, belly wide, 3-4 separate curled ends. The curls sit on their own second layer.

## 5. Long hair by skinning (276-475 s, READ + SAID)
- Three path points on the lock -> cut into 5 pieces glued together, each with a rotation deformer inside the one before.
- Trap: rotation pieces stop following the head XY deformer. Fix: first put 3 keys on Angle X and Angle Y on the lock itself, then skin it. Hair root then stays on the head when it turns.
- No separate Y group needed: Angle Y input 36 is enough because a side tail already swings outward.

## 6. Breath (474-526 s)
- One deformer over the whole body; second key lowers the chest slightly. Amount too small to measure in the thumbnails.
- Breath period 3.0 s (peaks 510.2, 513.2, 516.2, 519.2, 522.2, 525.3 s). MEASURED.
- Hair with the head still: head Y1 moves +-0.06, 2head Y1 +-0.02, raised to +-0.07 when input went 10 -> 20. Never fully frozen.

## 7. Rest of the short hair (554-925 s; 604-890s_hair_groups.jpg)
- Done piece by piece, each with its own deformer: right side, left side, white lock over the left eye, bangs, under-bang strands, middle hair, back hair, ahoge, side tufts near the jaw, face-framing strands. After nearly every piece the author opens the physics window and shakes the head. SEEN.
- Ahoge is three separate curls, each its own layer (part list at 0 s, art at 844 s).
- Only looked at every 2 s; exact key values per piece were not read.

## 8. Look: hair, skin, ears (896.5 and 844 s; 896s_844s_art_face_ear.jpg, colours MEASURED at single points)
- Hair: middle (202,158,115), crown (204,169,136) lighter and greyer, bang tip (143,101,78), outer tips (131,88,65). So root light, tip dark and redder.
- Highlight is a broken ring of 6-7 separate square-ish patches, not one band: cream centre about (228,231,198) with a mint edge. A different hue from the hair, which gives the shine.
- White locks are not pure white: (216,211,198), shaded side (160,128,107).
- Bang tips over the face are partly see-through and show a little skin colour. SEEN.
- Skin: cheek (253,234,215), chin (253,244,233), edge of cheek (246,214,193). Shadow under the bangs (217,174,162), neck (218,183,172): warm rose, not grey. Jaw line is red-brown, thicker than inner lines.
- Whisker marks: 3 thin pale lines per cheek. Nose is one white dot and a short line.
- Eyes: dark red top (132,51,45), pale mint bottom (222,251,236).
- Ears: round, inner pink (245,203,199), brown rim (195,159,123), white fluff tuft at the inner base with separate pointed hairs, piercings and rings. Ears sit inside the hair, tufts overlap the root.
- No fine grain texture seen; softness comes from brush gradients and thin loose strands crossing the outline.

## 9. Expressions, mouth, tongue, teeth (only by chance, 528.7-531.8 s, random pose; 528s_mouth_random_pose.jpg)
- Small open mouth with a red inside, a lighter tongue area low in it and a small white tooth at the upper edge at 529.6 s; a grin with a light tooth band at 531.0 s; pout at 531.4-531.8 s; eyes closed at 529.4 s.
- Shapes change with the random pose, so timing is no reference for acting. Too small to measure corners or tongue travel.
- At 536 s the author switches mouth parameters OFF for random pose because of odd shapes. SAID.

## 10. Decorations (SEEN)
- Hair clips (two dark bars) stay fixed on their lock and turn with it. Collar chains, flower pin, coat tails and ear rings are drawn. No motion of them was seen in the sequences looked at; it was not measured.

## Not in this clip or not judged
- Tail: none seen. Ear motion: ears only turn with the head; own flicks not seen here (lesson 9 of the series covers ears).
- Cheek puff, mouth corners, tongue movement, body bounce, arms and legs: not taught here. Arms and legs were still.
- Effects (sparkles, tears and so on): none.
- Rows 5-7 of the second and right long-hair pendulums, normalisation numbers of every group, and output reach of all groups at the end were not read.

## To try on our puppet
1. Three bend points per lock (root, middle, tip) driven by a chain, delay about 0.11 and 0.15 s, overshoot growing 33 -> 51 -> 65 %.
2. Let middle and tip lead the wrong way for about 0.2 s at the start of a turn.
3. Head turn = passing swing that returns to 0. Head tilt = lasting hang, about 0.3-0.4 of range at strong tilt.
4. Nod: locks spread and flick outward when the head goes down, gather and lengthen when it goes up. No straight up/down sliding.
5. Give every lock group its own numbers (length, influence, delay), and left and right slightly different.
6. Scale each segment until a hard shake reaches 100 %, so tips are not weaker than roots.
7. 5-7 segments for long hair, fanning ends, separate curl layer; root follows the head angle.
8. Breath into hair: 3.0 s period, +-0.06.
9. Highlight as separate cream patches with a coloured edge; rose shadow under bangs; darker, redder tips.
