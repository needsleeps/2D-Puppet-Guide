> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Live2D Tutorial: Mouth Rigging! Full Process

https://www.youtube.com/watch?v=-9Vj6efM9BU , 572.0 s (9:32), 1920x1080. Watched 2026-12-29.

## How it was watched
- Whole clip: 287 tiles, one every 2 s (`*_overview.jpg`); 570 s and 571.5 s are black. Whole English auto-caption transcript read. No sound.
- Enlarged: 440 more tiles (some times repeat), the opening mouth at 1/30 s. Total 727 tiles viewed.
- A script also measured the mouth outline in about 295 frames that were not looked at one by one: 56 of the opening (step 1/15 s), about 92 at 317.6-334.6 s, 147 at 334.2-340 s. A first pass over 334.7-340 s was wrong (the stream changed resolution); it was thrown away and measured again.
- One seek timed out in the 124-133 s sheet, so one tile there may show a neighbouring frame.
- Subject: only the mouth. Simple flat model, front view. The slider is dragged by hand from 317 s on, so those speeds are not acting. The mouth at 0-3.5 s is a ready made talking animation: use that for timing.

## Build
- Five parts: upper lip, lower lip, teeth, tongue, mouth cavity. Teeth and tongue are clipped by the cavity. Each lip is a dark line PLUS a patch of skin that hides the cavity (7-55 s, `045-210s`). The teeth are later doubled into an upper and a lower row (378 s).
- Lip mesh: a dense double row of points along the line, few points in the skin (39-55 s).
- The lip line is bent with a path of 5 control points: 2 corners, 2 halfway, 1 centre (204-210 s). Opposite points are moved together to keep symmetry.
- Mouth form -1 / 0 / +1 times mouth open 0 / 0.3 / 0.7 / 1.0 = 12 drawn shapes (118-170 s, `070-170s`). The two extra open steps give control of the way in between.
- Shapes can be copied whole from one key to another (476-532 s); several cells of the sheet are nearly the same.

## Sizes
Unit = width of the closed neutral mouth. That mouth is about 14 % of face width (read by eye on the 308 and 341 s stills, +-1 %).

| shape | time | width | height | note |
|---|---|---|---|---|
| neutral closed | 324.2 | 1.00 | 0.08 | corners 0.045 above the centre |
| neutral, a little open | 323.5 | 1.00 | 0.40 | probably the 0.3 key, value not read |
| neutral 0.7 | 322.4 | 0.57 | 0.67 | egg, narrow top |
| neutral 1.0 | 320.9 | 0.97 | 0.62 | wide, thin upper teeth |
| happy closed | 325-327 | 1.00 | 0.18 | corners 0.15 above the centre |
| happy, a little open | 327.6 | 1.00 | 0.24 | both rows of teeth, closed grin |
| happy 1.0 | 329.5 | 0.97 | 0.65 | corners rise a further 0.025 |
| sad closed | 332.5 | 0.99 | 0.11 | centre 0.075 above the corners |
| sad, about half open | 334.0 | 0.95 | 0.33 | lower lip dips up in the middle, no teeth |
| sad 1.0 | 336.0 | 1.01 | 0.31 | clenched teeth, square corners |

- So opening is not one shape growing: it goes wide slit -> narrow egg -> wide. Width falls to 0.57 and comes back.
- Lip line about 0.033 thick = about 0.5 % of face width, and hardly changes while stretched.

## Mouth corners
- Neutral -> smile: corners go UP only 0.03-0.036, the centre of the line goes DOWN 0.07-0.076 (324.5 -> 324.6 s and 2.4 -> 2.6 s). About two thirds of the smile is the centre dropping.
- Sad: corners nearly stay (up 0.01), the centre rises 0.12.
- Opening pulls sad corners down 0.03-0.04; happy corners first drop 0.03 while the grin opens, then rise 0.05 at full open.
- Corners are small rounded blobs that stay visible in every shape.

## Tongue
- One flat bright shape with a round top, sitting on the lower lip. 19 % of the inside area at a small opening, 23-26 % when open (323.5 / 320.9 / 322.4 / 329.5 s).
- Height: 34 % of the mouth in the egg shape, 40 % at full open, a thin strip of about 0.045 units in a slit (0.2, 1.6, 2.0 s).
- It moves down with the lower lip and is squashed a little; the teacher calls the movement minimal (360-378 s). No tip, no centre line, no licking.

## Teeth
- Two white bands with no single teeth drawn. The upper band is a thin crescent at full open.
- Grin: the two bands touch, then part. From the first white to a full grin about 0.07 s (2.60 -> 2.67 s).
- Best lesson (396-424 s, `409-424s_teeth_waiting_vs_popping`): in the closed smile the teeth must already wait right behind the line and bend along it. With the upper band parked higher, the mouth opens dark first and the band arrives about 0.1-0.15 s late "like fangs".
- The cavity is squeezed at its sides in the closed keys so that nothing shows (352-368 s).

## Talking pace (0-2.4 s, 1/30 s steps)
- Closed at 0.07 s, slit 0.10, big 0.17, tallest 0.23, wide again 0.33-0.40, slit 0.43. Opening about 0.15 s, closing about 0.20 s.
- Fast part: peaks at 1.13, 1.40, 1.60, 1.87, 2.13 s, so 0.2-0.27 s per beat. The mouth closes fully only at some beats (1.47, 2.20 s); full open to closed takes about 0.07 s.
- Every peak has a different width (0.57-0.97) and height. That variety is what makes it look like speech.
- Smile 2.4 -> 2.6 s: 0.2 s, no overshoot, no ringing.

## Colour (read from pixels at 329.5 s, +-4)
Skin 252/212/180, inside 132/12/44, tongue 244/36/84, teeth nearly white. The line is darker than the inside. All flat: no gradient, no shadow under the lip, no gloss, no wet light.

## Other areas
- Cheeks, chin, jaw: do NOT move with the mouth here, even at full open. Our rig can add this movement. A soft blush lies under the eyes and never changes.
- Expressions: only neutral, happy, sad by the mouth. Eyes and brows stay still (124-133 s), and the change reads weakly for that reason.
- Hair, ears, tail, body, arms, legs, decorations, effects: nothing taught. The teacher's cat mascot is only a small helper figure; its motion was not measured.

## Could not judge
Sound against mouth shapes, side views, physics, lip gloss, tongue out, uneven smirk: none of them are in this clip. The exact open value of the shapes marked "a little" and "half" open.
