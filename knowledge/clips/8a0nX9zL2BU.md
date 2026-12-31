> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 8a0nX9zL2BU - "Smooth Arm Rigging! | Live2D WIP"

https://www.youtube.com/watch?v=8a0nX9zL2BU
Length 18.9 s, vertical 1080x1920, 60 fps source. One continuous screen recording of the Live2D editor, no cuts seen.

**What it is:** ONE bare arm layer (upper arm, forearm, hand with 5 clawed fingers, tattoo on the shoulder) on white, driven by physics. There is no head, face, hair, body or clothes. Use it only as an ARM + HAND FOLLOW-THROUGH reference.

## Frames
- 656 frames (0.02-18.6 s, average 35 per second, largest hole 0.13 s) captured and measured by script.
- About 400 of them looked at by eye as small thumbnails; 8 hand and 4 upper-arm crops enlarged at full resolution.
- Not looked at: the last 0.3 s (18.6-18.9).
- Labels: MEASURED = from pixels. SEEN = by eye. GUESS = my reading.
- Angles are from straight down, plus = swings toward screen left. Unit "arm" = shoulder mark to wrist, about 460 px at half size.
- Green spikes in the plot (2.7, 5.9, 7.2, 8.1, 10.6, 13.3, 15.4 s) are errors of my script, not motion.

## Arm: the three joints follow each other (main finding)
| part | range MEASURED (5-95 %) | extremes | delay behind upper arm |
|---|---|---|---|
| upper arm | 4..23 deg | -2..29 | 0 |
| forearm | 17..37 deg | 14..41 | 0.20 s (correlation of speeds 0.73) |
| hand | 16..44 deg | about 14..51 | 0.33 s (0.67) |

- Same moment read at the turning points, upper / forearm / hand: 7.62 / 7.82 / 8.02 s; 8.58 / 8.85 / 9.02 s; 11.62 / 11.78 / 11.92 s. So 0.16-0.33 s per first joint, then 0.03-0.20 s more to the hand.
- Range grows down the chain: 19 -> 20 -> 28 deg. The hand swings about 1.5x the upper arm.
- One swing there and back takes about 0.95 s (upper arm low points 7.62 and 8.58 s). A half swing is 0.4-0.6 s.
- Best example 0.84-1.95 s: upper arm peaks 25 deg at 1.05 s, forearm 38 deg at 1.22 s, hand 51 deg at 1.42 s, when the upper arm is already back near 12 deg. The arm reads as an S curve, not a stick.
- Elbow bend (forearm minus upper arm) keeps changing, about 5 to 27 deg. It never goes fully straight and never bends backward. MEASURED from the curves.
- Holds are not frozen: 2.1-2.8 s and 9.4-10.3 s the angles drift 3-8 deg while the shoulder is nearly still.
- Shoulder anchor itself travels: x 182 px (0.40 arm), y 127 px (0.28 arm). The arm hangs from a moving body; nothing is pinned to the screen.

## Elbow and outline (SEEN, enlarged)
- One continuous skin outline through the elbow: no seam, no circle joint, no overlap line in the crops.
- The outer elbow keeps a soft corner while the inner side is one smooth curve; the upper-arm line changes from straight (2.05 s) to slightly S shaped (8.7 s).
- Width stays steady: 78 px near the shoulder, 60 at the elbow, 68 at the forearm bulge, 47-59 at the wrist (half-size px, 4.4 s; wrist over the whole clip). No pinching seen.

## Hand and fingers
- The hand also ROLLS. Visible dark palm-side finger area runs 2900 to 6200 px, a factor 2.1. MEASURED.
- Open pose (1.45, 4.4, 8.7 s): fingers fan flat to the left, thumb far to the right, V gap about 90 deg or more. Closed pose (1.0, 10.85 s): fingers hang down together, thumb lies next to or over them. SEEN.
- The fingers do not move as one plate: the three dark middle/back fingers slide and overlap differently in each crop, tips curl last, thumb opens and closes on its own.
- Fastest change 8.33-8.90 s: hanging hand -> flat fan -> pointing down again in about 0.6 s.
- 13.80-14.35 s: fan to hanging claw to thumb out in 0.55 s, a clear whip.

## Skin, shade, texture
- Base (245,243,255). Edge shade near the outline about (226-231,223-229,242-245): only 15-20 levels darker, soft, on both sides. MEASURED at one frame.
- Soft blurred patch at the inner elbow, very faint. It moves with the bend point.
- Colour gradient to lavender over roughly the last half of each finger; finger undersides are one flat darker lavender. Outline is grey violet, not black. SEEN.
- Tattoo at the shoulder follows the skin when the arm turns.
- No specular, no texture grain, no light change with the pose.

## Rig panel (left edge, names cropped away)
- Three groups of 5-6 sliders move together with spread values (at 2.05 s), so each segment has several chained parameters rather than one angle. SEEN. GUESS: physics outputs for arm, forearm, hand/fingers.

## Not in this clip, cannot be judged
Hair, ears, tail, mouth corners, tongue, teeth, cheeks, expressions, face, body bounce, legs, clothes, decorations, hairstyles, effects. Source of the movement (tracking or mouse) and rig settings are not shown. Raised arm, crossed arm and strong elbow bend are never shown.

## To try on our puppet
1. Drive upper arm from body motion, forearm with 0.20 s delay, hand 0.33 s, finger tips a little later.
2. Let ranges grow: 1.0 / 1.05 / 1.5. Swing period near 0.95 s.
3. Add a hand roll parameter: fan open at the outward end, closed at the hanging end, thumb separate.
4. Keep drift of 3-8 deg during holds.
5. One skin outline through the elbow with 60-78 px style width change, no visible joint.
