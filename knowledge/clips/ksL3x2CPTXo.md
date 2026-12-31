> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Live2D Tutorial: How to animate Body XYZ parameters
URL: https://www.youtube.com/watch?v=ksL3x2CPTXo | length 747.26 s (12:28), 30 fps, watched at 720p/1080p

## How it was watched
- About 800 different frames were looked at on contact sheets (estimate; some frames are on two sheets). About 3,700 frames were held in page memory for the measuring.
- Whole clip at 2 s steps or closer (from 216 s about 1.5 s). Movements at 0.25-0.35 s; the final demo at 0.03-0.1 s; the host at 0.07-0.1 s.
- The full automatic captions and the chapter list were read too.
- Numbers come from template matching between two frames, 1280x720. Error about 0.5-1 px, so about 0.5-1% of face width. FW = face width, ear to ear, read by eye (about 129 px in the final demo, 190 px at 396 s, 262 px at 426 s).
- The author drags sliders by hand and then holds for seconds. So shapes and travel are useful, TIMING of the puppet is not. Only the host avatar moves live.
- The puppet is a chibi (head about as big as the torso). Take ratios with care for a tall body.

## Time map
0 intro | 10 parts | 40 parameters | 77 warp deformers | 120 Body X | 272 Body Y | 503 Body Z | 580 legs and belly | 640 head position | 719 outro, host avatar large

## Main lesson for the neck (675-717 s)
See 671-706s_head_position_correction_large, 711-718s_diffmap_final_bodyY_bodyZ.
- When only the body leans, the head stays where it was and the lean looks wrong. The author sees this at 640 s and adds a separate warp above the head rotation, named "Head position correction", child of "Upper body Rotation", keyed on Body Y only.
- Result, measured at 710 / 711.23 / 713 s: the complete head, with front hair, back hair and tuft, moves down 3.8 px (2.9% FW) in the forward lean and up 2.2 px (1.7% FW) in the backward lean. Eyes, mouth, chin, hair move by the same amount: it is a plain shift.
- Bust in the same move: 1.7 down, 1.9 up. Sweater hem 0.9 down, 0.9 up. So travel grows from the hips up: hem about 1.3% FW total, bust 2.2%, head 4.7%.
- Forward lean: chin comes nearer the collar, so the neck gets SHORTER. Backward lean: a little longer. The neck is never stretched alone.
- Inference for our model, not said in the clip: if the neck looks long at one angle, check that the head has a position correction for that body angle and that chin and collar move together.

## Body X, left-right (120-272 s)
- Separate warps for body, chest and arm. Three keys: -10, 0, 10.
- "Rotate just a tiny bit": torso centre line bends sideways, waist stays. Between the two ends of the drag at 264-265 s: near bust edge moves about 14 px (7-8% FW), hem about 1 px, head 0.
- The arm moves OPPOSITE to the bust: hand about 7 px (3-4% FW), elbow about 4 px. That gives depth.
- Arm + forearm + hand share one parent warp for the shift; each piece still has its own warp for bending.
- Body and chest are mirrored by "reflect motion". The arm is not mirrored but hand-adjusted, because a near arm and a far arm do not do the same thing.

## Body Y, lean forward-back (272-503 s)
- Not "up/down" but forward/back. Down = leaning toward the viewer.
- Chest gets its own Y key on top of the body: under-bust line about 5 px down (2.6% FW) while the hem stays (396 s). See 396-642s_diffmap.
- Arms: forward = arms open, back = arms close behind. At 426 s the hand goes 18 px sideways and 7 px up (7% FW, 2.6%), the sleeve 10 px (3.7%). In the final demo each hand goes about 4 px out forward and 4-5 px in backward (3-4% FW).
- Trap shown at 474-498 s: the duplicated arm was mirrored in shape but not in its Body X keys, so it moved the wrong way. Fix: reflect the X keys too.

## Body Z, lean sideways (503-580 s)
- Rotation deformer with its pivot in the middle of the waistband (528 s). Angle field reads 4.5 and -4.5 degrees at Body Z 10 and -10.
- Everything above goes inside it, the head Z rotation too. The author shows the fault first: body tilts, head stays.
- Measured side to side (717.8-718.6 s): eyes 27 px (21% FW), chin 18 px (14%), hem 0, legs 0, hands about 4 px sideways and 10 px up/down in opposite directions.

## Legs and belly (580-650 s)
- One warp for both, keyed on Body Y. Feet stay planted; the upper edge follows the torso.
- Very small: pants centre moves 1.6 px between ends, cuffs about 1.2 px (1% FW). In the difference map the outer thigh lines and the cuffs move, the shoes hardly.

## Host avatar, cat with mask, live tracking (719-746 s)
FW here is the fur face, about 425 px. See 731-732s_host_nod_blink_large.
- Nod at 731.4-732.9: head falls 42 px (10% FW) in about 0.45 s, stays about 0.1 s, back at the start height about 732.55, then 8-10 px (2% FW) above it.
- The chest bib falls only about 24 px and is back at its start height about 732.33, so about 0.2 s before the head; it then goes about 20 px above. The bib match is noisy (error higher than for the head).
- Blink is on the nod: half shut and slanted 731.63, slit 731.83, gone 731.90, slit 731.97, open 732.07. The eyes are fully shut at the lowest point of the head.
- Ears: large, with dark tips, pink inside and fur tufts at the root. They looked fixed to the head; no own flick was seen. The ear tracking failed, so small ear lag is not judged.
- Rope tails: red segmented loops on both sides behind the body, follow the body by a few px. No free tail swing seen.
- Mouth: small flat glowing shape that switches between line, w shape with two fangs, and round o. No tongue, no moving mouth corners.
- Decorations that give a grand look: mask on the head, yellow rope collar, red-framed bib with large letters, folded paper zigzags on each side, sleeves with red edges.

## Look of the puppet
- Hair: red-brown (168,65,56), inner back hair almost black-red (61,9,2). The dark inside behind the neck makes face and collar stand out. Orange short highlight strokes in one band across the fringe.
- Lines are coloured, not black: strong crimson on the pink sweater. Sweater (247,106,132), under-bust shade (248,79,108): the shade is more saturated, not greyer.
- Cheek (249,200,175), soft blush with no edge.
- No hair physics in this clip: hair moves stiffly with the head.

## Not in the clip / not judged
Puppet mouth, tongue, teeth, cheek movement, expressions, hair physics, puppet ears or tail, bounce physics, poses, legs stepping. Breathing slider exists but is not used. Natural timing of body moves cannot be taken from the puppet. Body X numbers are from one hand drag; I could not read whether both ends were exactly -10 and 10. The knee match was unreliable and is left out.
