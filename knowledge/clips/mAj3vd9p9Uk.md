> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# enjoy the process! eye rigging in live2d
URL: https://www.youtube.com/watch?v=mAj3vd9p9Uk | length 58.76 s | vertical 1080x1920, 60 fps video; the model itself updates every second frame (30 fps)
On-screen text: "3h of rigging in 1min". Credits in the picture: rig rize2d, art OocCrs, vt kiraCrowe.

## How it was watched
- 1959 frames were held in page memory (video played at 0.2-0.5 speed, several passes); 499 different frames were looked at on sheets.
- Whole clip at 0.2 s steps or closer. Blinks at 55.75-56.4 and 56.83-57.88 at 1/60 s.
- Holes that could not be filled: 31.87-32.4, 32.4-32.9, 32.92-33.43, 35.9-36.55 (0.5-0.65 s each), a few of 0.2-0.5 s near 24.6, 48.6, 51.2, 53.6 and 55.1.
- 0-55.6 s is a sped-up screen recording: shapes are useful there, timing is NOT. Only 55.65-58.2 s is taken as normal speed (assumed from the smooth motion, not stated).
- Sizes read by eye from sheets, error about 5-10%. FW = face width at eye level, doubled from nose to right edge because the left side is cut off. Colours are 5x5 px averages.
- Only one eye, seen from the front. The clip has no hair, tail, body or arms.

## Time map
0-5.9 eye shape while blinking (blend shape "[L] Eye 1") | 6-9.3 outer corner bend ("Eye 3") | 9.35-10 blink test | 10-11.2 closed shape ("Eye close 1") | 11.2-12.1 test | 12.1-20 upper lash tufts ("Eyelash 1", "2") | 20-21.2 test | 21.2-25.8 lower lashes | 25.9-35.6 iris and star pupil ("Pupil 1", "2", "3") | 35.7-36.6 test | 36.7-44.6 iris mesh and lower glow | 44.6-51.9 side shine, prism shards, blue rays ("Highlight 1", "2") | 51.95-53.15 gaze test | 53.2-55.6 main highlight ("Highlight 3") | 55.65-58.2 finished blinks

## Main lesson: three layers of jelly inside one blink
See 057s_blink-jelly_large, 056-057s_blink2_60fps, 057s_blink2-settle_60fps.

Timing, blink 2 (blink 1 is the same within one or two model frames)
- 56.85 lid has not moved yet, but the iris is already narrower (anticipation, about 0.03 s)
- 56.88 lid half way | 56.92 nearly shut | 56.95 shut. Closing about 0.07-0.10 s, in only 3 model frames
- shut until 57.08, about 0.15 s (blink 1: 55.85-56.05, about 0.2 s)
- 57.10 a narrow slit | 57.13 fully open. Opening about 0.05 s, faster than closing
- blinks start at 55.77, 56.85 and about 57.95, so about 1.1 s apart. That is a demo rhythm, not a natural one.

Width compared with rest (56.83 = 1.00)

| time | iris width | star pupil width | main highlight |
|---|---|---|---|
| 56.90 closing | 0.80 | very thin | tall narrow |
| 57.13 just open | 1.30, and clearly flatter | 1.78, tilted | wide and flat |
| 57.25 | 1.17 | 1.44 | round |
| 57.30 | 1.16 | 1.34 | round to tall |
| 57.40 | 0.97 | 0.66 | tall narrow |
| 57.50 | 0.94 | 0.55 (thinnest seen) | tall, about 2.5 times as high as wide |
| 57.62 | 0.96 | 0.97 | tall oval |
| 57.75 | 1.00 | 1.11 | round |
| 57.90 | 0.95 | 0.92 | next blink starting |

- The star swings about twice as far as the iris, and the highlight follows its own curve. This is why the eye looks wet and alive.
- From open to about rest: 0.6-0.7 s. One big over, one under, one small over.
- When it opens, the iris is also lighter (lilac fills most of it); the dark upper half comes back in about 0.1 s (57.13 to 57.22). The lower glow and prism shards spread, then gather again.
- The lid itself does not visibly bounce. The white shows all round below the iris just after opening.

