> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# jcTyfyu9qi8 - How to Make a Vtuber Model (Beginning to End), beginners Live2D tutorial

https://www.youtube.com/watch?v=jcTyfyu9qi8 , 9074.7 s (2:31:15). Watched 2026-12-29 at 720p, no sound.

## Read this first
- The model is NOT a girl. It is a round pink jelly mascot with whipped cream, three dango balls on a stick, a bow, big eyes and a mouth. No hair, ears, tail, neck, legs, arms or teeth. Skin, face proportions and poses cannot be taken from it.
- Worth taking: order of the rig, mouth and blink key forms, counter-moving ornaments, two-layer body bounce, sparkles on breath, toggles.

## How it was watched
- A lesson, so not at 1 frame per 2 s. Whole clip at 1 frame per 10 s (about 905 frames), the key parts closer (about 770 more tiles). Total about 1,675 tiles looked at. Between the 10 s steps, in parts not listed below, short things can have been missed.
- Whole English auto-caption text read. 21 automatic chapters; some chapter names do not fit what happens in them.
- 152 further frames (7386-7391 s and 7729-7734 s, step 1/15 s) were read by a script that finds the eyes and the green dango. They were not all looked at one by one.
- Tiles marked "?" may show a neighbouring frame. 6040-6370 s is a second pass; the first pass was blocked by an ad (one ad cell is left at 6040 s in the 5390 sheet).
- BW = body width of the mascot, about 238 px in the physics preview. MW = mouth width. ES = distance between eye centres. By-eye sizes about +-10 %.
- The end card (9034-9073 s) was looked at, 40 frames, but not kept because it lists supporter names.

## Mouth and mouth corners
`3700-4195 s mouth keyposes`, `4232-4262 s mouth open-form 1fps`, `0268-0550 s layers blush-tears-mouths`
- MW is about 0.51 ES. It stays the same at closed, half and open.
- Depth from corner line to lowest point: closed 0, half about 0.30 MW, open about 0.52 MW. Three key forms.
- Corners against the mouth form slider: neutral to happy lifts them by about 5-6 % MW, the middle dip stays put. A small number but it reads clearly.
- Layers: dark blue upper line, a skin-coloured cover patch above it ("upper lip"), outer dark purple shape, and one inner shape with the pink tongue. Closing pushes the inner shape up under the patch.
- Fault shown by the author: the patch has a hard edge and one fixed colour, so it shows as a smudge when the face slides over the yellow area (4780, 8090-8290 s). Lesson: mask the mouth, or give the patch soft edges and take the colour under it.
- Three separate mouths drawn: standard (W upper line), frown (upper edge domed, corners down), happy (upper line one smooth curve, no W). Only the standard one is rigged here; the others are planned as toggles.
- Live talk (`5474-5477 s live-talk 12fps`): the opening changes at almost every 1/12 s step and rarely shuts fully. The author lowers the voice settings in the app to make it shut.

## Tongue and teeth
- Tongue: one pink shape, saturated pink on the left to almost white on the right, about 0.64 MW wide in the open mouth, dark purple all round. No own movement. No teeth.

## Eyes and blink
`2310-3070 s overview eye-rig`, `2906-2917 s blink 4fps`, `3100-3520 s smile-eyelid`
- Eye is one piece squashed flat behind a lid bar. Closed bar: about 0.2 of the open height and about 1.2 of the open width.
- The lid fades in only between 0.00 and 0.05 of the eye-open value (key at 0.05, said and shown at 45:16). A longer fade gives a ghost lid when squinting.
- The outer lash is its own part. It turns and moves in as the eye shuts, with one extra key about half way so it stays attached.
- Smile lid: a second slider arches the closed bar upward in the middle. Eye and lash need keys on it too or they peek out.
- Live blink, step 1/20 s: open to shut in about 0.10 s (5458.45-5458.55), shut to open about 0.10 s (5459.30-5459.40), one half-shut frame each way. Double blinks: open only about 0.10 s between at 5459.40, and about 0.2 s at 5483.65. This is webcam-driven, so the held time is the author's.

