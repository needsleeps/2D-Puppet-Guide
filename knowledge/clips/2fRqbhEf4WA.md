> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 2fRqbhEf4WA - Live2D tutorial: How to Make Texture Atlas and Clipping Masks

Channel: Inkugaki VT. Length: 13:21 (listed 801 s, player reports 800.2 s). Source 1280x720. Watched 2026-12-29 in the browser, nothing downloaded.

Frames looked at: about 580. Whole clip at 1 frame per 2 s (400 frames, last one black), 96 frames of the presenter's cat puppet at 15 fps, 64 cropped lesson frames, 12 blink frames at 30 fps, 10 large crops. Another 80 frames (0.44-2.07 s and 788.2-789.2 s) were only measured by pixel tracking, not looked at one by one. All automatic captions were read. Sheets are stored at 1568x733, so 2 s overview frames are small; use the "large" files for detail.

What kind of clip it is: a screen-recorded lesson on mesh, atlas and clipping. The lesson character is a STILL drawing; she is never animated. The only moving puppet is the presenter's masked cat (intro 0-10 s, small corner view during the lesson, outro 781-797 s). Do not use this clip for hair physics, body or tail.

Measuring: "face width" for the lesson girl is her face at the widest point. For the cat, "head width" is the white hood, about 360 px of 1280 (read by eye, +-15 px).

## Chapters
| time | content |
|---|---|
| 0:10 | import PSD, preview quality |
| 1:14 | parts, parameters, inspector, deformer tabs |
| 3:45 | automatic mesh |
| 4:57 | texture atlas |
| 7:30 | parts that vanish or are cut, and how to repair the mesh |
| 11:42 | clipping: eye shadow, iris, teeth, tongue |

## Clipping (the useful part)
- Eye shadow (716-738 s, 716-738s_eyeshadow-clip-large): unclipped, the pale shadow sheet sticks out past the white all round the upper lid and at the outer corner, up to about 10 % of eye width. Clipped to the white (from 736 s) only the grey-green band under the lid remains. The painted sheet is deliberately much bigger than the eye, so it has no edge problem when the lid moves.
- Iris (738-747 s, 738-747s_iris-clip_2fps): unclipped at 740.5-741 s the dragged iris lies on the cheek and over the lash corner. Clipped (744.5-746 s) it is cut cleanly by the white at the bottom, left and lower left, and the lash stays above it. He tests by dragging the iris far past every edge. Good acceptance test.
- Mouth (749-768 s, 750-772s_mouth-clip-large): lips hidden, mouth hole is the mask, teeth and tongue are both clipped to it. Teeth done at about 765 s, tongue at about 766 s.
- Order used: mask = white of the eye for shadow and iris; mask = mouth hole for teeth and tongue.
- 768 s a red notice appears about no part with a matching ID. A mistyped mask name fails with only a small notice; our build should fail loudly.

## Mesh and atlas
- Auto mesh skips small and thin parts: brow half missing, nose, nose light, one lash, lid crease and bottom eye line invisible (462-696s_missing-parts-fix). Brow at 462-482 s shows only its thick inner part, about half its length; after a hand mesh (515 s) the full thin tail returns.
- Hand mesh for a brow (528 s): a row of points just outside the upper edge and one just outside the lower edge, following the curve.
- Too large a mesh picks up neighbours in the atlas: nose and nose light drawn twice at 626-684 s. Fixed by a tight mesh with a small margin.
- Atlas in the video: 8192 x 8192, margin 5 px, automatic layout. Reference picture 3000 x 4000 removed from it. Pieces are padded with a cyan border zone.
- He explains that moving a mesh moves the view of the picture, not the picture itself.
- All parts start at draw order 500. Blend modes shown: normal, additive, multiply.

## Mouth, lips, teeth, tongue (still drawing)
- Closed (750.5 s): three separate pieces. Dark mouth line; white upper-lip light above it, about 78 % of the line width; thin red lower-lip line below it, about 70 % of the line width. Line ends are slightly thicker and turned up: that is the whole mouth corner.
- Open (752 s): width about 12 % of face width. Height about 0.9 of its width. Teeth: one smooth white band, no tooth lines, about 87 % of mouth width and 32 % of mouth height. Tongue: one flat bright red oval, about 75 % of mouth width and 44 % of mouth height, no groove, no light. Mouth hole dark wine red.
- No mouth movement and no tongue movement of the girl is shown.