## Eyelid, lashes, eye white
See 056-057s_eye-open-closed_large.
- Closed line lies on the lower lid line, not in the middle: the upper lid does all the travel, the lower lid stays almost still.
- Closed shape is a shallow bowl at the inner side, then rises to the outer wing. Outer tip drops with the lid but stays the highest point.
- The crease line goes down with the lid by about 70% of the lid travel and turns from an arch to an almost straight slope. The eye shadow area opens up below it, so the closed eye is a beautiful picture of its own: lilac shadow, one white shine band with a glitter cloud, thin pink crease.
- Every upper tuft has its own mesh and is bent alone: first short tuft leans about 20-30 degrees over (12.15 to 13.1), the inner long lash rotates about 20 degrees (18.5 to 18.9), and the outer wing bends from curled up to hanging below level (14.5 to 15.5). There are two lash blend shapes with different bends, so tip and root can move at different times (reading of the labels, not proven).
- Lower lashes have 5-6 small tufts, each moved with a brush; two tufts stand on the outer white edge too.
- The side line of the eye white is purple, with 2 spikes. The white is shaded blue grey under the lid (201,197,223) and warm near white low down (237,234,237).
- Lash colour is not black: (66,54,92) with purple base, (50,45,65) in the dark iris, plus a few lighter violet strokes on the wing.

## Iris build (many separate parts)
See 027-050s_blendshapes_large. Parts confirmed because each was edited alone:
1. iris base with rough, hairy edge; grid warper squeezes it wide with bulging sides (27.3) and narrow (27.9)
2. star pupil, its own small warper (33.5)
3. soft glow oval low in the iris: goes from flat oval to tall dome to thin bar (40.3, 41.1, 44.5)
4. side shine that lies over the iris edge onto the white, from thin streak to round dot (44.7-47.3)
5. rainbow prism shards, thin, in left, lower and right groups (47.5-49.7)
6. blue ray flower behind the main highlight (49.9-51.9)
7. main white highlight with magenta rim and 3-4 small dots below; tilts and turns oval (53.2-55.5)
Also seen: glitter dots, a white dot low in the iris, second small pale highlight sitting on the lash line.
- Sizes: iris 0.20 FW wide, whole eye about 0.32 FW, star about 0.46 of the iris width, main highlight about 0.11 of the iris width.

## Gaze (51.95-53.15, 009-053s_face_gaze_large)
- Iris centre travels about 0.16 FW from inner to outer end.
- At the ends the iris gets narrower: about 0.63 of rest at the outer end, 0.68 at the inner end. It is also partly covered at the inner corner.
- Main highlight moves only about a quarter of the iris travel (about 0.04 FW), so it stays near the lid like a real reflection.
- Looking down: the upper lid follows down and the crease rises away from it; lower lid gives slightly. Whole eye opening changes a little sideways with the gaze.
- Speed not usable (sped-up part).

## Skin, shade, texture
- Base (241,225,225), under the eye (243,217,227), cheek side (238,213,219), side edge of the face (239,207,220). Only small steps: the colour comes from pink at the edge of the face, not from grey.
- Nose: a big soft white light, about 0.08 FW wide, one tiny vertical plum mark, and a very faint grey shade below it. No line.
- Glitter: about 10-20 tiny pale dots of different sizes under the eye, plus one soft four-point sparkle. Very cheap, very rich.
- Face outline is dark plum, not black.
- While the eye shape is edited a red tint covers the area; this is the editor's selection colour, not blush.

## Mouth and cheeks
- Mouth stays a closed small smile, about 0.19 FW wide, plum line, darker at the ends, with corners up. One white dot above and one longer soft shine below as the lip.
- It does not move with the blink. No teeth, no tongue, no mouth corner movement here.
- Cheek: soft pink patch with glitter on the inner side of the far cheek (9.45). No cheek lift.

## Ears (007s_ear-earring_057s_lower-lid_large)
- Long pointed elf ear, not a cat ear. It does not move by itself in this clip.
- Shading: 3 levels of rose inside, a hard dark hole, broad pale light on the rim. Useful for the inside of a human-type ear.

## Decorations
- Constellation on the cheek: 5 pearl dots joined by pale lilac lines with a blue glow, about 0.17 FW wide. It stays still through the blink.
- Bar earring through the ear with a spike, bead and blue four-point star gem; silver cuff lower on the rim. The gem repeats the star of the pupil. A grey blob near it belongs to an unfinished or blurred part; unclear.

## Expressions
Only blink and gaze. Face stays calm. Brow: thin grey stroke about 0.38 FW long, hardly moves in the blink.

## Could not judge
Hair, tail, body, arms, legs, hair physics, tongue, teeth, talking, head turn, right eye. Physics settings and parameter curves are not shown. Sound was not used.
