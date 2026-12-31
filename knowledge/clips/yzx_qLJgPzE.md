> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# yzx_qLJgPzE - "quick brow rig tutorial" (Live2D step-by-step guide)

- Length 432 s (7:12). A lesson: one model, front view only, most of the screen is the editor.
- Looked at about 1,100 sheet cells plus 17 large stills. Whole clip at 1 frame per second (0-429 s); movements at 1/5-1/30 s. Times overlap, so this is not 1,100 different frames.
- Auto captions were read for about 60-429 s (0-60 s is the intro chat, partly read).
- Not on a sheet: the last 3 s (429-432). In `sheet_008-029s...` the first 8 cells have wrong labels (two capture loops ran at once); 2-5 s is covered correctly by `002s_intro...`.
- fw = face width at the temples, front view. Zoomed editor views were converted to fw through the editor's zoom numbers (74.7 % and 211.4 %). Sizes about +-10 %, times +-1 frame of the sheet step. Colours are 5x5 pixel averages of compressed video: a guide only.

## What the lesson does
| Time | Step |
|---|---|
| 60-104 | Default list has 8 brow parameters (L/R of Y, X, Angle, Form). She keeps only Y and Form for each side, because her face tracker sends only those. X and Angle are for hand-made animation. |
| 104-139 | Each brow gets its own warp |
| 139-172 | Hand-placed mesh: about 24 points around the outline, a little outside the ink, plus a line of points down the middle (`163s_...`) |
| 173-183 | Path deformer with 4 points: head, 1/3, 2/3, tail (`178s_...`, `222s_...`) |
| 184-198 | Brow Y: 3 keys, the whole warp moves up or down |
| 199-289 | Brow Form: 3 keys, bends the 4-point path. She then shapes each of the 9 Y x Form combinations by hand |
| 290-300 | Links the two sliders and scrubs through all corners to look for bad in-betweens |
| 300-356 | Copies and mirrors the brow, first linked, then puts the copy on its own R parameters so one brow can rise alone |
| 357-404 | Turns on auto blink, plays a random pose in the physics window |

She says a blend of corners can also be made automatically, or Form can sit on a second warp; shaping corners by hand gives more control.

## Brows - measured (main find) `brow_nine-key-shapes_3x3.jpg`
- Brow length 0.22 fw, thickest about 0.03 fw. Head end is loose hair strokes with gaps, tail is one clean point. Colour #4b4961 in the middle, lighter #625962 at the head, darker rim on the lower edge and tail.
- Y up: +0.06 fw. Y down: -0.037 fw. Up is about 1.6 times down; down stops just above the lash spikes.
- Shapes (slope from head to tail; "arch" = middle above the straight line between ends):

| Key | Slope | Arch |
|---|---|---|
| Neutral | tail about 7 deg higher | +0.013 fw (gentle arch) |
| Up + Form 1 | tail about 4 deg LOWER | +0.03 fw (round, surprised or worried) |
| Up + Form -1 | tail about 11 deg higher | slightly hollow |
| Form -1 | tail about 6-7 deg higher | -0.013 fw (hollow, stern) |
| Down + Form -1 | tail about 11 deg higher | -0.02 fw (angry; head almost on the lash) |

- So the mood comes from BENDING, not from turning the brow. In Form -1 the tail tip hardly moves (under 0.01 fw) while the head and middle sink 0.025-0.035 fw. In Form 1 the middle rises and the tail drops.
- Down + Form 1 is weaker than Up + Form 1 (flatter arch): the corners are not simple sums.
- `323 s eyes-brows emotions large`: the eyes are identical in all 30 frames, yet the face reads calm, worried, angry or proud from the brows alone. 324.8 (high, bent, tail up) reads haughty; 323.6 (low, bent) reads angry.

