> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 3D eye in live2d | vtuber making (jtCauy1zYTo)

- URL: https://www.youtube.com/watch?v=jtCauy1zYTo (channel "Rize | Live2D"; on-screen credit: rig rize2d, art OocCrs, vt kiraCrowe)
- Length 25.58 s, vertical 1080x1920, 30 fps. The picture itself is only the middle square (1080x1018).
- Viewed 2026-12-29. 705 of about 767 frames were captured in the page at 1080p; about 300 different frames were looked at on sheets: 0-22.6 s every 0.13 s or closer, 20.9-22.8 s about every 0.05 s, 22.9-25.48 s every captured frame.
- No sound was listened to. The clip is a sped-up work recording with captions, then a finished demo at 22.7-25.5 s.
- **Subject: ONE eye (gaze rig). It does not show hair, tail, body, arms, legs, tongue or teeth.**

Units: E = width of the eye opening, corner to corner. FW = face width (half face measured at eye level and doubled, 5.98 s, front view). E is about 0.31 FW.
"Measured" = patch matching at half resolution, about +-0.5 % E. "By eye" = read off an enlarged still, about +-2 % E.

## Work order in the clip
| time | caption | what is done |
|---|---|---|
| 0-2.7 | watch me making | flat eye: iris only slides under the mask; it looks like a sticker |
| 2.7-6.8 | imitation of sphere | square warp grid is bent into a ball. Circle guide used. Rows and columns bulge at the middle and crowd at the rim |
| 6.9-9.1 | moving eyeball in it | the iris grid is slid INSIDE the ball grid, so the iris narrows by itself near the rim; tested until almost gone in both corners (8.45, 9.12) |
| 9.2-10.9 | checking | up, down and corner poses; the corner poses come from a "synthesise corners" type dialog (10.6), then checked |
| 11.0-14.4 | create 3d effect | layers inside the iris (pupil star, shards, glow) are each moved a different amount at the extreme gaze |
| 14.5-16.4 | move eyelashes | upper lash and lid grid brushed toward the gaze, soft brush, red = weight |
| 16.5-17.7 | side movement | lower lid and lower lashes pushed sideways |
| 17.8-20.2 | looking down | upper lid pulled down in the middle |
| 20.3-22.6 | polishing | outer-up gaze plus lid closing checked together |
| 22.7-25.5 | (none) | clean demo |

## Ball grid (3.24-6 s)
- Ball diameter 1.22 E = 0.37 FW, centre on the resting iris centre, NOT on the middle of the eye opening (by eye).
- Ball is much larger than the opening: from above the lid fold down to the cheek. The brow lies at its upper rim but is not moved.

## Gaze, clean demo
Rest iris: 0.65 E wide, its top hidden by the lid, bottom touching the lower lid.

| pose (time) | pupil x | pupil y | visible iris width against rest |
|---|---|---|---|
| in-down (23.41-23.67) | -26 % E | +13 % E | 69 %, partly cut by the corner |
| out-down (24.04-24.27) | +23 % E | +13 % E | 64 % |
| out-up (24.61-24.81) | +26 % E | -7 % E | 59 % |
| in-up (25.21) | -25 % E | -7 % E | 68 % |
(by eye). The star pupil also narrows to about 70 % and leans with the ball. At the far side the iris becomes a tall slanted oval.

What follows the gaze (measured, extremes of the whole demo):
| part | sideways | up / down |
|---|---|---|
| main highlight | -8 / +6 % E (about 1/4 of the pupil) | -4 / +16 % E |
| upper lash tip | -3 / +4 % E | -3 / +12 % E |
| lower lash | -7 / +4 % E | -3 / +6 % E |
| brow (checked only 22.8-23.5) | 0 | 0 |

- Key idea: the big highlight belongs to the LID, not to the iris. At the outer gaze it hangs over the white, beside the iris (24.14, 24.61).
- Second highlight, the grey-white leaf at the outer iris edge, goes with the iris but slides further out: past the edge by 6 % E at rest, 9-12 % E when looking inward; it is gone when looking outward. This reads as a glass cornea.
- Looking down: upper half of the iris turns almost black and the lower glow shrinks. Looking up: the violet glow grows and a pale disc shows at the bottom.
- White of the eye: blue-lilac lid shadow at the top is clear when looking up and nearly absent when looking down.

