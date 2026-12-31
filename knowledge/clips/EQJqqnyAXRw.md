> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# How to Make a Full-body 2D VTuber Model | For Beginners (8/10)

- Link: https://www.youtube.com/watch?v=EQJqqnyAXRw, 672.5 s, watched 2026-12-29
- Frames looked at: about 970. 342 cover the whole clip (one per 2 s, one per 1 s from 660 s), about 630 are close-ups (30 fps to 1 fps).
- English auto captions read from start to end. Sound not listened to.
- Lesson topic: Live2D Animator. Four expressions, one arm motion, export, hotkey test in VTube Studio.
- FW = visible skin width of the face at eye height between the side locks. Sizes were read by eye from the enlarged sheets, so about +-10 %. Times are +-1 sampling step of the named sheet.

## Timeline
| time | content |
|---|---|
| 2-22, 34-42 | host avatar talks (tracked, physics on) |
| 23-33 | demo: shy loop, lean loop with closed eyes, surprise loop |
| 44-86 | blush toggle: opacity 0 to 100 on 2 layers |
| 86-146 | new scene, canvas size, model dropped in |
| 146-254 | shy |
| 256-328 | angry |
| 332-416 | surprise |
| 418-470 | started as "excited", turned into sad |
| 472-536 | arm motion, then pasted into surprise |
| 538-588 | export |
| 590-650 | live test with hotkeys |
| 651-665 | host outro |
| 666-672 | drawn (not rigged) end card with wink and peace sign |

## Keys and timing (501s_timeline_settings.jpg)
- 30 fps scene, duration 3:11 (101 frames), interpolation SMOOTH, Repeat on. The caption says "18 seconds"; the timeline shows FRAMES (playhead 00:00:20 on the end pose at 498 s), so the move lasts about 0.6-0.67 s.
- Her way: set the END pose first, then put a neutral key at 0. Only 2 keys per parameter. All parameters start and stop together: no anticipation, overshoot or offset. That is why the lesson expressions look plain.
- Keys can be copied between scenes, so arm motion and face expression combine freely (524-536).

## Expressions (faces_normal_shy_angry_surprise_sad_large.jpg)
- Shy: inner brow ends up, outer ends down; blush on; mouth slightly open with upper teeth. Head does not move.
- Angry: inner brow ends steeply down and closer together, brows lower, open mouth with teeth and one fang visible. Blush is also visible though the captions do not mention it. With mouth closed the slight smile corners read as "evil" (she says so at about 305 s): brows down + small smile = haughty villainess look.
- Surprise: brows lifted and flatter, one tilted, eyes a little wider (extra eye-open range above normal), small rounded open mouth. The eye change is small and the pupil stays nearly the same.
- Sad: brow form bent with inner ends up, eyes widened a bit, mouth closed, faint blush. No tears.

## Cheeks and skin
- Blush = 2 layers: soft red glow and white "constellation" line/star marks on top (243 s). It crosses the nose in one band from under the eyes to about nose-tip height, almost full FW, strongest just under the eyes.
- Ramp in the demo (023.3s_shy_blush_ramp_15fps.jpg): first tint 23.50-23.57, full about 23.97, so about 0.45 s; held to 24.50; then a hard cut to neutral within 1 step (0.07 s) at the loop. For our rig: fade out as well.
- Live (630s_shy_live_blush_in_out_8fps.jpg): in between 630.36 and 630.60 (about 0.25 s), full about 2.2 s, out 632.76-633.0 (about 0.25-0.35 s).
- Fault to avoid: at 200 s the blush tinted the white of the eye; draw order had to be fixed.
- Skin: warm peach, darker red-brown under chin and at the nose underside, light spot on nose tip and lip, soft pink on shoulders. Outlines on skin are red-brown, not black. Neck shadow has a hard edge directly under the jaw.

