> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# cfDU2YAIORc - Live2D Showcase 아호

URL https://www.youtube.com/watch?v=cfDU2YAIORc
Length 120.06 s, viewed at 1280x720, 30 fps. Watched muted, 2026-12-30. No transcript button.

## How it was looked at
- Whole clip at 1 s steps (0.1-119.1). 14.6-24.8, 42-51, 51.6-62 and 2-12 again at 0.26-0.3 s, 24.5-42 at 0.5 s, 62-76 at 0.4 s, 76.6-84.6 at 0.22 s, 84.4-88.9 at 0.15 s, 88.6-109 at 0.25-0.35 s. 109-120 is a fade and end text.
- Steps of 1/30-1/10 s: 5.0-6.4 ear, 7.9-9.6 bow, 14.7-17.3 turn, 19-21.5 mouth, 21.9-24.7 chest, 26.6-27.8 tilt laugh, 44.4-46.6 ears, 48.6-50.8 swing, 56.2-58.5 lean, 77.4-80.5 mouth and nod, 90.5-92.2 mouth and blink.
- Points followed by image matching. fw = face width, about 200 px in the bust layout (14-50 s), about 250 px at 77-80 s, by eye +-5 %.
- Numbers from grey boxes on the tracked sheets are lost points and are not used. The heart, bodice point (vee) and shoulder frill at 22.6-24.7 s held (match 0.57 or better).
- Input motion and Live2D physics cannot be separated from a picture. Time +-0.03 s.

## Clip map
0-13 faces close | 14-51 bust plus small full body, maid | 52-61 hood coat, tail, sleeve up | 62-76 arm poses, desk, coat | 77-88 expressions: blush+heart eyes, dark face, glare, gag eyes | 89-97 coat, mask, glasses | 98-109 hood and face marks | 109-120 end text

## CHEST - the main lesson: it is a turning volume, not a jelly
### Up and down (22.63-24.6 s)
| part | top y | low y (23.45) | travel | gain | lag |
|---|---|---|---|---|---|
| shoulder frill | 414 | 476 | 62 px = 0.31 fw | 1.00 | 0 |
| heart window | 547 | 630 | 83 px = 0.42 fw | 1.34 | 0 to -0.02 s |
| bodice point | 612 | 691 | 79 px | 1.27 | -0.03 s |
| cat brooch | 497 | 573 | 76 px | 1.23 | -0.01 s |
- The chest is NOT late. It moves 1.25-1.35 times as far as the shoulder at the same time. (Correlation 0.96-0.98; whole-window gain from the correlation is 1.35-1.49.)
- After the low it rises 48 px in 0.55 s, then settles 6 px (12 %) and stops. One small settle, no wobble.
- Heart to bodice point stays 61-65 px: the chest itself hardly squashes. The gap shoulder to heart changes 133 -> 154 px (+16 %): the cloth between collar and chest is what stretches.
### Turn (16.00 -> 16.37 s), read from 016s_chest_turn_three_big
| part | moves left |
|---|---|
| strap tops on the shoulders, both | about 4 px |
| collar zip | about 61 px |
| brooch | about 41 px |
| straps at heart height | about 56-59 px |
| heart window bottom | 96 px = 0.48 fw (tracked) |
| bodice point, lower belt buckle | 97-106 px (tracked 106) |
- Shoulders nearly stand still, the front of the chest slides across. Centre line to near strap : centre line to far strap goes from about 127:73 to 90:113 px.
- Straps are straight at one end of the turn and bow outward round the chest at the other. The far strap gets thin.
- The turn is done in 0.33 s, then the chest comes back 392 -> 415 px in 0.33 s and creeps to 428. This may be head input; it is about 25-35 % of the turn.
- Zip centre line bends: collar part and chest part have different slopes (16.00).
- Shade on the chest is almost only: soft fold strokes, a small skin-pink spot in the heart window, dark bodice. No strong round shadow.
### Charm on the collar zip
Hangs straight 16.00-16.20, tilts about 25-30 degrees at 16.33-16.40, back at 16.55, tilts the other way a little at 16.67-16.73. So half swing about 0.3 s, small second swing. THIS and the frills carry the "loose" feeling, not the chest.

