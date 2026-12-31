> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# NdU4aZOu-cA - "how to rig expressive eyes !", Live2D Cubism 4.2 step-by-step lesson

- Length 2400 s (40:00). A lesson, not a showcase: one eye is rigged from zero, then mirrored. Only the eyes move. Hair, ears, mouth, body are still art here.
- How it was watched: chapter list read; captions read in full (author captions 0-594 s, automatic captions 594-2400 s, so words there can be misheard). Pictures: about 1,100 labelled sheet cells plus 52 frames measured by pixel scan.
  - 0-5 s at 8 fps. 5-100 s (chatter with clip art) only in passing. 100-580 s (file setup) every 10 s.
  - 600-1480 s about every 2 s, with gaps up to 20 s where the browser dropped frames (largest 1342-1362 s; others are under 12 s). 1480-2210 s about every 2 s, gaps up to 11 s (1528-1539).
  - 2210-2380 s every 5 s; key parts again at 0.03-0.8 s.
- fw = face width at eye/ear level, front view (half width measured, doubled, because the left edge is cut off). Sizes +-10 %. "Scan" = measured from pixels. Colours are 5x5 averages of a compressed frame: a guide only.
- Blink speeds in this clip are the author dragging a slider by hand. Do not copy them as acting timing.

## Chapters used
11:08 eyes | 12:34 parameter range | 13:24 / 14:50 mesh | 16:45 path deformer | 23:06 widening | 24:30 smile | 26:00 reflect keyform | 27:30 eyeball XY | 30:44 physics | 36:28 mirror | 37:32 snapshot

## Eye size at rest (2133 s)
File: `2133-2141 s open-wide-closed grid`, `2133 s face-shading-closeup`
| Thing | Size |
|---|---|
| Eye, lash tip to lash tip | 0.33 fw |
| White area, corner to corner | 0.25 fw |
| Gap between the two inner lash tips | 0.25 fw |
| Opening height at the pupil | 0.12 fw |
| Iris width | 0.17 fw (top is hidden by the lid, bottom touches the lower lash) |
| Upper lash thickness at the middle | ~0.05 fw |
| Brow length | ~0.24 fw |

## Eye open has three keys: 0 closed, 1 normal, 2 wide
Default sits in the MIDDLE (12:34-13:10). She says 1.5 is also common for the maximum.

### Closed (0) against normal
- Whole upper lash drops onto the lower lid line: ~0.12 fw at the pupil. The OUTER corner drops too, ~0.11 fw, and the inner tip ~0.07 fw. It is not a hinge from fixed corners.
- Lower lid rises only ~0.015 fw. So the split is about 9:1 upper to lower.
- Closed line is a shallow wave: lowest right of centre, outer tip flicks up.
- The three spikes on the upper lash flip from pointing up to pointing DOWN (1250-1280 s). Side lash is squashed in with a brush.
- Lid crease follows the lash down. Visible lid between crease and lash grows from ~0.02 to ~0.045 fw, with its own small white shine. This is what makes the closed eye look like skin and not a line.
- Half closed (2137.2): iris and star stay where they are and are cut by the lash. They do not squash with the lid.
- Whites are redrawn onto the closed line point by point, because the lower lash has gaps where white shows (1330-1345 s).

### Wide (2) against normal
- Upper lash up ~0.026 fw, crease up ~0.016 fw, spikes up ~0.02 fw. Lower lid down ~0.006 fw. Opening becomes ~1.25x.
- Outer corner stays put.
- Iris group scales to about 0.88-0.9 around its centre (2170-2186 s; box 112 to 102 wide). So white shows round the iris = surprise. Small shrink is enough.
- All lash and lid parts are pulled together with one big soft brush, then repaired one at a time (1396-1470 s).

## Smile is a separate slider, with eye-open still working under it
Files: `1497-1641 s smile-vs-neutral-closed`, `1630-1641 s open-smile-scrub`, `1480-1702 s overview smile`
- Tied to the "cheek" parameter, renamed smile. Two keys, 0 and 1.
- Closed + smile: line rises ~0.03 fw and becomes an arch (middle up, both ends down). Spikes flip back UP. The pink lower lid and lower lash become visible under it.
- Neutral closed = line hangs down, spikes down. Same eye, clearly two different feelings.
- Open + smile: lower lid, lower lash and white go up a little (~0.015 fw, by eye), upper lash bends a little more. Very small; she says it needs the rest of the face.
- Mistake shown at 1564-1590 s: a smile shape stored on the 0 key. Always scrub smile at eye 0, 1 and 2.
- Brow does not move in this lesson.