## Head turn and look up / down
`4716-4735 s face-slide 2fps`, `5776-5990 s cream-xy-keyforms`, `6330-6420 s body-refine`
- The face slides over a body that hardly moves. Range in the first preview: about 7 % BW sideways, 5 % up and down. In the later physics preview up to down is about 11 % BW.
- Order: 9 key forms, set the four main directions by hand, let the program make the corners, then repair corners by hand.
- Look up: body squashed lower, cream pushed back, dango and bow go DOWN. Look down: body stretched up, cream drips longer over the forehead, ornaments go UP. Opposite travel of front and top makes the roundness.
- Side turn: far side narrower, back side wider. The author first made it too strong ("sliding outwards") and took it back (105:12 onward).
- The dango also tilts, alternating between neighbouring key forms, for a small wobble.
- Tilt is split: whole body on Body Z, face alone on Angle Z with its pivot just below the mouth.

## Bounce and physics
`7060-7700 s physics-values`, `7731.8-7733.2 s look-up-bounce 15fps`, `7384-7400 s dango-physics 4fps`, `7588-7606 s bow-counter-bounce`
- Every physics motion gets its own extra deformer, never the one that carries the head turn. Said several times.
- Window values at 117:40: inputs Angle X 40, Angle Y 40 (position), Angle Z 20, Body Z 20 (angle); preset Hair (Short); two pendulums, each 10.0 / 0.95 / 1.0 / 1.0. Dango group at 124:00: 40 / 40 / 40 (hard to read) / 40-60 (hard to read), Body Z reflected.
- Three outputs: body down/up, dango with bow, body wider.
- Measured, flick from look down to look up at 7732.0 s: face travels 25 px (10.5 % BW) in about 0.13 s. The dango goes the other way, peaks at the same 0.13 s about 7 px (3 % BW) past its rest place, which is about 28 % of the face travel, hangs near there until about 0.45 s, and is at rest after 0.6-0.9 s. No clear second swing.
- Look down at 7730.0 s: dango about 5 px past rest the other way.
- Side flick at 7389.1 s: face 5 px, dango 10 px, body edge about 3 px. So 1 : 2 : 0.6.
- Body widening after a flick is about 1-2 % BW. That is close to the reading limit (+-1 px), so take it as "small", not as a value.
- The bow first moved in step with the dango. The author reversed it, so one goes up while the other goes down. Livelier for no extra work.

## Breathing and idle
`5358-5442 s breath-and-preview`, `7990-8006 s sparkle 2fps`
- Breath: three keys, body a little fuller and a little flatter. Said: easily overdone, keep it subtle. Too small to measure at this size.
- Sparkles hang on the breath slider: two groups per side, opacity 0 or full at the three keys, staggered so some are always lit. No separate animation needed.

## Skin, shade, texture, cheeks, decorations
`0276-0535 s layers tears-eyes-mouths`, `8415-8780 s hands-blush-toggles`
- Body colour is a wide soft change: violet at the left rim, magenta, pink, pale yellow under the cream, white glow low in the middle, thin violet rim line below. No hard shadow shape.
- Small white dots and four-point diamonds lie on the skin near both sides.
- Cheeks: only three slanted magenta strokes under each eye, no round blush. Opacity toggle.
- Eye toggles: white heart in the eye, sparkle. Tears: bubble at the lower lid plus a splash, drawn as two pieces; the splash on blink is planned, not shown.
- Two round hands (each about 0.25-0.3 BW), yellow at the top to pink. On a turn the leading hand goes toward the edge and rounds off, the other gets a little bigger.
- Ornaments are cut finely (each dango, each sprinkle group, cream, drips) and grouped by deformers.

## Not seen or not judged
- Hair, ears, tail, limbs, teeth, cheek squash: not in the clip.
- Frown and happy mouth, tears, heart in motion: not animated in the frames seen.
- Bow lag in numbers, breathing size: too small to measure.
- Sound was not heard.
