> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 【 Live2D Cubism Tutorial 】How to Make a Full-body 2D VTuber Model | For Beginners (5/10)

- https://www.youtube.com/watch?v=swQnC5ro_zk - 1157 s, voiced lesson (Cubism editor, then VTube Studio).
- Looked at: about 1,300 frame views. Whole clip at one frame per 2 s (579 frames), plus about 720 closer views from 1/30 s to 4 s apart. Chapters and the full auto-captions were read.
- Not played in real time, no sound. Overview cells are 157 x 88 px, so menus in them were not read.
- Marks: [M] read off enlarged pictures by eye, about +-2 px (+-1-2 % of eye span). [S] said in the captions. [E] estimate.
- "Eye span" = outer lash corner to outer lash corner. Hair hides the face edges here, so true face width could not be measured.
- The finished model is on screen only at 0-13, 21.8-25 s. At 1106-1146 s it is the unfinished lesson rig, WITHOUT hair physics.

## Chapters
0:25 neck and head rotation / 8:04 head slide / 9:18 breathing / 14:39 body movement / about 15:50 arms / 18:26 VTube Studio test / 19:07 outro

## Head tilt and neck (354-483 s)
1. Turning point of the head sits on the CHIN, not mid-face [S 351-355 s, seen]. The chin then hardly moves in a tilt, so the neck does not stretch.
2. Head alone: 15 deg (tool tip at 363 s). The neck then gets its own smaller turn on the same control. Eye line after both: about 21-22 deg [M 480 s], so the neck adds about 6-7 deg.
3. Second side is made by mirroring the first, not by hand [S 371-382 s].
4. Gap from chin to choker top, share of eye span [M]: rest about 3 %, looking up about 11 %, looking down 0 (chin covers the strap). A choker right under the chin is what makes a small lift read as natural.
5. Neck is a darker, redder skin than the face, with a hard shadow under the jaw; it reads as set back.

## Head slide (514-543 s)
| Direction | Travel, share of eye span |
|---|---|
| Side | 13 % [M, one side only] |
| Up | 7 % [M] |
| Down | 9-10 % [M] |
- Eyes, brows, nose, mouth, cheeks, gems all move as ONE sheet, no depth. Author calls it "super 2D" and says real 3D turning is different [S 536-551 s]. MiraZ needs more depth, so this part is not used.

## Hair
- Three groups: bangs, side, back; bow has its own [S 273-342 s]. Bangs follow the face; two long front locks with curled ends lie over the shoulders.
- Gravity fix on tilt (394-457 s): after the head turns, the hair is bent by hand so it hangs towards the floor. Lower side pulled in, other side pushed out.
- Fault seen at 380 and 480 s: back hair on the far side still swings out as one stiff board, almost sideways. Gravity was fixed near the head, not at the ends.
- Colour: purple crown to sky blue, a broken aqua gloss band across the bangs, dark navy line, starry navy underside that shows when hair opens.
- Finished model, 0-13 s: long locks move with the head, tips a little late. Delay not measured, movement too small at this size.

## Ears
- Wolf ears: dark blue back, wine red inner, lilac fur tufts, plus red bow loops beside them. Each ear has its own warp.
- No ear flick seen in any sheet; they only follow the head. Not proof there is none between samples.

## Tail
- Gets a warp and joins the body (817-826 s). No movement of its own. Drawn low behind the feet.

## Skin, shade, texture, cheeks
- Peach skin with a soft pink patch across each cheek, a pale light down the nose, a round pale nose tip, brown-red nostril line, light chin [seen in 008s and face_large].
- Painted, soft edges; line work dark red on skin, navy on hair. Shade is red-brown, not grey.
- Pearl gems: two under each eye, one between the brows. They have their own warp but move with the face.
- Cheeks have their own warps, but no cheek squash or puff was seen.

## Mouth, corners, teeth, tongue (0-13 s, finished model)
| Item | Measure |
|---|---|
| Lip width open | 28 % of eye span |
| With thin corner lines | 37 % |
| Lip height closed / talking | about 12 % / 21-22 % |
| Change closed to open | within 1/15 s (9.33 vs 9.27 s) |
- Upper teeth stay as one white band with two fangs, visible even when the mouth is only a little open. Tongue is a low pink mound behind the lower lip; it never came out.
- Corner lines are long, thin, nearly level, slightly turned up. They stay almost the same while talking: only small change. No big smile seen.

## Eyes
- Blink at 0.90 s [30 fps]: open to shut in 1 frame, shut about 0.20 s, open again in about 0.10 s through a half and a three-quarter lid.
- Many blinks, often about 0.7-1.3 s apart (4.4, 5.2, 5.7, 6.4, 7.3 s). One lid-close lasts 1.70 to about 2.9 s while she talks. Looks like camera tracking; MiraZ needs a calmer rhythm.
- Brows move only slightly with the blink.

## Body
- Breath (846-876 s): top of the body up, lower body held, then middle and top down. Author prefers whole-body breath because it looks more animated [S 868-872 s]. Travel is small, not measured.
- Body lean (882-904 s): top of the frame pulled sideways, feet stay. Whole figure leans, so hips do not counter it.
- Body up/down is the same idea as breath, bigger.
- Shake test 907-916 s: head, chest and skirt lean together, no lag, no hip or knee movement. No chest bounce seen.

## Arms and legs
- Each arm: shoulder turning point, then upper arm, lower arm, hand warps (587-703 s). Each leg one warp only.
- Lifted arm about 45-50 deg out from vertical, from a rest near vertical [E 1064.35 s]. Hand-dragged in about 0.6 s, so not a designed timing.
- Arm lift needs three repairs [S 990-1040 s]: move shoulder mesh points, hide line art, and give the ribbed neckline its own warp so it stretches with the arm.
- Whole arm stays one straight stick: elbow does not bend.
- 21 s: both arms flap out as a small "excited" gesture.

## Head sway in VTube Studio (1106-1111 s)
- Tilt about +22 deg at 1108.8 s, about -22 deg at 1110.4 s [M]. Side to side takes about 1.7 s.
- Shoulders lean with the head, so it reads as whole-body.
- Fault: small skin scraps show at the hair edge above both shoulders at the extremes, and the collarbone lines shift. Author says the chest piece moves with the head and must be fixed (it was put under the face) [S 1108-1117 s]. Check MiraZ: collarbone and chest skin must never be a child of the head.

## Decorations
- Choker with bow, lace and bell; long cord with blue gem; hair bows; pearl gems; ribbed off-shoulder edge; lace top; knit stockings. Each hanging item has its own warp (228-272 s) but no swing yet in this part.

## Expressions and effects
- Lesson rig: neutral face, talking, blink only.
- Outro (1147-1156 s) is a hand-drawn loop, about 1.8 s long: head dips, one eye winks, both hands jump to peace signs in about 0.13 s, white sparkles burst from the wink and fade in about 0.45 s, pose held about 0.5 s, then back in one 1/15 s step. Front hair tips swing past and settle in about 0.25 s.

## Could not judge
- Depth turn of the head (not taught here), ear flicks, tail swing, tongue out, cheek squash, hair physics timing.
- 20.82-21.38 s was skipped in the 10 fps sheet (browser gap); covered only at 2 s steps.
- Browser was shared, so a sheet's first frame could be stale; one was found and redone (533.5 s). The rest looked consistent with their neighbours.