## Eyeball X / Y
File: `1692-1828 s eyeballXY-extremes`
- Travel ~0.05 fw each side and up/down = ~30 % of the iris width. Up is a little less (~0.04, by eye).
- Four corners are made from the two axes ("synthesize corners", 1745-1770 s), then can be edited.
- Ball feeling: at the side keys the grid of the iris group is pushed with a soft brush so the iris narrows and bends (1780-1800 s). Looking up shows more of the pale lower iris, down shows the dark top half.
- A shine should be a CHILD warp of the iris, with its own small extra offset at each end (1804-1836 s).

## Iris jiggle after a blink (best number in this clip)
Files: `1926-2186 s jiggle-and-shrink-keyforms`, `2135.9-2136.9 s blink 30fps`, `2113 s pendulum-settings`
- Two nested warps on iris + pupil: X (wider/narrower) and Y (taller/shorter), range -1..0..1. Stretched evenly from the centre.
- Key sizes read from the boxes: Y about +12 % / -8 %; X about +-5 %.
- Input: both eye-open sliders, 50 % each. Output: jiggle X on pendulum 1, jiggle Y on pendulum 2.
- Two pendulums. Length 8.5 / 8.5, shaking 0.84 / 0.8, reaction 0.95 / 0.95, overall acceleration 0.8 / 0.8 (table as shown on screen).
- Scan of iris width on one pixel row, rest = 123.3 px = 100 %:
| Moment | Width |
|---|---|
| Eye just open to wide, 2136.47-2136.54 | 92 % |
| +0.17 s | 97 % |
| +0.27 s | 102 % |
| +0.40 s (2136.87) | 107.5 % peak, then the lid was closed again |
- Open to normal, 2137.4: 99 %, peak 102 % at +0.1-0.2 s, 99.4 % at +0.5 s, still by ~+0.7 s. One soft swell and a tiny return, no buzzing.
- The star highlight centre stays put; the iris breathes round it. Star arm lengthens slightly.

## Mesh and method
- Upper lash: hand-made mesh, one ring of points outside the line plus a row inside. Path with 5 points: two ends, middle, two between (16:45).
- Lower lash, whites, lids: simple mesh is enough.
- Mirror: copy all, reflect sideways, but leave eyeball X out of the reflection so both eyes look the same way (2210-2362 s). At 2359 s one slider is seen to be wrong and is fixed on screen: check every slider after mirroring.
- Snapshot ghost of the original is laid under the copy to line it up (37:32).

## Skin, shade, cheeks
File: `2133 s face-shading-closeup`
| Place | Colour |
|---|---|
| Lit skin | #e5d0b9 |
| Shadow of the fringe on the forehead | #c49a8b |
| Same shadow at the nose bridge (fades out) | #d1b19e |
| Neck shadow | #c29989 |
| Blush right under the eye | #f9a387 |
| Outer cheek, orange | #f3c6a3 |
| Temple / side plane | #d5836a |
| Ear top | #f6b395, inner #cfa692 |
| Lash | #14142d (navy, not black) |
| Iris top / bottom | #586c83 / #c3dce3 |
| White of the eye | #c9d0d5 (grey-blue, never pure white) |
| Lip | #f4b896, mouth corner #813b39 |
| Nose shine | #fff1e7 |
- Blush is three layers: soft orange pool on the cheek, stronger pink-red touching the lower lash, and a few thin red hatch strokes. The shadow of the side hair crosses over it with a sharp edge.
- Fringe shadow has sharp lit windows over the brows and fades to nothing at the nose. Shade is warm (red-brown), never grey.
- Lines change colour with place: red-brown round the skin and lids, navy at the lash. Outer lash end fades to plum.
- Nose: one drop-shaped shine, two tiny red ticks above, one dot below. No nose line.
- Blush and shadow do NOT change when the eye closes or smiles here.

## Hair, ears, tail, mouth, tongue, teeth, body, decorations
- Mouth: static. Width ~0.16 fw, two small fangs hang from the upper line, hooked dark corners turned up, small white glint on the lower lip. No tongue seen, no corner movement.
- Hair: static, slate and silver with navy lines, side braid behind the ear. No physics in this clip.
- Ears: human ears with one ring and two studs. No cat ears, no tail.
- Body: static full figure in dungarees. No bounce, arms or legs move.
- Neck front view: chin to necklace ~0.16 fw, neck ~0.25 fw wide, upper half in warm shadow. Head is not turned in this clip, so it says nothing about neck length in a turn.
- Effects: only the four-point white star in the iris; arms ~0.09 fw across.

## Could not judge
- Real acting speed of blinks or smiles (slider is dragged by hand).
- Jiggle at normal strength for longer than one swell after a wide opening (the eye was shut again).
- Exact jiggle X key size: the boxes are thin lines, read by eye.
- Sound was muted; tone of voice not heard.
- An early 8x play-through gave frames with wrong time labels. It was thrown away and nothing here rests on it.