## Left and right apart `395s_`, `396s_`, `400s_`, `401s_`
Editor's random pose, traced on 263 frames. It is random test motion, not acting, so use it for looks, not as timing to copy.
- Left and right run separately. At 396.93 one brow is at its top while the other is at its bottom; this raised-one-brow look reads as doubtful or mocking at once.
- One full travel 0.13 fw down in about 0.9 s (396.93-397.8), then 0.09 fw back up in about 1.6 s. Eased at both ends, no overshoot seen.
- Jumps at 396.87-396.90 and 402.30-402.33 are the random clip starting and looping: a hard pop in one frame. Shows how bad a missing blend looks.

## Blink `394 s blink 30fps large`
- One auto blink seen between 391.6 and 396.8. Close 394.50-394.63 (0.13 s), shut 1-2 frames (0.03-0.07 s), open 394.67-394.80 (0.13 s).
- No squash, no overshoot, and brows, cheeks and mouth do not move at all. Clean, but mechanical: a place where we can do better.
- Lid detail worth taking: as the lid falls, the upper lid skin is revealed with a pink band along the lash line and pale skin above; the crease line slides down with it; lash spikes flatten into the closed line; the lower lash stays.

## Skin, shade, texture `303 s face front large`, `398s_...`
- Light skin #e5c7b3 (brow area), #e4d0b9 (chin). Forehead under hair shadow #c49a8b, one flat warm tone that fades out softly between the eyes. The hair shadow has two pointed light gaps over the inner eyes, so the brow head sits on light skin and the tail on shade.
- Blush is large: from the outer eye down the cheek, about 0.2 fw wide on each side, #f8a88c at the outside fading to #f1b996, with 3-4 thin slanted strokes on top. It also colours the lid and the skin beside the eye.
- Nose: a white drop (#fdede4), about 0.04 fw tall, a small dot below. No nose line.
- Neck: shadow #c39989 below the chin with a slanted lower edge, then light #e5d0b9. Shadow covers about the upper half.

## Neck (front only) `398 s physics random-pose large`
- Chin to collar about 0.16 fw, neck width about 0.23 fw. It does not look long: the shadow takes the upper half and a collar plus necklace close the bottom. The clip has no turned or tilted head, so it cannot answer how the neck should look at an angle.

## Eyes (still art)
- Eye with lashes about 0.32 fw wide. Upper lash is one heavy dark shape with 3 upward spikes; lower lash is a row of small teeth. Iris dark at the top (#27314a) to pale blue below (#bbd7e4), one four-pointed white star as the main light.

## Mouth, teeth, cheeks
- Mouth only in one still smile: a thin line about 0.14 fw wide, both corners hooked up, two tiny fangs, soft pink (#de9986) under the line. No mouth, tongue or cheek movement in this clip.

## Hair, ears, decorations, body
- Hair is mostly hidden for work. Seen: striped light/dark strands, a thin braid at each temple, two low tails, dark ends (#2c2a44). No hair movement to measure.
- Human ears with small rings and studs; no animal ears, no tail.
- Heart pendant on a rope chain, overall buckles. Body stands still.

## Small chibi in intro and outro
- Pop-in 4.67-5.03 s: slides up in about 0.35 s, fast start, long soft stop, no overshoot (`004s_...`). A picture effect, not a rig.
- Closed happy eyes at 22.5 s are a one-frame swap held several seconds; brows rise a little with it. Nothing else moves.

## Could not judge
- Brow timing in real acting (sliders are moved by hand, the pose is random), brows at a turned head, brow with real smile, laugh or cry.
- Hair, ear, tail, tongue, tooth, cheek, arm and leg movement: not in the clip.
- Brow X / Brow Angle example (88-92.6): brows mostly under the fringe and very small; travel not measured.

## Ideas for our model
1. Four-point bending brow, Y and Form, separate for each side, with 9 hand-shaped corners.
2. Keep the tail tip nearly fixed when frowning; sink the head and middle.
3. Range +0.06 / -0.037 fw; keep the lowest pose just clear of the lashes.
4. Haughty resting face: one brow up about 0.03-0.04 fw with the tail raised, the other low and slightly hollow (our proposal, from the look at 324.8 and 396.9).
5. Test by scrubbing Y and Form together through every corner, with the hair hidden.
6. On a blink let the brows dip slightly and late. The clip does NOT do this; this is our proposal.
