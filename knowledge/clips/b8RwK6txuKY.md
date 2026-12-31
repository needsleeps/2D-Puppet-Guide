> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# How to Make a Full-body 2D VTuber Model, For Beginners (3/10) (b8RwK6txuKY)

Length 1588 s (26:28), 1080p, 30 fps. Watched 2026-12-29 in the browser, nothing downloaded.

## What was looked at
- Whole clip at 1 frame per 2 s: 794 frames in 19 contact sheets (`0000s_sheet_...` to `1512s_sheet_...`), taken at 360p, so menu text in them is not readable.
- Close looks at 1080p: 27 stills of meshes, mouth parts, gems, blush, atlas; 265 more frames of movement and enlarged views. Total about 1086 frames viewed (some moments appear in two sheets).
- 60 more frames (1567.0 to 1569.0 s, every 1/30 s) were tracked by block matching only, not viewed one by one.
- The auto captions were read from start to end, and the 8 chapters.
- This is a set-up lesson: import, part folders, draw order, clipping, meshes, texture atlas. It does NOT rig anything: no head angle, hair physics, ear, tail or body rigging is shown. Movement notes come only from the host's own avatar and the end card.

Chapters: 0:27 download, 1:33 import, 3:21 adding pieces later, 5:04 parts, 14:11 clipping, 15:57 meshes, 23:15 texture atlas.

## Mouth, corners, teeth, tongue (best part, 1172-1394 s)
Files: `1312-1394 s mouth parts open-closed`, `1214-1368s_mesh_...jpg`
- The mouth is 8 separate parts: mouth line, upper lip, lower lip, upper teeth strip, 2 fangs, tongue, mouth inside.
- Sizes as share of the mouth line width (1370 s): upper lip 0.80, lower lip 0.78, inside 0.69, teeth strip 0.59, tongue 0.31, each fang about 0.12 wide and 0.15 high. Upper lip height 0.19, lower lip 0.22.
- The mouth line is wider than the lips by about 12 % on each side, curls up at both ends, and ends in a small round dark dot. That is the "mouth corner": it stays visible on the skin outside the lip colour.
- Mouth line width is about 0.43 of the distance between the outer eye corners (564 s).
- Teeth strip is plain white, no lines between teeth, curved like a smile. Fangs are separate and sit at the sides of the inside part.
- Tongue: pink, dark centre groove fading downward, 2 or 3 white wet highlights on its lower right. Inside: one dark red, with a slightly lighter upper band.
- Upper lip: darker toward the mouth line, lighter at the bow. Lower lip: soft mid tone with a brighter lower rim, no hard highlight.
- Mesh advice: mouth line needs the tightest points because it bends most (about 20+ points along it); lips, inside, tongue and eye white get one row through the middle following the curve plus an outer row above and below; teeth and brows get one straight row.

## Mouth in motion (host avatar, 24.4-26.3 s at 30 fps)
Files: `024 s blink-mouth 30fps`, `025 s blink-mouth 30fps`
- Closed to talking-open takes 1 to 2 frames (25.70 to 25.74), open to closed 2 to 3 frames (24.50 to 24.57). Open shapes are held 3 to 5 frames.
- Talking opening is small: whole mouth height grows only about 1.5 times. Fangs and teeth show in nearly every open frame, the tongue tip only in the widest.
- Corners stay put, the lower lip drops. No cheek or jaw movement was visible with the mouth; our rig can add it.

## Eyes and blink (measured at 30 fps)
- Blink 1: open 24.50, half 24.54, closed 24.57 to 24.74 (6 frames, 0.2 s), then 24.77, 24.80, 24.84 opening, nearly open 24.87. About 0.35 s.
- Blink 2: open 25.64, closed 25.67 (one frame), held to 25.97 (10 frames, 0.33 s), opening 26.00 to 26.14 (about 5 frames).
- So: close in 1 to 2 frames, open in 4 to 5.
- The white eye highlight fades back from grey to white about 2 to 3 frames after the iris is visible again (24.80 to 24.90, 26.04 to 26.14). Nice small detail.
- The closed eye is a thick downward curve with the outer wing kept, and two thin crease lines above it.
- Host blinks very often (12 closed frames in 28 at 1561.5-1568 s, 4 fps): too many to copy, probably tracking.
- Brows stay almost still through blinks.

## Head, hair and body travel (1567.00 to 1567.87 s, tracked at 960x540)
Files: `1567 s head-hair-sway 20fps`, `1567 s ears 15fps`, `1567 s host full`. Visible face width is about 133 px at that size.

| Part | side travel px | share of face | peak at |
|---|---|---|---|
| ears | 34 left, 32 right | 0.25 | 0.57-0.60 s |
| hair crown | 32 | 0.24 | 0.53 s |
| nose | 23 | 0.17 | 0.47-0.53 s |
| neck bow | 17 | 0.13 | 0.53 s |
| pendant | 19 | 0.14 | 0.50 s |
| chest | 13 | 0.10 | 0.53-0.57 s |
| front curl tips | 27 left, 26 right | 0.20 | 0.47-0.50 s |

