> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# O9D5is1aA0U - "#live2d Complex eyes rigging..."

https://www.youtube.com/watch?v=O9D5is1aA0U
Length 100.16 s, 1440x1080. Screen recording inside the Live2D editor: one eye, a brow and a strip of blue hair, with the parameter list at the left. The rigger drags sliders by hand.

## How it was watched
- 2351 frames captured during slow playback (0 - 97.63 s, about 24 per second of clip). An earlier faster pass also covered to 99.27 s. The last 0.9 s was not seen.
- About 780 tiles looked at on contact sheets, repeats included (estimate: about 650 different frames). The other captured frames were only used by the lid tracker or not looked at.
- The recording itself mostly changes every 2nd frame, so times are good to about +-0.05 s.
- Lid and lash numbers: dark-pixel tracking at two columns (x 560, x 700) and the highest dark pixel in x 780-940. Sizes marked ~ are read by eye from enlarged frames.
- Units: EO = eye opening width, inner corner to end of the white, ~545 px. Face width is never visible, so nothing can be given as share of face.

## Order of the clip
| s | what |
|---|---|
| 0-7 | scrolling the parameter list, eye at rest |
| 7.3-12 | blink slider, normal close, two open/close rounds with physics |
| 14-18.5 | second slider: smile type close (lower lid rises) |
| 19-25 | half closes and quick re-opens |
| 25.6-32 | gaze all round |
| 32.5-41 | brow down / up, pupil and iris small / big |
| 41.6-45 | EyeballScall 1 and 2 (iris squash) |
| 46-48 | EyeFrame 1/2 (lid frame bounce) |
| 49.5-52.5 | Eye HL 1 and 2 (small white flower highlight) |
| 52.9-54.6 | Lashes 1 and 2 |
| 55-63 | Main Flower 1, 2, 3 (large pink flower in the iris) |
| 63-79 | ANIMATIONS group: Eye Flowers, Eye Smol Sparkle 1/2, Eye Flowers Move |
| 80-99 | Eye Wave Deform, Rotation, Wave 1/2/3 with opacity; deformer grid visible |

The slider-to-time match from 41 to 63 s is read from the cursor going down the list plus what moved, not checked frame by frame for every slider.

## Eyelid (measured)
Slider is hand dragged, so close and open speeds are the rigger's hand. What follows after opening is physics.

- Travel at the iris: line 556 px open -> 759 px shut = 203 px = 0.37 EO.
- Blink at 9.77 s: shut in ~0.2 s, held ~0.15 s, opens 10.13 -> 10.30 s (~0.17 s).
- Overshoot, line above rest: 526 px at 10.37 s = 30 px = 15 % of travel.
- Then below rest: 572 px at 10.77-10.83 s = 16 px = 8 %.
- Then above rest: 551 px at 11.30 s = 5 px = 2.5 %. Still by ~11.6 s.
- One full swing ~0.93 s; each half swing about 0.3-0.5 of the one before. Total settle ~1.25 s after opening.
- The blink opened at 15.5 s repeats it: 528 at 15.63, 572 at 16.03, 551 at 16.43-16.50.
- Two shut shapes. Normal (10.00): line sags down, lashes point down. Smile (15.30): line arches up, and the shut line sits ~50 px higher (709 against 759 px) = 25 % of travel. In the half smile (17.1) the raised lower lid cuts the bottom of the iris flat.
- When shut the lid is a large painted area, pink at the inner side to blue at the outer, with fine glitter and one pale vertical shine. The crease arch stays visible.
- The outer wing tip also drops as the lid shuts; it is not a fixed point.

## Lashes (measured)
- 3 large spikes on the upper lid plus the outer wing. Each bends as a curve, roots fixed, tips travel most.
- Tip height compared with the lid line under it: rest 92 px above. After opening 120 px (10.60 s), then 65 px (11.17 s), rest by 11.6 s. So +28 / -27 px = about 30 % of spike height each way.
- Tip extreme comes ~0.23 s after the lid peak (up), and the opposite one ~0.8 s after the lid peak.
- At the top the spikes stand nearly vertical and curl; at the low point they lie flat along the lid.
- Separate sliders Lashes 1 and Lashes 2 exist per eye, so two links in the swing (53.1-54.5).
- Lower lashes: small coral triangles, no lash swing seen on them.