## SKIN
| place | hex |
|---|---|
| face light (forehead, chin) | #fefdf6 |
| face beside the nose | #fffbf5 |
| toward cheek edge | #fff4ef |
| blush normal | #ffe7e4 core, #fff0ed fade |
| blush strong (77 s) | #fccac5 core, nose bridge #ffe9e3 |
| neck under the chin | #ecccca, edge #ecc8c7 |
| inner ear skin | #eed0d1 |
| glow under the lower lip | #f8e9e2 |
- Face light is warm ivory, shade is PINK, never grey or brown. Neck is one flat pink block with a slightly lilac left side.
- Blush is a soft cloud plus 9-12 thin slanted hatch lines in the same pink. Lines stay visible through all states.
- Thin pale pink rim runs inside the jaw line (78.2 big sheet).
- Hair over skin is slightly see-through; hair roots and gaps carry pink #ecd6d5, so white hair is not grey.
- Dark face mode (11 s): whole face and neck multiplied grey-green, blush and red eyeliner keep colour. Shadow band over the eyes (82.4-85 s): edge follows the fringe and lies on the nose.

## MOUTH, TONGUE, TEETH
- Closed: small cat line "^" or "w", about 0.10-0.13 fw.
- Laugh (78.0-78.3): 50 px wide x 45 px high = 0.20 x 0.18 fw. Upper lip is a soft peak, corners sharp, bottom round U.
- Opening 77.67 -> 78.17 = 0.5 s in steps: smile slit 0.1 s, half open 0.2 s, full. Closing 78.33 -> 78.53 = 0.2 s. The corners stay wide while it shuts, height goes first.
- Colours: cavity #e96671, tongue #fd9c9d, teeth #fffef7. No dark hole anywhere. The cavity to tongue edge is one thin soft line, a little raised in the middle.
- Tongue fills the lower 40-45 % and is cut by the lower lip line; when the mouth is small it still shows. In "o" (79.93) 30 x 40 px: teeth 9, cavity 10, tongue 21 px.
- Teeth: one white cap under the peak, small fang dots at the corners (78 s).
- Lip line dark brown, thicker at corners, with pale pink glow outside the lower edge.
- Tongue tip out was not seen.

## EYES
- Blink: open 91.07, closed 91.13-91.27, half 91.33, open 91.40.
- Expression change is hidden in a blink plus head dip: 77.43 normal -> 77.53-77.63 closed -> 77.67 heart eyes and strong blush.
- Pupil highlight diamond stays up; yellow lower iris; red corner make-up shows as a broad wedge when closed.

## EARS
- One ear alone (5.33-5.73): down in 0.40 s, hold until about 5.97, starts up again slowly. Other ear does not move.
- Both (44.67-45.03): 0.35 s down, held 1.0 s with tiny drift, up 46.07-46.43. The lid closes in the same 0.1 s as the start.
- When it goes flat the outline turns: tip swings outwards and down, back of ear becomes the visible face, inner pink becomes a thin wedge.
- Visible parts in each ear: back/outer shell, pink inner, big white fur tuft with 5-7 points, small tuft over the headband. Tuft stands in front of the pink and shifts against it.

## HAIR (counted by eye at 77.1 and 79.8 s)
- Fringe about 7 separate strands with gaps, 2 thin long strands in front of each eye side, 2-3 side locks each side with curled tips, inner grey back hair, black under layer with red edge, side bun with about 4 loose strands, ahoge.
- Up/down: ribbon tail and bun follow the head with 0-0.03 s lag; ribbon knot-to-tip distance grows about 10 px of 75 in the fast rise. No loose floating.
- Ahoge bends down when the head goes up and flips up after. Not measured.
- Pins (cat, X, bars) stay fixed to their own strand and shear with it.

## FULL BODY
- No step. Shoes stay on the same place all the time. Hips slide, one knee bends in, calf leans (56.77-57.3), the shoulder line tilts. White loose leg warmers hide the knee and ankle joint.
- Tail is large and goes left/right behind the legs, or up behind the back (54.6-57.6).
- Big puffy sleeves hide elbow and wrist in every arm pose (58-72 s). Arm poses change under a blur wipe, not in view.

## CLOTH
- Hood: outer shell, dark pink lining, own ears, front edge over the fringe. Lining gives the face a dark frame.
- Coat fades in over the maid dress (89.3 s half see-through) while the head swings down.
- Skirt, apron, crossed belts, shoulder frills in 3 steps: frills keep shape, small shear only.

## What to copy, in order
1. Chest = depth gain (1.3 vertical, sideways parallax against shoulders fixed), spring added on top at 10-15 %.
2. A pendulum charm at the collar with half swing 0.3 s.
3. Skin shade in pink with four steps, blush cloud + hatch, pink rim in the jaw.
4. Light cavity, big pale tongue, lip glow.
5. Single-ear acting and fur tuft as its own part.

## Not judged
Sound, tongue out, walking, sleeve physics numbers, ahoge and tail timing, side hair-tip lag (points were lost). Hidden by blur cuts: 13.1, 21.6-21.8, 28, 32, 40, 48, 51.1, 54, 57.9, 61.8, 64.8, 68.8, 73.2, 74.4, 76.1.
