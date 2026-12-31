> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# [Live2D Tutorial] Ep 3 - From flat image to live2d ready
https://www.youtube.com/watch?v=DiKCdwQrjig - 915 s (15:16). Painting lesson (SAI + Live2D Cubism): cut a flat full-body picture into parts, then paint what is hidden behind each part. Red-brown short hair, orange eyes, halo, wings, jacket.

## How it was looked at
- Whole clip at 1 frame per 2 s (458 frames), then closer sheets: about 780 frame pictures in all, roughly 700 different moments. Yellow label = time of the decoded frame.
- Exception: in 000s_view_every2s the last 6 pictures carry "?", their time was not confirmed (the picture fits).
- Fine steps: 0.27-2.87 s at 1/15 s, 80.6-83.6 at 0.13 s, 92.4-95.8 at 0.15 s, 98.4-109.9 at 0.5 s, 421-437 at 0.7 s.
- No chapters. The full English captions were read. Sound not heard. Painting strokes between the 2 s frames were not watched one by one.
- FW = widest face width. Read by eye from enlarged stills, about +-10 %, small or moving things +-20 %. Colours are 3x3 pixel samples from the compressed video.

## Lesson order (captions)
0:22 why separate | 0:34 not line and colour, but body parts | 1:02 figure joints | 1:49 official samples, texture atlas | 3:05 one layer per part, folders | 3:33 head and body | 4:14 neck, arm, body | 5:17 arm = upper, forearm, hand | 5:31 skirt, thigh, shank, shoe | 6:04 hair front and back, face, ear, nose, mouth, eyes | 6:43 "void" | 7:18 fill arms | 7:54 neck | 8:04 front hair | 8:16 face | 8:24 nose, mouth, eye | 9:00 back hair | 9:40 collar back | 9:50 jacket | 12:16 skirt | 12:28 legs | 13:28 draw order | 14:22 ribbon, pouch | 15:03 parts fly apart

## Neck (475-482 s, 540 s) - "the neck part need to drawn longer to make XYZ head movement more flexible"
- Original picture shows very little neck: about 0.08 FW from chin tip to collar in the middle, about 0.16 FW at the sides. The tall collar hides the rest.
- The painted neck piece is much longer, about 0.55 FW in all. It goes up behind the face to just under the nose (about 0.3 FW above the chin tip) and down about 0.15 FW inside the collar, with round ends.
- Width: 0.34 FW at the collar, 0.37 at the jaw, 0.43 at the hidden top. It is narrowest low and flares up.
- So the length is spare and HIDDEN. It is not a visibly longer neck.
- The whole neck is in shadow: #9c6f68 middle, #8e6e6d left, #896d6f right, against face skin #ffebda. No hard cast-shadow edge. The dark tone helps the neck recede.
- No head turn is shown on the finished model, so how the neck looks at an extreme angle was not seen.

## Joints and hidden fill
- Problem demo 421-437: arm raised 30-45 deg looks fine; forearm at about 90 deg shows a torn white cuff edge at the elbow (430.8); wrist bent shows a white sliver between bracer and wrist band (436.4).
- Fix is a ROUND end on both sides of a joint. Thigh top: round cap about 0.6 of leg width. Knee: about 0.4. Shin goes about 0.45 of its width into the boot.
- Upper arm: the missing inner side is painted so the sleeve becomes about 1.7 times as wide as the visible strip (448).
- Openings get their own BACK RIM piece: cuff back, boot top back, collar back (dark wine red inside). This makes a sleeve or collar look hollow.
- Cloth is painted whole under belt, badge and straps (634-728), first flat grey-violet, then blended into the folds.
- Skirt gets a hidden waist strip about 0.1 of its width.
- Fill keeps line art and shade. Caption: a rough-draft fill is not a good idea.

