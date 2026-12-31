> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 【6】Simplified Mouth rig + Vbridger

- https://www.youtube.com/watch?v=O-ztKGn6dtE, 845 s, 30 fps, 1920x1080. A Live2D Cubism 5 lesson (screen recording, mostly time-lapsed) on a boy with round animal ears.
- Chapters: 0:00 meshing, 1:48 mouth form chart, 5:13 rest of the chart, 7:18 mouth XY, 9:07 VBridger.
- Looked at: about 860 frames as contact sheets. Whole clip at one frame per 2 s (423 frames), plus about 440 more at 1/4 to 1/15 s for the slider tests and the live demo. All auto captions read. Frames from 98 s on were taken at 720p.
- Not a real-time watch and no sound heard. The finest step used was 1/15 s, never 1/30 s.
- [M] = measured by me on the frames (about +/-1 point of face width, sheets are small). [S] = said by the teacher. [I] = my inference.
- "Face width" = skin width just under the eyes.

## Mouth: the form chart (108-114 s, 110s_mouth-chart-12-forms.jpg)

Two sliders, Mouth Form x Mouth Open, 4 x 3 = 12 drawn shapes. Sizes [M] relative to the closed neutral mouth (form 0, open 0) = 100:

| Open | form -1 (sad) | form -0.4 (O / neutral in the end) | form 0 | form +1 (smile) |
|---|---|---|---|---|
| 1 | w 102, h 48 | w 61, h 65 | w 89, h 63 | w 122, h 56 |
| 0.3 | w 89, h 18 | w 44, h 44 | w 101, h 16 | w 120, h 25 |
| 0 | w 85 | w 94 | w 100 | w 115, corners about 13 above the lip centre |

- Width changes a lot between forms: smile is 2x the O at full open and 2.7x at 0.3. An O is a separate shape, not a scaled smile.
- At 0.3 the smile already shows a full band of teeth; the O shows teeth, dark, tongue and lower teeth.
- [S] 0.3 was later moved to 0.25 on this model; the chart is a guide, not a rule (6:46-7:14).
- [S] -0.4 was made the true neutral, and form 0 was made slightly smiley, halfway between neutral and smile (5:17-5:44).
- [S] While smiling and closed, push the hidden lower mouth (lower teeth, tongue) well UP, so that teeth fill the gap in the middle of the opening move (3:44-3:52).

## Mouth on this face [M] (234-434s_mouth-size-on-face.jpg)

| Shape | width / face | height / face |
|---|---|---|
| Closed smile, 234 s | 24 % | line only |
| Open smile, 272 s | 25 % | 14 % |
| Sad closed, 308 s | 11 % | line only |
| Neutral closed, 342 s | 18 % | line only |
| O open, 374 s | 19 % | 17 % |

## Mouth corners
- Each lip line has 5 control points: 2 corners, 2 at about 1/8 to 1/4 in from the corner, 1 centre [S five; positions M]. That gives a cupid dip in the middle with the corner flicked up on its own.
- 162 s, open smile: corners sit 5 % of mouth width above the lip centre; the upper line dips about 3 % below the centre between corner and middle. So the upper lip is a soft W, not one arc.
- Sad open (292-306 s): the upper line bulges up on both sides with a dip in the centre, lower line flat or slightly raised in the middle: a "bean", not an upside-down smile.
- Line thickness about 2.4 % of mouth width, dark brown, thinner at the corners.

## Teeth and tongue [M at 162 s] (162-306s_mouth-interior_closeup.jpg)
- Open smile: height / width = 0.56.
- Upper teeth band 17 % of the opening; the two front teeth reach 30 % (character trait). Lower teeth 14 %, only at the bottom centre.
- Tongue 56 % of mouth width, about 33 % of the height, a flat dome with a darker back edge and 3-4 small light specks. In the O the tongue is about 80 % of the width.
- Translucent grey-pink patches at both inner sides give the mouth depth (inner cheek).
- Sampled colours: inside #7e2c2e, tongue #db7171 to #e88685, teeth #fefefe, skin near mouth #fcf3ea, warmer skin by the blush #faeadb.
- Lower teeth, lower back teeth and tongue share one "lower mouth" deformer that goes down with opening; upper teeth move up a little separately [S 2:17-2:42].
- No tongue-out, licking or tongue acting is shown.

## Mouth on a turned head (438-544 s, 466-542s_mouth-turn-lower-jaw_closeup.jpg)
- The lower mouth has its OWN 3 x 3 Angle X/Y keys inside the mouth: when the head turns, the lower teeth and tongue slide and shear against the lips, so the mouth looks hollow [S].
- Side view: the tongue shows more on one side and the inner cheek patch becomes a clear band on the other (476, 504 s).
- First try slanted the lower teeth; he raised the deformer a little above the teeth and redid it (7:54-8:12). He says a separate one for the lower teeth would be better.
- Looking up: mouth interior shortens and curves; checked with smile, sad and O shapes (516-542 s).

