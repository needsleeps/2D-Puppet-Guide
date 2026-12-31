> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# how to make an outfit toggle ! 【live2d step-by-step guide】

- Video: https://www.youtube.com/watch?v=ZGofky5TYbY - 1803 s, lesson with voice-over (Live2D Cubism 5.0 Pro + VTube Studio)
- Watched: about 1,440 frame views (some frames repeat). One frame every 2 s over the whole clip (0-1802 s), plus about 540 detail views at 1/30 to 1 s steps. Chapters and the full auto-caption track were read.
- Not real-time playback, no sound. Overview cells are only 157 x 88 px, so small menus in them were not read.
- Marks: [M] measured from pixels, [E] estimated by eye on a sheet, [S] said by the author in the captions.
- Measuring frame is 1280 x 720. Source updates only about 2 of every 3 frames in the VTube Studio part, so timing there is +-0.05 s.

## Chapters
0:00 intro / 0:36 design / 1:46 art / 3:03 separation / 5:11 import layers / 7:49 organise / 8:07 "off" toggle / 11:37 layer order / 13:05 "on" toggle / 14:06 use existing warps / 17:27 rigging (17:48-19:24 timelapse) / 21:26 texture atlas / 22:17 export and VTS expression / 24:01 hotkeys, fade / 27:28 outro in the new outfit

## Main lesson: how the outfit swap is built
1. New outfit is drawn in one folder above the finished model, same canvas, so it lines up. Whole new outfit from head to boots: hair buns, headband bow, 2 hair clips, white hair tuft, top, off-shoulder shirt, jacket, apron skirt over a skirt, tights, laced boots. [S, seen 160-310 s]
2. Two parameters, both 0-1: "default off" (old outfit opacity to 0) and "alt outfit on" (new outfit opacity 0 to 1). Kept apart so parts can be mixed. The apron has its own "off" switch; author also suggests hair off, top off. [S 8:33-11:22, seen 1433 s]
3. Made as blend shapes so they do not disturb the other keys of the part. [S 10:29]
4. Author's on-screen note says to make the "on" switch after rigging is done. [S 20:37]
5. New parts go into the warps that already exist: hair tuft into the front-hair warp, bow under the head angle warp, buns under the back-hair angle warp. Only new kinds of object (bag, jacket) need new warps. [S 14:06-17:06]
6. Then each part gets its own correction for up/down and its own physics. [S 16:00, 17:40]
7. Redraw hands when the outfit changes them (nail polish). [S 3:59]
8. Check the old outfit again after rigging the new one. [S 20:05]
9. The bag failed and was dropped: jacket and body angles did not work with the way it was separated. Plan straps and bags before cutting. [S 19:24]

### Swap timing (1534_, 1572_, 1564_ sheets)
| Mode | Setting on screen | Result |
|---|---|---|
| First demo, 1535.1-1535.4 s | not readable for certain | about 0.3 s, apron colour 155,161,178 to top 103,162,182 [M] |
| Slow, 1573.8-1574.7 s | Fade 2 | about 0.9 s visible change, not 2 s; video may be cut or sped up, cause not known [M] |
| Instant, from about 1581 s | Fade 0.01 | changes between two samples 0.5 s apart, no half-clear picture seen |
| Timed | Stop after sec. | goes back by itself |
| Hold | Stop when key is let go | on only while held |

- Fault to avoid: halfway through the slow fade both outfits are half clear, so the pink background shows through the whole body. Chest goes 154,157,178 to 168,183,197 to 146,201,212; red rises above both ends. [M] MiraZ should keep one outfit fully solid while the other fades in, or hide the swap under an effect.
- No pop, spin, sparkle or cloth movement goes with the swap. It is plain opacity.

## Hair
- Default: chin-length side pieces, two thin low pigtails, one braid each side, one big dark crescent lock over the fringe.
- New: two shell-shaped side buns with 2 curled tails each. Bun-to-bun span is about 1.5 x the hair width of the head. [E 1700 s]
- Colour: light 217,208,209 at 10 s [M]; blue-violet at the crown and tips; dark blue outline, not black. Shade is broad soft bands plus a few thin inner lines (116-162 art sheet, 010s).
- Buns are built as separate petals and curls (238 s shows them apart).
- Bun movement in a head tilt, 1691.40-1692.60 s [M]:
  - hair clip (head marker) goes +73 px in 0.27 s, settles back 17 px, then -185 px in 0.53 s
  - left bun outer edge +51 px, right bun outer edge +27 px, peaks within 0.03 s of the head
  - only visible own swing: left edge passes its rest place by about 7 px and returns in about 0.15 s
  - so the buns move almost together with the head. MiraZ needs more delay and overshoot.
- Failure sample 904.6-908.5 s: bow, headband and buns not yet under the head warp stay still while the head moves, a gap opens up to about half a head wide. [E] At 1005 s the same parts are parented and travel with head and tilt.