## Iris, pupil, highlights
- EyeballScall 1/2 (42-45 s): iris width ~270 -> ~252 px in the enlarged tile (-7 %), pupil width 76 -> 52 (-32 %). Pupil becomes a tall drop. Pupil reacts 4-5 times more than the iris rim.
- The same narrow pupil is seen just after a blink opens (8.60, 10.50), wide again by ~9.1 s and ~11.0 s.
- Each highlight reacts differently: the round cut-out at the rim turns to a tilted oval (44.0), tiny dots slide in from the rim, a 4-point sparkle appears at the other side.
- Eye HL 1 (50-51 s): small flower highlight goes ~42 -> 52 px at one end and ~28 px at the other, turns ~30 degrees by eye, moves about +-12 % of iris width.
- Eye HL 2 (51.3-52.5 s): squash and stretch of the same flower, ~45x28 px flat to ~30x50 px tall.
- After blink opening this flower is late: high and tall at 10.50, low and flat at 10.7-10.9, normal by ~11.1.
- Main Flower 1/2/3 (55-63 s): petals grow or shrink in turn, bottom petal most (57.0, 61.3, 62.2). Small, a few px, reads as breathing.
- Smol sparkles, Eye Flowers (63-79 s): changes very small at rest. No size measured.
- Eye Wave (80-99 s): grid points turn in small circles and the grid scales about +-10 %. The visible change of the painted light is almost nothing in still frames. Its look in normal playback could not be judged.

## Gaze
- Iris centre travel inner to outer (26.40 -> 28.10): ~190 px = 0.35 EO.
- Highlight flower moves less than the pupil when looking outward: gap grows from ~3 to ~12 tile px. Gives depth.
- Looking down (29.93): iris turns clearly darker blue, white haze shrinks to the bottom. Looking up (28.10): paler, haze covers more. So a colour layer is tied to gaze Y.
- Lid follows a little on the downward look.
- The cast shadow of the lid on the white is a separate warm grey band and stays under the lid.

## Brow and linked expression
- Down (33.2): inner end drops ~250 px (~0.45 EO), outer end ~130 px (~0.24 EO). The curve flips from arch to a shallow S. Upper lid lowers with it.
- Up (34.0): inner end +160 px (~0.29 EO), outer end drops slightly. Strong arch, lid opens more.
- Pupil: small pupil state (37.1) iris ~58 tile px wide, large state (34.0) ~78, rest ~72. So -20 % / +8 %.
- Change 34.63 -> 34.97 took ~0.3 s, by hand.

## Shade, skin, texture
- Skin: pale cream, warm pink patch under the inner brow end, stronger coral around the lower lid and outer corner. Edges soft.
- Line colour changes along the lash: near black navy at the middle and wing, dark wine red at the inner corner. Inner faces of the spikes are pink with fine hatching.
- Brow line is dark brown-red, thin, tapered both ends.
- Iris: navy top with hatch strokes, blue middle, white haze, pink bottom rim. Small flower has a cyan and red fringe (chromatic edge).

## Parameter names seen
Per eye, "Eye Physics": EyeballScall1, EyeballScall2, EyeFrame1, EyeFrame2, Eye HL 1, Eye HL 2, Lashes 1, Lashes 2, Main Flower 1, 2, 3 = 11 physics sliders per eye.
Animations: Eye Flowers, Eye Smol Sparkle 1/2, Eye Flowers Move, Eye Wave Deform, Eye Wave Rotation, Eye Wave 1/2/3 each with Opacity. Also listed, not shown working: Heavy Blush Buffer 3-6, Auto Smile Blush, Auto Heavy Blush, Brow Y Buffer, Drowning Tear Move, EyeHeart P1/P2, Eye Ball Crying Rotation, Starry Eyes Anim A1, B1, B2, C1.

## Not in this clip
Hair motion (the strip stays still), ears, tail, mouth, mouth corners, tongue, teeth, cheeks in motion, body, arms, legs, head turn, blush, tears, heart or star eyes. Physics input settings were not shown. Sound was muted.

## Use for our rig
1. After each blink let the lid overshoot 15 %, then -8 %, +2.5 %, period ~0.9 s. For fast repeated blinks lower it, this clip is a demo and shows it strong.
2. Lash tips on their own two-link spring, ~0.23 s behind, +-30 % of spike height.
3. Narrow the pupil ~30 % and the iris ~7 % on opening, and let each highlight have its own spring.
4. Two shut shapes, smile one 25 % of travel higher with the lower lid rising.
5. Darken the iris on looking down, pale haze on looking up.
6. Brow drives the upper lid.
