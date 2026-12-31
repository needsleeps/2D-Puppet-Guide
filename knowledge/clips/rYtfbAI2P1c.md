> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# rYtfbAI2P1c - making a vtuber model from scratch: character design, art and separation

- Length 600.0 s. A lesson (10 min), 1080p, English auto-captions read in full. Chapters: 0:00 intro, 1:10 designing, 3:07 sketch and art, 5:45 separation guide, 7:02 Live2D notes, 8:30 layer organisation, 9:23 outro.
- Looked at: about 500 sheet cells. Whole clip at 1 frame per 2 s (300 cells), the rest closer: part cards enlarged, head turn 464.8-473.9 at 10 fps, 27-34 s at 4 fps, 90-104.5 s and 482-495.5 s at 2 fps, 122-127 s at 4 fps.
- It is mostly still cards and clip art. The only rig motion worth measuring is the head turn of the author's older horned model at 461-474 s. No mouth, ear, tail or body motion is shown.
- Time labels: files marked `verified-times` and 027-034, 090-104, 122-127, 482-495 carry the real media time of each frame. In the other sheets the browser could lag, so labels there may be off by a frame or more. Red "none" cells are frames the browser did not deliver, not cuts.
- Two overview sheets (0-58 s, 360-418 s) and 540-598 s were looked at but not kept. The useful cards from them are kept one by one.
- fw = face width at cheek level, front view. Sizes read by eye, about +-10 %. Colours are 6x6 px averages from the video frame.

## Neck (visible length by angle)
Files: `463-474 s headturn keyposes neck`, `463-466s_neck_front-vs-right.png`, `470-474s_neck_left-vs-right.png`, `401s_neck-shadow-layers.png`

| | Front 463 | Turned right 466.5 | Turned left 470 |
|---|---|---|---|
| Chin to collar top | 0.14 fw | ~0.13 fw | ~0.13 fw |
| Chin sideways from neck centre | 0 | ~0.38 fw | ~0.35 fw |
| Neck width | 0.32 fw | 0.35 fw | 0.35 fw |
| Visible neck on the near side, jaw to collar | ~0.2 fw | ~0.41 fw | ~0.4 fw |

- So the neck does get visibly longer on the near side in a turn, about double, even in a good rig. It does not read as long because: (1) the chin does not rise, it stays ~0.13 fw above the collar; (2) that whole near side is filled with the head's cast shadow, only a small lit triangle is left at the far lower corner; (3) a spiked choker cuts the length; (4) back hair closes the outline behind it.
- Neck base and choker stay still while the chin travels. The shadow edge is a diagonal that follows the jaw.
- Layers in the guide (401 s): neck, plus a separate "shadow" clipped to it, Multiply 51 %. The shadow piece is wider than the neck (about 1.5x), so it can slide with the head without running out. A second shadow piece sits on the collarbones.
- Shadow colour #c29888 on skin #e5d0b9: about 15 % darker in red, 27 % in green and blue, so it turns warmer, not grey.

## Head turn, older model (461-474 s)
Files: `461-474 s headturn 2fps` and the three `verified-times` sheets
- Moved by hand with a slider, so the timing is not acting. Right extreme reached ~465.9, held to ~467.0, near front ~467.4-468.2, left extreme ~469.6-470.5, right again from ~472.4. Side to side takes ~2.5 s.
- At the right extreme: nose highlight moves ~0.41 fw, mouth ~0.37 fw, chin ~0.38 fw. Far iris narrows to ~0.55 of its front width, near iris hardly changes.
- Far ear disappears behind the hair; near ear opens and moves in towards the face. The near bun swings out from behind the head and becomes fully visible, the far one hides.
- A back-of-head hair mass appears on the near side. This is what makes the turn look round.
- Horns shift with the skull but less than the face. Shine streaks on the dark hair slide with the crown.
- Hanging anchor earring stays vertical while its chain changes curve. I saw no clear swing or overshoot at 10 fps.

## Hair
Files: `370-386s_parts_...fronthair.jpg`, `391-416s_parts_midhair...jpg`, `482-495 s hidden-backhair-piece`, `090-104 s hairstyles-tried 2fps`
- Front hair is painted in false colours to show the cut: about 14-16 pieces. One centre lock between the eyes, one thin curl crossing it, a dark root cap across the crown, a pair of inner side locks, a pair of long face-framing locks, a pair of outer locks, soft under-pieces, and several single thin strands (0.02-0.04 fw wide).
- Every piece runs up to the root and tapers to a point. Long locks end in 2-3 tips of different length.
- Mid hair: a complete ball of hair, drawn all round though the front view hides most of it, with braids and small flicks as separate pieces. Pigtail: 4 pieces each (big back mass, second mass, two thin loose curls that cross).
- 485-489 s: the hidden back piece of the older model is pulled out to the side. It is a full oval ~1.5 fw wide with a centre parting and curved strands. Spoken advice: hair kept in one back layer will struggle at side angles, and hidden art needs a lot of extra room.
- Hairstyles tried on one head in 13 s: short, cat-ear-like tufts, buns, long side tails, bob, loop pigtails. All kept as toggles.
- Colouring: light silver-grey base, dark navy only at tips, underside and roots, a pale blue band across the crown. Seen in the picture, not sampled.

