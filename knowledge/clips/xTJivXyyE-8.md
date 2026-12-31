> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# xTJivXyyE-8 - How to make a Vtuber! Character Preparation

- Length 570.7 s. Watched at 1280x720. All automatic captions read (they contain recognition errors).
- Frames looked at: about 550 sheet cells. Whole clip every 2 s (285), then about 265 closer ones: 1-4.9 s at 10 fps, 5.9-7.7 s at 30 fps, 124-126 s and 552.7-554.6 s at 15 fps, arm demo at 4 fps, and enlarged layer stills.
- A further ~375 frames were only MEASURED by script (pixel tracking at 1-15 s and 547-563.7 s), not looked at one by one.
- What it is: a lesson on cutting a simple chibi for Live2D. The chibi is never animated here. The only live rig is the host's masked fox/cat-eared avatar.
- fw(chibi) = face width in `452 s 299s face-base front-hair large`. hw(avatar) = width of the black face opening, about 267 px. By-eye sizes +-0.01-0.02. Colours are 5x5 averages from compressed video.

## 1. Overlap: draw what is hidden (138-248 s) - main lesson
Files: `001 s 189s avatar-and-overlap-chart large`, `199 s arm gap-without-overlap 4fps`, `216 s arm good-overlap 4fps`
- Bad cut: arm turned about 29 deg opens a white gap between sleeve and torso.
- Good cut: arm turned about 20 deg, no gap. Not the same angle, so the two demos are not an exact comparison.
- Chart: extra drawn on the sleeve top, forearm top (about 1/3 of the piece, by eye), neck bottom and under the collar.
- Speaker applies the same rule to hair, skirt and shirt: draw a good portion of the hidden part, not necessarily all.