## Ears and tail
- No cat ears, no tail. Human ears with 2 small studs and a small hoop. The headband bow is the nearest thing to ears: two leaf shapes, about 0.9 x head width across [E 1650 s]. It leans with the head; no separate flop seen.

## Skin, shade, texture (frame 10 s) [M]
| Spot | RGB |
|---|---|
| Face and chin | 246,230,204 |
| Neck in light | 248,231,205 |
| Under-chin shade | 228,188,161 |
| Cheek centre | 240,176,155 to 245,178,159 |
| Cheek fade | 248,209,184 |
| Nose highlight | 254,247,229 |
| Below lower lip | 251,210,188 |
| Jaw line, darkest | 159,108,95 |
- Jaw is not one line: skin, then a rose rim (about 240,192,178), then brown line, then neck shade, all in about 16 px. Gives warmth and thickness.
- Under-chin shade is one hard-edged curved shape. It slides sideways with the head (027s and first mouth pass).
- Body skin lines are red-brown, clothes and hair lines are navy. White jacket uses brown-red lines and pink-beige shade.
- Cloth: visible brush patches on the bow and top; the top runs light aqua to deep teal downwards. Tights run warm brown, lighter at the shin and knee centre.

## Cheeks
- Large soft blush from the lower lid to near mouth height, full width of each cheek.
- 5-6 thin vertical strokes of uneven length on each cheek, warm red, low contrast.
- No cheek lift or change of blush seen when she smiles.

## Mouth
Sizes as share of face width, face about 230 px wide at 27 s and 669 px at 10 s [M/E]
| Shape | Width | Height |
|---|---|---|
| Closed, wavy cat line | about 15 % | line only |
| Wide smile open 27.70 s | about 16 % | about 9 % |
| Smile, close-up 10 s | 16 % | 8.5 % |
| Round 28.07 s | about 9 % | about 9 % |
| Small talk shape 27.50 s | about 14 % | about 4 % |
- Opening 27.60-27.70 s: height about doubles in 0.10 s. Closing 28.27-28.33 s: open to line in about 0.07 s. The shape differs in nearly every 1/30 s frame while talking.
- Corners: in the smile they go up and out and end in a small dark wedge; in the round shape they move inward by about 40 %. Closed line has thicker dark ends and a lighter middle.
- Teeth: upper white band follows the upper lip and has 2 small fangs, seen only in wide shapes. A thin blue-white lower rim shows in the 10 s smile.
- Tongue: one lighter pink hump (236,176,174) on a darker red-pink mouth, about the lower third to half. It is cut by the mouth shape. No own movement or tongue-out seen.
- Lip: soft peach patch under the lower lip and a tiny shadow dash below it. Both stay when the mouth closes.

## Eyes and expressions
- Very thick blue upper lash with a zigzag lower edge, spiky lower lashes, red-orange lid shade, thin red lid crease, 4-point star plus diamond highlight.
- Blink 12.50-12.73 s [E at 1/30 s]: open to nearly shut in one frame (0.03 s), shut about 0.07-0.10 s, opens in about 0.10-0.13 s. Total about 0.23 s. Fast shut, slower opening. When shut, the lash drops and becomes a flat band and the crease stays visible above.
- Mouth keeps talking through the blink.
- Otherwise a soft talking face. No anger, tears, wink or other set expression shown.

## Body, arms, legs (1005_, 1634_ sheets)
- Upper body leans with the head; feet stay fixed. Knees and hips give a little on the crouch near 1636.4 s and 1637.4 s.
- Whole head and chest drop then come back within about 0.4 s. [E at 0.2 s steps]
- Arms stay out at the sides and hands swing up and down with the lean. No gesture or pose change.
- Jacket sides move with the arms. Separate cloth delay could not be judged at 0.2 s steps.

## Decorations and effects
- 2 crossed red hair clips, small striped spring clip, white hair tuft, heart necklace, small cut-out triangle at the shirt neck, lace-up boots.
- Small accents of one strong colour (red) on a blue-grey character read well even at thumbnail size.
- Effects: none on the model. Titles, clouds and checker are video design.

## Could not judge
- Sound to mouth match. Lock value for the first fade. True cause of the 0.9 s result at "Fade 2".
- Physics numbers: panels were visible but too small to read.
- Timelapse 1068-1164 s is speeded up, so movement times there mean nothing.
- Last row of 012s_talk and 026s_talk is cut at the mouth; last rows of 904s and 1005s are cut or off-screen.
- Four seeks between 160 and 318 s timed out, so up to 4 cells there may show a neighbouring frame.

## Files
Names start with the time in seconds. Overview sheets for 480-958 s and 1120-1438 s were looked at but not saved. An advert had covered 1114-1118 s in the 960-1118 s sheet; those seconds were taken again in 1108-1119s_rig_top_warps.jpg.