## Mouth, corners, tongue, teeth
File: `351-366 s parts eye-mouth-tongue-teeth`
- Lips (7 layers): top lip line, top lip skin, bottom lip line, lip shine, lip line (short stroke under the lip), lipstick, bottom lip skin. The skin patches above and below hide the open mouth, so closing the mouth only moves lids over it.
- The lip lines are thickest at the corners: small dark round ends, thin in the middle. Lipstick #ef9b84 is a soft gradient that fades down into skin #e5d0b9, with two tiny white dots off-centre.
- Inside (5 layers, clipped to the cavity): top teeth, bottom teeth, tongue, back teeth, mouth. Back teeth are a U-shaped row behind the tongue. Cavity #a84b67, tongue #e68f91 with a darker edge #df878a, teeth #e6e8ea (cool, not white).
- In the assembled mouth: top teeth ~20 % of the opening height with a curved lower edge, tongue ~25 % at the bottom, bottom teeth mostly show only as slivers at the corners.
- Extras (3 layers): a left and a right cheek puff, and "tongue out". The tongue is a separate piece ~0.55 of the mouth-group width, rounded tip, dark outline, a paler lower rim, small white highlight upper right. The puffs are skin patches with a red-brown edge on the mouth side only; the edge fades out above and below.
- The older model has small fangs at both corners of a W-shaped closed mouth, a good cheap detail.
- No mouth movement is shown.

## Eyes
- 10 layers per eye: top lash, single lashes, side lash, bottom lash, pupil sparkle, iris, shadow, whites, top lid, bottom lid.
- Iris #748da3 at the top to #c1dee5 at the bottom. White is grey #d7d9d9, with a soft blue-grey shadow #b0b8bf under the lash. Coloured lid rims #ee9686 above and below.
- A large four-point star instead of a round highlight. Three or four single lashes stick out past the main lash.

## Face, cheeks, skin
- 6 layers: face line, face shadow (Multiply, a ring round the edge), hair shadow (Multiply 50 %), blush marks, blush, face skin.
- Hair shadow covers the forehead down to about the cheeks and has the fringe's own outline cut into it. On skin it gives #c39989, the same tone as the neck shadow, so the shading matches.
- Blush #f8a588 is wide and soft, with short diagonal hatch marks on top as another layer. It runs under the eyes and lightly across the nose.
- Nose: highlight, one small red-brown dot, soft shadow on one side. No line.

## Ears, tail
- Human ear: ear, top ring, stud, lower ring. One ring is in front of the ear and one behind. The outer side of the ear fades to nothing where it meets the head, so there is no seam. Redder at top and lobe.
- No cat ears and no tail in the clip.

## Arms, legs, clothes, decorations
Files: `391-416s_parts_...`, `411-429 s parts clothes-leg-invertmask`
- Arm: upper arm, forearm, palm with thumb, three finger pieces. Leg: thigh, calf, foot. Joint ends are rounded and overlap; the lower piece has a painted shadow at the top where the upper one covers it. Outline is dark red, not black.
- Overalls: 13 layers (buckles, flaps, pocket, straps, belt, top, top+, hips, legs). Shirt: 6 (shadow, top, armpit pieces, sleeves). Inside of sleeve and trouser openings is drawn too.
- Necklace: chain and pendant are separate. Bracelet: front half and back half, so the arm passes through it.
- Wings 27-34 s: small bat wings behind the shoulders, about 0.75 fw each. No flap seen at 4 fps.

## Expressions, effects, movement
- The chibi (122-141 s, 176-185, 298-300, 336-347) swaps eyes shut to eyes open in one step between 124.43 and 124.70. Hair, mouth and body do not move.
- Inverted mask (426-433 s): with "Invert Mask" on, a piece shows only outside the wing; off, only inside. The author recommends the same trick to hide the chin when a model looks up.
- Live2D of that version only has Normal, Additive and Multiply, so shading should be painted with those in mind. Does not limit a WebGL rig.

## Working advice worth keeping
- Canvas 4000 x 6000 px, 300 dpi, symmetry ruler exactly in the middle; do not move or crop afterwards.
- Draw the full body first, then the face, then clothes. Keep the sketch layer for later outfits.
- Name left and right from the model's own side. More separate pieces make a better rig, up to what you can manage.

## Could not judge
- Hair physics, ear and tail motion, mouth or tongue movement, breathing, body bounce, walking: not in the clip.
- Overshoot and delay in the head turn: slider-driven, and frames 467.3-468.1, 470.7, 470.9-471.3 and 473.8-474.3 were not all delivered.
- Exact piece count of the front hair: pairs partly overlap in the card.