## Skin, shade, cheeks (452-778s_hair-skin-shade-large, 750-772s_mouth-clip-large)
- Skin is warm peach. Face, ear and neck edge is a saturated red line that glows softly inward instead of a dark outline. This makes the skin look warm and lit.
- Blush: soft airbrushed oval, no hatch lines, about one third of face width, centred just under the outer half of the eye. A second soft pink area sits on the forehead under the fringe and is seen only when the hair is hidden (560 s).
- Nose: only a tiny dark dash and a pale oval light above it.
- Clothes: same scheme, pink fill, red line, soft darker red under folds.

## Hair (still)
- Parts seen in the atlas and list: top tuft, front fringe, side hair, back hair, plus a dark inner back piece. Colours: red-brown front, darker back, nearly black maroon behind the neck. Three depth steps.
- Light: a broken row of orange blobs across the fringe and on to the side hair, not one solid band.
- Fringe has soft gradient to darker at its tips. Side locks end in 2-3 flicked points.
- At 45 s hair laid over the eye shows the lash faintly through it.

## Eyes (still)
- Eye about 34 % of face width. Iris about 46 % of eye width, taller than wide (about 1.4 : 1).
- Iris layers: dark violet top, bright violet lower half, darker ring, white centre dot, one oval light upper left, three short pink bars fanned at the bottom.
- Upper lash dark wine red with a brighter crimson patch above the iris, two outer spikes and one inner spike; bottom line only on part of the lid.

## Presenter's cat puppet (moving, measured)
- Entrance 0.44-0.61 s: slides up about 104 px at the ears in 0.17 s, slowing at the end. No overshoot in the tracked numbers. Likely an editing move, not a rig.
- Head lift while speaking, 0.84-1.17 s: 30 px up, about 8 % of head width, in 0.33 s, then back down by 1.87 s (0.7 s). Up about twice as fast as down.
- Ears: during that lift ear tips and forehead mark move in the same frames, distance stays 98-102 px. Ears are stiff: no delay, no flick, no overshoot. Large cones are about 100 px above the forehead mark, about 28 % of head width. Pink gradient inner side, white rim, black tip with a red cord, feathered black tuft at the base.
- Outro entrance 782.0-783.1 s (782s_cat-enter-bounce_15fps): rises until about 782.5 s, then settles by about 783.1 s, roughly 20 % of head width above the rest height. Read by eye from the sheet; slide and head lift are mixed.
- Blink 788.47-788.80 s (788s_cat-blink-large_30fps), measured as visible yellow: open 1279, 259 one frame later, then 13, 5, 8, then 657, 932, 1079, 1150, 1238, 1323. Closing about 0.07 s, shut about 0.10 s, half open in 1 frame, full after another 0.17 s, then about 6 % wider than before the blink.
- The blink hides the start of a head turn: head mark moves 22 px sideways between 788.57 and 788.90 s, about 6 % of head width.
- Lids close along slanted lines, so half-shut eyes look angry (788.51 s). Useful for a haughty look.
- Mouth while talking: shape changes every 1/15 to 2/15 s between a flat line, a wide zigzag with fangs and a small round. Width narrows for the round shape. Corners do not travel on their own.
- Red rope loops at the neck: outline does not move during the head lift; later drifts with the body. No swing measured.

## Decorations
Cord rings on the ears, a twisted red rope with loops, gold collar, black and white braid, a hanging sign with two characters, layered robe. Repeating red, gold and black ties the pieces together.

## Expressions and effects
No expression set and no particle effects. Background is a flat pattern of small ghosts.

## Not seen or not judged
- No tail visible. No legs of the cat, no walk, no arm gestures.
- No hair, cheek, tongue or body movement of the girl.
- Corner puppet during the lesson was seen only small, at one frame per 2 s.
- Exact colours: judged by eye from compressed video, not sampled.
- Sound was not listened to; words come from automatic captions.
- One close-up (5 s) failed and shows an empty background in 045s_eye-and-parameter-list-large; the same scene is covered in 003s_cat-talk_15fps.