## Mouth (017s_mouth_fangs_blink_30fps.jpg, 042s_host_portrait_large.jpg)
- Closed lips about 0.30 FW wide, open mouth 0.30 wide x 0.22 high incl. lips. Thin corner lines run past the lips, total 0.37 FW.
- Two fangs about 0.04 FW, always part of the upper teeth. Tongue is a pink mound at the bottom, visible at 42 s and 17.0-17.4; it does not move on its own as far as seen.
- Open to closed in about 2 frames (17.37 to 17.43, 0.07 s), closed 4 frames, then open in 1 frame (17.53 to 17.57).
- Corners hardly travel in speech; mouth mostly changes height. No cheek or jaw deformation seen.

## Eyes
- Blink opening: 17.43 closed, 17.47 one third, 17.50 half, 17.57 full = about 0.13 s. Closing 17.67 open, 17.70 slightly lowered, 17.73 closed = 0.07 s. Closing is twice as fast.
- The host keeps eyes closed long and often (tracking), e.g. 17.73 to at least 18.47.

## Hair
- Bangs, 2 front locks with S-curve and hook curl, wavy mid locks, long back hair with a dark star-pattern inside. Front lock about 3.2 FW from crown to curl, hook curl 0.44 FW wide.
- Colour: purple-blue at the crown to cyan at the tips; a broken mint highlight band across the bangs; dark navy lines plus lighter strand lines.
- Lean demo (026s_lean_blush_eyes_closed_10fps.jpg): head goes into the tilt 26.5-26.7 (about 0.2 s), pose repeats 2.1 s later (28.7). Back hair swings out to the far side and forms an outward arc at 28.8-29.3 while the head already rests. Exact lag not measurable: camera scale too small.
- In talk (2-5 s, 658-665 s) front curls and necklace swing a little, root stays fixed. Amount too small to measure honestly in these sheets.

## Ears
- Wolf/cat ears about 0.52 FW wide and 0.78 FW high; dark teal back, lilac fur rim with ragged edge, dark wine inner with fur strokes. They move rigidly with the head; no own ear twitch seen in the rigged model. Human ears are hidden by pink bows.

## Body, arms, legs
- Arm motion (504s_arm_swing_large.jpg, 495s_arm_key_editing.jpg): one parameter "Arm Up", end value 10. Whole arm turns about the shoulder, hand moves out roughly a quarter of the sleeve length and slightly up. Elbow, wrist and fingers keep their shape in this beginner example.
- Live (642s_arms_out_live_4fps.jpg): out from about 645.7 to 646.6-646.8, held to about 648.4, back by about 649.0, second play from about 649.4. The opening arm reveals long back hair behind the waist, which gives depth.
- Legs, skirt: no movement of their own seen. Tail: none visible.
- Small breathing/lean of torso follows head tracking in the host shots; not measured.

## Drawn end card: best motion in the clip (669.5s_drawn_wink_30fps.jpg, 668s_drawn_wink_peace_10fps.jpg)
Frame-by-frame drawing, not a rig, but the timing is directly usable:
1. rest smile to 669.55
2. anticipation 669.62-669.92: head turns to the opposite side and dips, hair follows late, held about 0.2 s
3. snap 669.95-670.02: head tilts over, wink closes, both hands rise with peace signs (about 0.07-0.1 s)
4. white spark at the winking eye 669.98-670.08, flies outward until about 670.2
5. hair flares out at 669.98, whips past at 670.12-670.18, rests at about 670.25 (about 0.25 s after the head)
6. hold to 670.58, then hard cut to rest at 670.62; loop about 1.9 s

## Decorations
- Choker with lace and dots, pink bow 0.47 FW wide with charm, cord necklace with blue faceted gem 0.15 x 0.18 FW, 2-3 pearl studs under each eye (0.05 FW), blue forehead gem, big pink bows behind the ears, ribbed cardigan edge with buttons, lace trim.

## Not judged
- Sound, exact hair lag and overshoot, tongue movement, tail, legs. Mouse-over panels covered parts of the face at 244-250, 408-412, 560-586.
- Two adverts appeared while sampling; the affected frames were thrown away and taken again (angry 315.8-328.05). In 501s_timeline_settings.jpg the upper picture labelled 393.00 is a wrong (late) frame; only the lower one counts.
