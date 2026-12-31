> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# vRGM8cPck_Y - [11] Vtuber Model Setup + VTube Studio expressiveness adjustments

- Length 554.9 s (9 min 15 s), a lesson. Watched whole; English auto-captions read whole.
- Chapters: 0:00 comparison, 0:21 import, 0:44 iOS tracking, 1:33 webcam, 1:47 tracking settings, 2:17 model settings, 8:11 toggles, 8:41 rigger reflection.
- Model: one adult-looking male character, short tan hair with white streaks, long white back hair, round rounded animal ears, red eyes, waistcoat. The same rig all the way.
- Looked at about 2,050 sheet cells in 48 sheets (many times repeat; roughly 1,500 different frames). 0.8-20.1 s at 7-30 fps, 140-151 and 524-554 s at 2-16 fps, 218-524 s at 1 fps with closer looks at 230-235, 264-269, 356-361, 412-416 s. 22-218 s at 1.0-1.5 s steps.
- fw = face width at eye level, front view = about 272 px of the 1920 px frame. By eye unless marked (tracked). About +-10 %, times +-1 sheet step.

## Trust in the time labels
- Checked against exact seeks: 10.3-20.1 s labels are +0.03 s (up to +0.07); 145, 300, 355, 412, 470, 510, 533, 546 s are +0.03 to +0.2 s.
- NOT exact: files ending `_labels-late` (up to tens of seconds late); in `268-330s_tutorial_1fps` the part before about 276 (268 s is labelled 273.2); 400 s region up to +3.5 s. In `000-014s_both_5fps` 3-10 s is up to 2 s late; use `001-010s_both_7fps` for that part.
- `tutorial_*` and `end_closeups_*` are good for shapes, not for timing.

## 1. Main lesson: same rig, tuned range (viewer left) against auto setup (viewer right), 0-20 s
Files: `001-010s_both_7fps`, `009-013s_both_15fps`, `015-019s_both_15fps`, `000-016s_faces_tuned-left_auto-right`
Tracked on 499 frames (5th-95th percentile):
| | Tuned | Auto | Ratio |
|---|---|---|---|
| Head top, up-down travel | 168 px = 0.62 fw | 60 px = 0.22 fw | 2.8x |
| Hair mass, side travel | 176 px = 0.65 fw | 134 px = 0.49 fw | 1.3x |
- Same art, same drawing. Most of the "alive" difference is up-down travel, and the body moves with it.
- Caveat: the author says the left one also has VBridger, so it is not a pure range test.
- Author's rules (captions): resting face must give the default value, above all for up-down, or the model looks up all stream (6:24). Smaller input range = more movement, but too small sticks at the end (6:08). Input should reach a little past full (4:11). Low smoothing for eyes and mouth, high for body so it follows the head late (4:20, 7:11).

## 2. Neck
Files: `015-018s_neck-mouth-ear_closeup_tuned`, `016-017s_neck-mouth_closeup_auto`, `546-553s_neck-chin_closeup`
| Pose | Chin to collar at the front | |
|---|---|---|
| Level, 17.04 | 0.03-0.05 fw | chin almost on the collar |
| Mouth open, 16.60 | 0.10-0.18 fw | |
| Chin fully up, 16.12 tuned | 0.20-0.28 fw | largest measured |
| Chin up less, 16.12 auto | 0.10-0.15 fw | |
- Neck width 0.49 fw at every one of these; it does not get thinner.
- Turned with chin up (546-552) the neck shows long only under the ear, on the near side. A tattoo and the white back hair fill that side, the collar cuts the bottom.
- Neck colour #d9b8b0 / #dbb5af against face #fef3e7: clearly darker over the full visible height.
- Chin up also changes the face: chin wider and rounder, its hard outline fades into a soft edge, nose and mouth move up and closer together (16.12).

## 3. Ears
Files: `017.4-017.9s_near-ear-fold_30fps_closeup`, `017.3-018.9s_head-turn_ear-flop_hair-trail_20fps`, `532-536s_head-tilt_ears-hair-lag_10fps`
- Size about 0.45 fw high, 0.3 fw wide. Pink inner #e3b4b1, white tuft at the inner base, brown outer edge; dark studs in one, black rings in the other.
- Quick turn (head travels 0.63 fw in 0.28 s, 17.35-17.63, tracked; head overshoot only about 0.01 fw):
  - near ear upright 17.42, folded flat 17.49 (0.07 s), lowest 17.52-17.56, rises 17.59-17.74, still by about 17.77. So fold 0.07 s, recovery about 0.25 s.
  - folded, it becomes a small flap: the tip comes down over the inner ear and only about a third of the pink is left. It is a real fold, not a rotation.
  - the far ear only leans.
