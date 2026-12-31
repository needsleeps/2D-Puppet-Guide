> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# tts-8f6rtfs: Live2D Tutorial: How to animate head XYZ parameters

Length 834.0 s (13:55), source 1280x720. A lesson, under 15 minutes, so the whole clip was sampled. Captions (automatic English) and all 13 chapters were read.

## What was looked at
- About 615 different frames captured: whole clip every 2 s (417), 314.0-321.9 s at 10 fps, 368-374.8 s at 5 fps, 1.4-6.1 s at 10 fps, 790-806 s at 2.5 fps.
- About 35 of the 10 fps frames (parts of 314-317 s and 321 s) were only measured by script, not viewed one by one.
- Sizes: outline found by colour flood fill inside the page, in 1280x720 pixels. Reading error about 1-2 px (0.5 % of face width). Everything on the 0-92 s sheet is small (about 194 px per frame), so fine detail there was not judged.
- All motion of the demo head is the teacher dragging sliders. Its seconds, overshoot and delay are NOT acting data.

## The model shown
Bald chibi-like head with skin gradient, blush, outline, human ears, pink turtleneck, no eyes, mouth or hair. The finished face (1 eye, no hair) is only seen at 8-10 s. So hair, tail, tongue, teeth, mouth corners and expressions of this model CANNOT be learnt here.

## Build order in the lesson
| Time | Step |
|---|---|
| 0:17-1:15 | One warp around the face; conversion divisions raised to 8 for finer bending |
| 1:15-3:40 | Angle X: 3 keys. Move the whole warp a little, then points, then brushes. Only ONE side is made by hand |
| 2:24-3:19 | Brush selection (painted weight, soft falloff), deformation brush. Used to push the near-outline cheek out |
| 3:41-4:04 | Reflect motion, horizontal: makes the other side |
| 4:12 | Ear has its own warp and own keys |
| 4:25-5:16 | Angle Y: 3 keys, ear slightly rotated and moved separately |
| 5:21-6:16 | Link X and Y, select all, Synthesize corners |
| 6:19-8:02 | Copy ear, delete the pasted rotation deformer, reflect. Rename it. The mirrored ear needs hand correction at the sides |
| 8:11-10:46 | Tree: rotation (head Z) > warp (face Z) > ear R, face, ear L warps. Pivot placed on the CHIN, not head centre |
| 10:53-11:34 | Angle Z: plus/minus 10 degrees only; teacher warns that more makes a squishy neck |
| 11:38-13:27 | Tests all three together, finds the head detached at the top corners, repairs the corners by hand, then shifts the pivot opposite to the tilt |

## Head turn, measured
Centre face: 257 wide x 302 high (zoom 37.5 %). Shares are of face width (W) or head height (H).

| Pose | Outline shift | Chin tip shift | Width | Top | Chin |
|---|---|---|---|---|---|
| X full right (334 s, 384 s) | +33 px = 13 % W | +49 px = 19 % W | 254 (-1 %) | 0 | 0 |
| X full left (318 s) | -31 px = 12 % W | -49 px = 19 % W | 256 | 0 | 0 |
| Y up (316 s) | 0 | 0 | 257 | -7 px = 2 % H | -14 px = 5 % H |
| Y down (314 s) | 0 | 0 | 257 | +20 px = 7 % H | +16 px = 5 % H |
| Corner right-up (370 s) | +33 | +48 | 255 | -8 | -15 |
| Corner right-down (372 s) | +33 | +48 | 252 | +20 | +16 |

- The face does not get narrower. The turn reads because the parts move by different amounts: ear 11 %, outline 13 %, blush 17 %, chin tip 19 % of W.
- Head height falls only 1-2 % when looking up or down (302 to 295 / 298).
- Far side outline becomes nearly straight at the temple and then swells at the cheek; near side stays a round curve. Chin tip becomes an off-centre point, so the jaw is one long slope and one short one (320 s, 384 s).
- 10 fps strip 317.7-318.8 s: chin goes 990, 980, 975 ... 1017, 1032, 1043, 1057, 1061, 1064. Outline and chin stay in proportion the whole way, no jump at the centre.