## Seven extra face parameters (572-588 s table, 832 s panel)

| Parameter | min / default / max | What moves (seen and said) |
|---|---|---|
| MouthX | -1 / 0 / 1 | whole mouth slides and tilts, about 12-16 degrees when closed [M]; jaw slants the same way; eye lower lids and brows react |
| MouthPressLipOpen | -1 / 0 / 1 | -1: upper line pressed down to an M-shape; +1: a thin lens of teeth shows, both lip ends stay shut |
| MouthPucker | -1 / 0 / 1 | -1: closed mouth squeezed to a short line, about 75 % of its width [M, rough]; an open mouth becomes a narrow tall drop; +1: stretched wide |
| MouthFunnel | 0 / 0 / 1 | upper lip lifts to a peak, triangle opening with teeth (754 s); he says it fires the most |
| MouthShrug | 0 / 0 / 1 | mouth and chin go up |
| CheekPuff | 0 / 0 / 1 | jaw outline bulges, mouth squeezed narrower, lower lids pushed up |
| MouthJawOpen | 0 / 0 / 1 | chin goes down and the jaw narrows inward |

- They are additive blend shapes on top of the chart, tested in several mouth forms, not extra drawings.
- [S] Front hair must be outside the head-shape deformer, otherwise jaw slant and puff bend the fringe (10:15-10:29).

## Cheeks and jaw
- CheekPuff [M, 777 s against 800 s, same zoom but shrug may be on at 777 s, so approximate]: outline about +4 to 5 % at mouth height, +6 to 7 % lower down, and the chin tip becomes clearly rounder. No line and no extra blush drawn. The bulge is in the lower half only.
- [S] A drawn puffed-cheek piece can be faded in at 1 as an extra.
- The mouth deformer is pinched inward at mid height (798 s) so the mouth is squeezed by the cheeks.
- Lower lid rises a little with the puff on both eyes (808-814 s); with MouthX only the eye on the cheek side is squeezed (640-656 s). Small: a few percent of eye height, seen, not measured precisely.
- Jaw open: at 832.2 s to 832.6 s the chin moved about 6 px of about 290 px face width, 2 % [M]. Subtle on purpose, with the jaw narrowing.

## Expressions
- Smirk = MouthX + one lower lid squeezed + brow change ("suspicious eyebrows", 656-672 s). It reads at once even though each change is small. This is the best villainess item in the clip.
- Same stern brows and eyes with a sad small mouth (308 s) read as haughty displeasure; with a wide smile (272 s) as cocky.

## Timing (slider or cursor driven by hand, so NOT acted timing)
- 232-237 s: closed to open smile in 0.1-0.2 s, no snapping halfway.
- 553.67 to 553.80 s: closed to wide open in about 0.13 s, about 0.07 s of half open with a teeth band (553.73).
- 832.75 to 833.05 s: jaw plus smile open in 0.3 s.

## Hair, ears, body: live demo 546-561 s only (cursor-driven preview)
- 549.10 to 549.37 s: head goes from upright to a strong tilt in about 0.27 s. The long side lock starts within 0.07-0.13 s, is carried out to the side at 549.43 s and its waves have settled by about 549.65 s (about 0.25-0.3 s after the head stops) [M at 1/15 s].
- 553.93 to 554.20 s: swing from one side to the other; the lock changes side with the head and spreads as a wide wavy fan about one head width long.
- The lock fans out into several tips; the curls at the tips stay visible.
- Ears tilt with the head. No separate ear flick or overshoot could be judged at these sizes.
- Torso leans a little with the head; arms and hand on hip stay still. No leg movement.

## Skin, shade, texture, decorations
- Skin is cream with soft warm red-brown contour lines, a wide faint blush, a white nose spot, a lip shadow under the lower lip and a pink-brown neck shadow. Same shading in all forms: only shapes move.
- Eyes: red upper iris, pale mint lower iris, dark top, small white dots.
- Hair: brown with mint-white highlight patches, white streaks, soft painted strands.
- Decorations seen: two hair clips, ear rings, neck and arm tattoos, collar pins, a chain, white flower brooch, red tie with a gold gem. The neck tattoo turns with the neck. None is taught here.

## Pitfalls he hit
- A wide path-deform area bent the skin; he copied the skin back from a good key (3:00-3:25). Keep lip-line points narrow.
- The lower lip skin stuck out past the chin; fixed by clipping it to the face and placing the mouth under the face shadow (4:01-4:18). Relevant for wide mouths near a pointed chin.
- Always scrub between keys, because the middle is where faults show (3:33).

## Could not judge
- Real acted timing, overshoot and lip sync: nothing is acted to speech.
- Exact lid travel for the cheek squeeze, brow travel in numbers, ear physics.
- Tail, full body bounce, legs, outfits, hairstyles, effects: not in this clip (one full-body view at 546 s, standing still).
- The finished VBridger result with a real face: he defers it to a later video.