- Turn back: the other ear folds 18.39-18.70 and is up at 18.81.
- Tilt left-right 532-535: the ear on the leading side folds at each swing; the two are never in the same pose while the head moves.
- Idle ear animation switched on at about 2:28 ("ears are flinching"). In 146-151 s I saw only small changes in ear lean; size and rhythm not measured.

## 4. Hair
Files: `019-020s_back-hair-whip_30fps`, `017-020s_both_ear-hair-whip_15fps`, `532-536s_...`
- Three speeds: crown almost rigid; fringe and white streaks bend a little; long white back hair whips.
- Turn at 17.35: back hair starts out about 17.45, farthest 17.56-17.59 (nearly level with the shoulder), falling 17.74, quiet about 18.0. So about 0.1 s late, about 0.4 s to settle.
- 19.2-19.95: out to the left 19.32-19.53, through the middle about 19.63, out to the right 19.74-19.92. About 0.4 s from side to side.
- When thrown it bunches into one tapered lock with split curled tips; at rest it opens into separate curls on both shoulders.
- White streak at the fringe changes shape with pitch: flat and long chin-up (15.95), tall and hooked chin-down (15.81).
- One curled ahoge stays readable at every angle.
- Shine: 5-6 separate patches in a band on the crown, pale with mint and peach tints, not white. Mid hair #bf9877 / #b19a77.
- Two dark hair clips and the white streaks break up the brown mass.

## 5. Mouth, teeth, tongue
Files: `356-361s_mouth-forms_closeup`, `356-361s_mouth-forms_8fps`, `015.3-016.8s_smile-laugh_mouth_15fps`
- Forms seen: straight line, small frown, small open, round open, heart-like open (top lip dips in the middle), wide laugh, grin with closed teeth, half-open smile.
- Laugh 16.60: width 0.29 fw, height 0.19 fw. Small talk mouth about 0.18-0.2 fw wide.
- Upper teeth are a thin white band with one small notch or tooth shape in the middle, never a full block. Tongue is a lighter pink-red mound over the lower half. Upper part dark red.
- Wide laugh: corners go up and out to sharp points, the top line stays nearly straight, the bottom is a rounded V.
- Full open to closed grin in about 0.07 s (16.05-16.12). The corners stay up after the mouth has closed.
- A short shade line under the lower lip stays in all forms.
- Tongue does not move on its own; not seen sticking out.

## 6. Cheeks and blush
Files: `412-416s_blush-on_eye-smile_8fps`, `412-415s_blush_closeup`
- Resting: faint peach patch under the eyes, #f8d9c9 against #f2e8d9, with 2-3 fine white whisker strokes.
- Smile raises the blush: off 412.06, on 412.19 (one 0.12 s step). It covers both cheeks and joins faintly over the nose; about 0.35 fw wide per cheek, soft edge, short vertical red hatching inside.
- The author caps smile blush at 0.4 of full (6:48) and keeps full for a toggle.
- Cheek shape itself is not rigged; she says so (6:41). Our cheeks can go further than this.

## 7. Eyes and expressions
Files: `264-269s_blink_high-vs-low-smoothing_16fps`, `015.8-016.7s_eye-mouth_closeup`, `230-235s_blink-surprise_8fps`
- Side by side on one face, about 264.5-268.8:
  - low smoothing: closes in one step (0.06 s or less), stays shut 0.2-0.3 s, open in about 0.12 s.
  - high smoothing: lowest about 0.2 s later, open again 0.25-0.35 s later, and in short blinks it only half closes. It looks sleepy.
- Smile eyes 415.0-415.6: lids come down over the iris, a sliver of red stays visible. Not a clean arc.
- Eye smile was already at 0.4 with a neutral face, so she moved the minimum to 0.4 (4:28). Eye-open maximum brought from 1.9 to 1.4 (3:18).
- Chin up at 15.95-16.12: half lids, looking down the nose, small smile. Reads proud. The best pose here for a haughty character.
- Surprise about 233.4-234: eyes larger, brows up, small open mouth. Small effect.

## 8. Body, arms, decoration
- Body follows the head; shoulders and waistcoat rise and turn with it (compare 16.12 with 17.04). Hand stays on the hip all through. Whole-body view 536.5-543.5: weight shift and small lean; legs barely move at this size.
- Decoration: brooch, gold chains, pocket items, lapel braid, tattoos. Chains and brooch turn with the cloth; I could not see separate swing at this size.

## 9. The rigger's own fix list (on screen from about 528 s)
Thinner eyelid when the eye is closed; fix the gap between the bangs when moving; faster leg up/down; nose moves separately from head XY; blur the face shadow; better back hair on head tilt. Worth using as our own checklist.

## Could not judge
- Tail: none visible on this model.
- Skin texture: compression hides it. Colours are 7x7 pixel averages of compressed frames.
- "Hair up" toggle (8:14): named in the lesson, no changed hairstyle seen in the frames I looked at.
- Sound was muted; speech read only from automatic captions.
- Exact smoothing numbers in the panels were not read.