## Neck (visible length)
Final zoom 28.5 %: face 194 x 228, neck 59 px wide = 30 % of W. "Visible neck" = lowest chin point to the line where the shoulder starts.

| Pose | Visible neck | Share of head height |
|---|---|---|
| Centre (728 s, 746 s) | 20 px | 9 % |
| Up-right corner before final repair (724 s) and after the first (744 s) | 32 px | 14 % |
| Up-right corner after the second repair (768 s) | 29 px | 13 % |
| Down-right (722 s) | about 8 px to the same shoulder line | about 4 % |

- Looking up into a corner lengthens the visible neck about 1.5 times, even on this head whose chin rises only 11 px. The neck itself does not move at all in this lesson.
- On the side away from the turn the chin slides 19 % off, the neck is bared, and at 724 s even the top rim of the neck shows next to the jaw. The teacher names this fault himself (captions 11:57 "displaced", 12:48 "void").
- His repair: lower the head in the up corners (chin 432 to 435 px, about 1 % H) and shift the pivot. It is reduced, not cured: 768 s and 784 s still show a tall neck block.
- The shadow under the chin stays fixed on the turtleneck and does not follow the jaw. At 724 s it is a flat dark red block, which makes the neck look longer.

## Tilt Z
- Plus/minus 10 degrees about the chin. Chin height moves 0-1 px in the final version (790, 792, 798 s), so the neck stays covered.
- Pivot offset against the tilt, read from the enlarged picture: only about 1-2 px, under 1 % W.
- Tilt plus full X plus down (808 s): the jaw covers the shoulder on one side and bares the neck on the other. Looks right because the neck is hidden on the low side.

## Ears (human ears; side of head)
- Inside of the ear 27 x 63 px = 10 % W x 21 % H; stands out about 23 px (9 % W).
- Turn away: near ear moves +28 px while the outline moves +33, so it sticks out more (27 to 37 px, 14 % W).
- Far ear is completely covered by the face at full turn (318, 480 s). Face drawn over both ears.
- Look down: ear rises 3-4 px while the blush falls 25 px. Look up: ear almost still (+1 px) while the blush rises 10 px. Counter motion like this sells the nod.
- Mirrored ear was off at the sides and had to be nudged by hand (458-484 s).

## Cheeks and blush
- Two soft ovals, no hard edge, centres 50 % W apart, 75 % down the head.
- X: +44 / -43 px = 17 % W, 1.3 times the outline. Far blush area shrinks 11-12 %, near one grows about 9 %.
- Y down: +25 px = 8 % H. Y up: -10 px = 3 % H. Down travel 2.5 times the up travel.
- Cheek swelling (168-212 s): first try 170 s is far too large and rubbery; the kept form at 212-220 s is a slight bulge low on the far side.

## Skin, shade, texture (video colours, compressed)
- Vertical gradient: hairline #fcaf9b, upper forehead #fbb7a0, middle #f8caa9, lower face #fbd0ae, chin #fdd2b0. Redness at the top would sit under the fringe.
- Blush #fbbba2 on #fbd0ae: low contrast, warm, not pink.
- Outline is dark red, not black, and opens at the crown where hair would cover.
- No texture, no highlight on the skin.

## Mascot at 1-7 s (teacher's avatar, small cat-fox mask)
- Blink 1.5-2.2 s: closing 0.1-0.2 s, shut about 0.3 s, open again by 2.2 s, about 0.6 s in all. Blink 5.3-5.6 s: about 0.3 s in all.
- Eyes and mouth are glowing yellow shapes on black. Half-closed eyes turn into sharp angled slits (2.0, 5.4 s).
- Mouth switches between flat, small fanged w and small round open. No tongue.
- Ears are large (tips well above the mask), pink inside with white fluff edge and dark tufts. No separate ear twitch seen at 10 fps.
- Decorations: double red rope loops at both sides, gold rope collar, paper streamers, script banner. Rope loops shift slightly with the body; travel not measured.
- 2.9-3.4 s: the figure rises into frame. Could not tell if it is physics or an editing move.

## Not in this clip
Hair, hair physics, tail, tongue, teeth, mouth corners, arms, legs, body bounce, poses, acted expressions, special effects.