- The higher the part, the more it travels: chest 1, neck 1.3, nose 1.8, crown 2.5, ears 2.6. Head tilt here is about 4 degrees (one ear up 8 px, the other down about 9 px).
- Curl tips: against the chest they swing out 14 px (0.11 face), are back at zero about 0.27 s later and pass to -3 px while the head is nearly still. That is roughly a 1 s swing.
- Ears peak only about 1 to 2 frames after the crown: they move almost with the head, no flick seen.
- WARNING: at 1567.87 to 1567.90 there is an edit cut. All parts jump. Do not read the jump as movement.
- After the cut the curl tips swing again and come back in about 0.47 s (half swing), agreeing with a swing of about 1 s.

## Hair (look)
Files: `001_024_1566 s host big`
- Bangs over the brows but brows drawn visible; two long front locks ending in a fat curl at chest height; shorter wavy locks inside them; back hair in several long strands.
- Crown is violet, middle blue, highlight turquoise as a broken band across the bangs, dark navy outline of changing thickness. Two or three thin pale lines follow each lock.
- Inside of the back hair is dark navy with small white star dots and star lines ("constellations"), clipped to three back hair parts (15:20). A cheap way to make back hair rich.
- Hair part order: bangs in front, side hair next, some side pieces moved to back hair (12:01). A second hairstyle (bun) and a second outfit are kept as hidden layers in the same file (3:27, 296-302 s).

## Ears
- Big wolf ears: height about 0.7 of the visible face width, set wide on the head. Navy outside, maroon inside with jagged fur strokes, thick pale lilac fur edge with tufts at the bottom, dark outline.
- She also keeps pink bow loops behind the head at ear height.

## Tail
- Only a still tail (blue, star pattern, behind the legs, 640 s and 780 s). It is assigned to the body part. No tail movement in this clip.

## Skin, shade, texture
- Pinkish base; soft-edged shade on both sides of the nose bridge, a hard-edged darker shade under the nose, and a strong red-brown flat shade on the neck under the chin. Light patch on nose tip, chin and collar bones. Red-brown lines, not black, for nose, jaw and shoulders.
- With the face hidden (682 s) the neck is seen to be painted right up to nose height, in the dark shade colour. Good: no hole when the head moves.
- Slight brush texture on the skin, no grain.

## Cheeks
- 564 s: blush part is a big red cloud over forehead, eyes and cheeks at full strength (it hides on top until ordered), with white star dots and star lines over each cheek. It is one part called "Temp Blush" plus a "Cheek Constellations" part (atlas list, 1444 s). In the rest pose it is off.
- No cheek deformation shown.

## Decorations
- Pearl gems: two under each outer eye corner, one between the brows; a large blue oval forehead gem with a star glint, half hidden by the bangs. All gems belong to the face so they follow expressions (8:51).
- Choker of lace, pink bow and small bell, plus a cord necklace with a blue drop. Choker and necklace belong to the neck (9:25).
- Pendant travel is close to the neck bow, 0.14 face, so its own swing is small.

## Set-up rules worth keeping
- Draw order (from captions): brows 1000, lashes first 1000 then lowered to 995, pupil 992, eye white, nose and gems 990, blush 985 so it does not cover the iris. The number is only an order, higher is in front.
- Clip iris, pupil and highlight to the eye white. Test by dragging the iris out (888-892 s): the outside must vanish. Here the white highlight and pupil still sat outside the moved iris because they are separate parts.
- Meshes: put the outer row clearly outside the art, triangles even, one row on the centre line. Auto mesh first, then redo brows, lashes, eye white, lips, mouth line, teeth, tongue by hand.
- Atlas: scale must read 100 %, nothing overlapping. A part with a failed mesh turns invisible; switch the mesh preset until it fills.
- Save numbered versions. New pieces: save over the same PSD, drop it in again, choose replace.

## Effects
- 1577.4 s: spinning blurred transition to the end card.
- End card (`1580 s chibi-wink 15fps`): a hand-drawn chibi. About 1580.54 to 1580.60 the head drops and tilts, eye closes, both hands make V signs and white sparkles burst at the winking eye. Sparkles last about 0.2 s, wink about 0.55 s, then it snaps back in one step at 1581.20. Repeats about every 1.8 s. Hair swings through for about 0.3 s after the head stops, ears keep upright.

## Expressions, body, arms and legs
- Host shows a neutral to slightly stern talking face; no big expressions. Arms never move, no body bounce beyond the lean in the table.
- Legs, arms and tail are only seen as still art and as atlas pieces.

## Could not judge
- Ear flick, tail wag, hair physics settings, cheek puff, tongue moves, smile and frown forms: not in this clip.
- Exact point counts in the auto mesh, and most small menu text.
- Vertical body bounce: head moves are mixed with face tracking and cuts.