## Face parts (366-398, 496-541)
- Face is painted as a full bald egg with forehead, no hair shadow baked in. The peach hair shadow is removed and must come back as its own layer.
- Nose, mouth, brow, eyelid fold and lower lid are each cut with a small patch of skin round them (504-516), so the line can bend without a hole.
- Eye: full lash to corner 0.31 FW, visible iris 0.15 FW wide. The hidden iris top is painted: whole iris is about 1.26 times as high as wide.
- The eye white is completed as a whole almond, grey-lilac under the lid (#e6dcde), white below.
- Iris: brown-red top #93472e, orange middle #ff761c, light amber pool low #ffbe6c, near-black pupil, big round white glint on one side, small white and cyan glint on the other.
- Lash: thick black-brown on top; outer corner runs into a red-brown lower line that fades to pink. Lid fold: thin peach arc with a soft pink wedge #f9c9b4.
- Brow: hair-thin, dark at the outer end, red at the inner end.
- Human ear: seen only behind hair, sticks out about 0.06 FW, height 0.2 FW, skin one step darker (#dfb8a7).

## Mouth
- Closed smile: 0.21 FW wide, sag about 0.03 FW, 0.19 FW above the chin tip. Line is dark at both corners and light peach-brown in the middle (#c69079).
- For cutting, the lips are filled with skin above AND below the line (508).
- Open laugh in the intro: one flat salmon shape, no teeth and no separate tongue readable at this size. Corners stay up and sharp.

## Intro animation (0.3-4 s) - the only finished acting in the clip
- Eye: open 0.53, half 0.60, shut 0.67 = about 0.14 s. Shut as an UP arch.
- Mouth starts to open 0.53-0.60, largest about 0.80-0.87, shrinks at 1.00, closed smile at 1.07.
- Head tilts to about 12-13 deg (halo angle) between about 0.55 and 0.87 = 0.3 s, holds about 1 s, returns 1.87-2.27 = 0.4 s.
- The eye STAYS shut and smiling about 0.85 s after the mouth has closed. It opens 1.93 to 2.13 = 0.2 s, starting a little after the head starts back.
- Order: eye and mouth lead, head follows; on the way back head first, then eye.
- After the return the head sits a little higher (about 0.07 FW) and a little to picture left. Overshoot: at most tiny, not sure.
- Upper body leans with the head and the picture-left elbow swings out from the waist, then hangs again by about 2.3 s.
- Halo turns with the head with no clear lag. Hair turns as one mass; no own swing could be seen.
- Flat drop shadow of the whole figure on the pink ground, moved right and down.

## Arm slider demos (author's mouse, NOT timing advice)
- Shoulder swing about 30 deg, dragged in about 0.4 s (81.37-81.77); shoulder stays closed.
- Elbow fold: forearm goes in front of the body, cuff covers the joint.
- Wrist range about 60 deg in total, bracer moves with the hand and hides the joint.

## Hair (484-494, 542-580)
- Only two pieces here: front and back. The author says detailed cutting comes in a later lesson.
- "It's important to draw the back of the hair as a whole": back hair is a full closed cap with a pointed hem behind the neck.
- Back hair fill in steps: flat grey-brown #6b5558 (by eye), light salmon crown, mid red-brown, then a dark wine oval in the middle where the head sits. That dark centre gives depth.
- Shine: broad soft pale pink patches on the crown, not one thin ring. Main brown #633033, dark #3f1916, red edge #803f3e, some slate-blue strokes inside the dark locks.
- Leftover skin between hair tips is erased tip by tip (486-494).

## Skin, shade, texture
- Face skin #ffebda flat; hair shadow #ffd8c1 (warm peach, not grey); nose glow #fed9c4 with a short brown stroke below.
- Forearm: strong salmon shadow under the cuff fading down, about 0.2-0.3 of arm width deep.
- Tights: brown in the middle, navy at the edges and top. White jacket: grey-violet shadow, faint cream light.
- No visible cheek blush. Cheeks do not move in a way I could measure.

## Decorations
- Belt, badge, two hanging straps with rings, pouch, two ribbon tails and halo are all separate; wings are 5 loose pieces per side. About 50 pieces in the last picture (906).
- Ribbon: two tails of different tone, pink #ff5a70 and plum (by eye), painted through behind the pouch.

## Clean-up
- 6:44-7:10 loads the raw cut into Live2D first and bends it to find holes, then paints.
- Background colour is changed (blue-grey, dark, light cyan, white) to find stray pixels (684-716). "Pixel dirt" is named as a last check.
- Draw order: arms behind the body, back hair behind the face.

## Ending
- Parts fly apart 904.8-905.6, stay about 3.3 s, come back 909-910.8: legs first, then arms, head last.

## Not shown or not judged
- Tail and animal ears: none. Teeth, moving tongue, cheeks, body bounce, hair physics, walking: not shown or too small to see.
- No finished model of the newly cut picture in motion, so it is not proved here that these fill sizes are enough.