## Timing (30 fps)
- centre to inner: 22.97-23.27, 0.30 s.
- inner, up to down: starts 23.30, highlight per frame 0,10,16,21,27,28,32,33,34,35 half-pixels: quick start, long soft end. 80 % in 0.17 s, complete in 0.30 s.
- across, inner to outer: 23.74-24.01, 0.27 s; top speed about 8 % E per frame.
- outer, down to up: 24.31-24.51, 0.20 s, with most of the move in 24.34-24.44.
- across back: 24.84-25.14, 0.30 s.
- holds between moves 0.2-0.35 s.
- Overshoot: none seen in iris, lid or highlight.
- Delay: on the way out the iris edge stops at 24.01, the highlight reaches 100 % at about 24.2 (about 70 % of its outer value at 24.01). That is compatible with 0.1-0.2 s lag of highlight and lashes, but the iris may only have hit its limit. Not proven.
- The demo is probably a hand-dragged parameter, so the times are a guide and not an authored animation.

## Lid closing (21.70-22.60)
- Upper lid comes down about 24 % E in 0.10-0.14 s (21.70-21.84), stops half shut, stays to 22.54, open again at 22.60 (may be a cut).
- Outer wing tip stays fixed; most travel is in the middle and inner part, so the lid line turns from an arch to a nearly straight slanted line.
- Fold line and glitter shadow come down with the lid and flatten. Brow does not move. Lower lid hardly moves.
- A fully closed eye is never shown.

## Lashes
- Upper: one heavy dark mass with a long outer wing, plus three separate large spikes on top that cross the lid and fold, dark core with lilac-grey edge light. A short spray hangs INTO the eye on the outer half and overlaps iris and white.
- Lower: fine line with 6-8 small spikes in uneven bunches, flat violet wedge as shadow under the outer third.
- Outer edge: 2-3 thorn-like spikes pointing sideways.

## Skin, shade, texture
- Skin is pale cream-pink; violet-pink airbrush around the eye and on the outer cheek, fading to cream toward the nose. No hard cheek shape.
- Eyelid: violet eyeshadow, white hot spot in the middle, fine white glitter grains around it; the same glitter under the lower lashes and white at the inner corner. The grains move with the lid and do not twinkle in the demo.
- Iris texture: ragged saw-tooth outer edge, near-black top, violet lower half, white radiating slivers, small dots, few rainbow shards (blue, orange, green). Star pupil with a long lower arm.
- White of the eye is light grey (not pure white), pink at the edges.
- Soft white glow at the nose bridge, about 9 % FW.

## Ear and decorations (seen 5.0-6.1 s, static)
- Pointed elf ear sticks out about 30 % FW, pink inside with darker mauve hollows, thick outline.
- Silver rod through the ear with an arrow end, blue star-shaped crystal below it, small cuff ring. No motion shown.
- Glowing constellation on the cheek under the eye: 5 joined dots, about 17 % FW wide, thin lilac lines, dots with bluish halo, plus a few loose stars. Does not move with the gaze.

## Mouth (static)
- Closed small smile, about 19 % FW wide, dark line thickest at the corners, corners turned up, one highlight above and one below. No mouth movement, tongue or teeth.

## Could not be judged
Hair, tail, cat ears, body bounce, arms, legs, poses, mouth-corner movement, tongue, teeth, cheek squash, expressions, ear or earring physics, full blink, both eyes together, head turn combined with gaze, exact number of grid divisions, parameter values, whether highlights use physics.

## Pictures
Overview sheets 000s, 006s, 012s, 018s. Grid: 003s. Layers and brush weights: 011s. Lid: 021s (two). Demo: 022s_demo, 023s and 024s (30fps = consecutive captured frames). Close-ups: 022s_iris, 024s_iris. Face, ear, mouth: 006s_face. Sheets are 1568 px wide screenshots; yellow numbers are seconds.