## 2. Hair
Files: `296 s hair front-back layers`, `452s_299s_...jpg`
- Front: 3 layers. Hair Top (two-leaf tuft), Hair Front (one bang piece), Hair Sides (one arch holding both side locks). Far coarser than a grand model needs.
- Back: 2 layers. Side/outer lock piece (#8f362f-#973e36) over a plain full dark oval (#3e0300). Speaker: gives more "whoosh" and control.
- The dark oval is a complete shape, so no hole appears between locks when they swing.
- Shading: front #b24f3f, darker red toward tips; a broken row of soft orange spots at mid height, not one solid shine band. Thin darker outline.
- No hair movement shown.

## 3. Eyes (305-440 s)
Files: `309 s eye layers large`, `375 s iris eyeshadow face-base`
- Layers seen, top to bottom: Eyebrow, Eyelash 1, Eyelash 2, Eyelash (main), Eyelash Side, Bottom Eyelash, Eye Squish, Iris, Eye Shadow (clipped), Sclera.
- Side lash is separate because it bends differently from the top lash when the eye closes.
- Eye Squish = thin brown crease above the lash; helps show volume when opening and closing.
- Eye Shadow, unclipped, is a pale band much wider and higher than the eye white. The spare height means it can move down without its edge showing (my reading, not stated).
- Iris about half the width of the white and nearly its full height. Dark top #3c0058, lower #8800c3, 2 white lights (large upper left, small centre), 4 pink ticks at the bottom. All in ONE layer; speaker says separate lights make a more dynamic, wobbly eye.
- Lash #5a0025 with a brighter streak #a91052 on the upper lash.

## 4. Mouth, teeth, tongue (453-476 s)
File: `456 s mouth layers large`
- Layers: upper lip, lower lip, teeth, tongue, full mouth ellipse (clip base for teeth and tongue).
- Lip layers are line + skin patch. Hiding the upper one reveals the top half with teeth; hiding the lower one reveals the tongue half. The closed mouth is an open mouth covered by skin.
- Closed line .12 fw wide, corners slightly up with small round thick ends.
- Ellipse vs closed line width: .94 wide, .61 tall. Closed line sits about 43 % down from the ellipse top.
- Teeth: one white cap, .79 of line width, .17 tall, lower edge nearly straight. Tongue: dome, .65 wide, .24 tall, no centre line.
- Colours: cavity #89192b, tongue #e63b57, teeth #f9fef8, line dark wine.
- No mouth or tongue movement on the chibi, no fangs, no tongue out.

## 5. Skin, cheeks, nose, ears
File: `452 s 299s face-base front-hair large`
- Skin #fbd7b8 low / #fbd0b3 middle, warming to #fcb7a7 at the forehead (reads as light through/under the hair).
- Cheek blush #fbc7b1, very soft round patch about .3 fw wide, centres at about .27 and .75 fw. Baked into the face layer.
- Outline is red (about #9c2217 at its darkest), not black. Lighter red glow just inside it.
- Nose: pale oval #fae9db (~.025 fw) above a short dark tick. Mouth ~.10 fw below nose, chin ~.14 fw below mouth.
- One human ear, ~.09 x .27 fw, same red outline, to be duplicated later. No cat ear on the chibi. No skin texture.

## 6. Body (485-520 s)
File: `489 s body layers`
- Layers: Chest, Body, Legs (one layer), Arm (one, to duplicate), Belly, Hand (one, to duplicate).
- Chest front of the sweater is separate for a better illusion of perspective when turning.
- Belly skin is a full rounded patch hidden under sweater and trousers; when either is hidden, skin continues under it.
- Arm runs up under the shoulder as a tapered point. Sweater #fd899b, shade band #ff596f, trousers #450074.
- Legs cannot bend at the knee with this cut (speaker says so).

## 7. Host avatar: real motion seen
Files: `001 s avatar 10fps head-ears-ropes`, `005 s blink 30fps`, `124 s avatar popin 15fps`, `552 s avatar fast-head-swing 15fps`, `001 s avatar mouth-shapes large`
- Avatar image often holds for 2-5 video frames, so timings are good to about +-0.1 s.
- Idle while talking (1-15 s): head never rests; travels about .10-.13 hw sideways and .11-.12 hw up/down over several seconds.
- Fast swing 552.8-553.4 s: head .26 hw sideways in 0.6 s, most of it in 0.3 s. No clear overshoot; it slows into the end. Head also sinks .07 hw, lowest point ~0.3 s AFTER the sideways peak, so the path is an arc.
- Return 553.7-554.4 s: ~0.7 s, slower than the way out.
- Ears: viewer-right ear tip falls back .04 hw relative to the head at the start of the swing, recovers in ~0.8 s. Viewer-left ear changes less (.03 hw, later). Lag against the head over 1-15 s is under ~0.07 s. They are nearly rigid, so they were not used as ear reference.
- Red rope loops hang from the body: almost no sideways link with the head (correlation ~0), but they rise and fall with it. Sideways rope numbers were unreliable in fast parts.
- Blinks 547-563.7 s: seen starting near 548.1, 548.7, 550.8, 551.4, 557.5, 560.3 s. Mostly 0.2-0.4 s, gaps 0.6 to 6 s: irregular, with doubles.
- Long closure 6.07-7.2 s: closing passes through a slanted wedge (~24 % of open area), then a hairline (~1 %), then nothing; opening ~40 %, ~70 %, full, ending 7.47 s. Opening is slower than closing.
- Mouth: flat slit .28 hw wide, open with two fangs .24 x .12, tall round "o" .18 x .14. Width shrinks as it gets rounder. Fangs stay visible even in the slit.
- 124.0-126.0 s: avatar pops up from the bottom edge, holds ~0.5 s peeking, then rises in ~0.6 s. This is a video edit move plus the rig.
- 7.5 s is an edit cut, not a movement.
- Decorations: fox mask on the head with its own teeth over the face opening, cream fur ring, red ropes, gold collar, white paper zigzags, black kanji strip, ear tufts and ringed black horns/tips. Ears are white to pink gradient with dark layered fur at the base.

## 8. File advice given
- PSD export is required. Canvas examples: 8000x4000, 4000x3000; theirs is 2300x3200.
- Use sRGB. Display P3 (iPad) can look washed out in the final export.
- Keep one flattened reference layer on top. Clipping is lost on import and must be set again.

## Not in this clip / could not judge
- Tail, hair physics, tongue or mouth-corner movement, cheek movement, poses, hand gestures, expression changes on the chibi, effects.
- Head turn depth of the avatar: only position was tracked, not angle.
- Avatar body sway: the tracked chest strip jumped during fast moves, so no number is given.
- 563.7-569 s was only seen every 2 s plus a few extra frames.
