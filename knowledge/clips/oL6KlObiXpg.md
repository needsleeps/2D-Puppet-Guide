> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# [Live2D Showcase] Coloso Course Final Project - Lila
https://www.youtube.com/watch?v=oL6KlObiXpg | 58.1 s | 1080p, 30 fps

## How it was watched
- All 1742 frames were held in page memory at 1280x720 and tracked from there. NOTHING of the video itself was saved.
- Looked at by eye on contact sheets: 911 different frames. 2 fps over the whole clip, 10-30 fps over nearly all of it, plus enlargements.
- Tracked by template matching on every frame: 8.20-10.90, 21.07-22.30, 1.40-2.63, 2.77-4.03, 4.17-5.17, 54.33-57.97 s.
- Units: px of the 1280x720 frame. FW = face width at the cheeks = about 235 px in the close-up (estimate, +-10 px). + = right / down. One frame = 33 ms, so no delay below is finer than that.
- The video is CUT many times (jumps at 21.07, 1.37, 2.77, 4.10, 5.23, 7.17, 33.13 s and others). Never read a jump at those times as motion.
- Head motion looks like tracking or hand-keyed acting. It keeps moving, so pure "one push, then settle" is rare; see Overshoot.

## 1. The dip and rise (21.07-22.30 s): the best single model for "springy"
Sheets: 0208-0221s_dip_and_rise_30fps, 0209-0223s_tracked_points
| part | lowest at | travel down | highest at | travel up from lowest |
|---|---|---|---|---|
| head (hairpin) | 21.43 | +94 px (0.40 FW) | 22.00 | 164 px (0.70 FW) |
| neck bow knot | 21.37 | +48 (0.20) | 21.97 | 96 (0.41) |
| neck bow tail | 21.37 | +59 (0.25) | 22.00 | 115 (0.49) |
| front lock L tip | 21.47 | +75 (0.32) | 22.00 | 123 (0.52) |
| cardigan edge L / R | 21.37 / 21.43 | +24 / +34 | 22.03 / 22.00 | 47 / 62 (0.20 / 0.26) |
| big chest bow | 21.57 | +40 (0.17) | 22.03 | 66 (0.28) |
| back hair tip L | 21.60 | +82 (0.35) | 22.17 | 95 (0.40) |
- Head goes down in 0.33 s, up in 0.57 s. Tilt swings about 20 deg during the rise (peak 21.80), sideways -57 px (0.24 FW, 21.63). So the rise is an ARC, not a vertical line: down, out to the side with tilt, then up to the centre.
- Chest rides at 50-60 % of the head travel, shoulders' cloth 25-40 %. The body is never still under the head.
- Full-body figure in the same moment: head +27/-7, neck bow +14/-5, waist ring +14/-7, stocking top +8/-5, shoes 0. A clean falloff: 100 / 55 / 60 / 40 / 0 %.
  Lowest points: head 21.47, chest bow 21.57, waist 21.60, neck bow 21.63 = 0.10-0.16 s after the head.

## 2. Repeated nods (8.20-10.90 s)
Head Y turning points: 8.53 low (+77), 9.23 high (-69), 10.03 low (+42), 10.47 high (-15).
Delay of the turning point after the head, over 4-6 turning points here and in section 1:
| part | delays seen (s) | typical |
|---|---|---|
| neck bow knot | 0, 0, -.03, +.03, -.06, -.03 | 0 |
| neck bow tail | 0, .04, .04, .03, -.06, 0 | 0-0.03 |
| front lock tip R | .14, .04, -.06, .03 | 0.03 |
| cardigan edges | 0-.34 | 0.03-0.10 |
| outer flick tip R | .17, .04, .07, .06 | 0.07 |
| big chest bow | .30, .14, 0, .13, .14, .03 | 0.13 |
| back hair tips | .37, .07, .27, .13, .17, .17 | 0.17 |
| outer flick tip L | .24, .24, .06 | 0.2 |
- The order is what reads as soft: head+collar together -> front locks -> cardigan edge -> chest bow -> long back hair. The spread is about 0.2 s, not more.
- Delay is NOT constant: big after a hard stop (8.53), nearly zero in fast repeated nods.
- Cross-correlation of Y speed (8.2-10.9): knot r 0.97, front lock r 0.87, cardigan L 66 ms r 0.91, back hair L 66 ms r 0.76.
- Sideways: chest goes the OPPOSITE way to the head (knot X 29 px against head 89 px, r -0.61, 0.17 s later). Hip and leg also shift.

## 3. Overshoot
- End of clip: head from 57.10 high to 57.70 low (+140 px), then returns 15 px by 57.97 = about 11 %, in 0.27 s. The clip ends there.
- I found no isolated stop long enough to count several ringing swings. Damping of hair and tail after a stop is NOT measured.

## 4. Lower body
- Legs (1.40-2.63, sheet 000-0026s): thigh bows go -20 -> +174 -> -21 px sideways. One sway of about 195 px = 1.05 thigh widths (thigh 185 px) in 0.40 s, back in 0.60 s. Knees bend in and out alternately; feet stay planted in 0-1.3 s. The hem leads or matches the thigh and moves 1.25x as far (245 px).
- Skirt (2.77-4.03, sheet 0027-0053s): order of the left extreme: cardigan front 2.97-3.00, thigh bow 3.03, second bow 3.07, hem centre 3.10, stocking top 3.13. Next swing: cardigan 3.57-3.67, hem 3.67, bow 3.73. So the jacket leads the skirt by about 0.1 s. Hem travel 216 px against thigh 150-162 = 1.35x. Hem corner also moves up/down 60-70 px (skirt seesaws as hips turn).
- Upper body bounce (4.17-5.17): cloth flowers go -47..-77 (4.30-4.40), +112..+160 (4.73), back (5.03-5.10). Travel 160-237 px, 0.35-0.4 s down, 0.3-0.35 s up, period about 0.7 s. Collar tail turns first (4.30), cardigan L 4.33, bow knot 4.37, low cardigan 4.40. Big bow tail also swings sideways by itself.
- Bounce of the chest as body anatomy was not measured; only cloth and bows.

## 5. Tail
- About as wide as the ankle, white fading to a black round tip over the last third. Always moving, also when the body is quiet.
- By eye in 8.2-11.1: tip right 8.6-8.9, behind the legs 9.3, left 9.7-10.3, crosses 10.5, right again 10.7-11.0. Full cycle about 2.1-2.3 s; crossing takes about 0.3-0.5 s, with a slow hang at each side. It bends as an S: root changes direction first, tip still travelling the old way.
- 0.30-0.63: tip sweeps from behind the left leg to right of the frame in 0.33 s. Very large: more than the width of both legs.
- Tip was not trackable by template; these are eye readings.

## 6. Ears
- Ear height is about 0.45 FW, with 2 small notches at the tip edge, 3-layer fur tufts and one loose hair at the root.
- Head down: ears fold out and flat ("airplane") in about 0.33 s (10.4 -> 10.75), and come up with the head. At 11.0-12.6 they stay flat while the head is level, so there is also a separate control.
- Single-ear flicks: left ear dips alone at 17.8-18.0, right 16.5-16.6. About 0.2-0.3 s each.
- Ears change SHAPE when they fold (inner fur is squeezed, outer face widens). They are not just rotated.

## 7. Hair
- Separate groups seen: fringe centre tuft, purple curl, side bangs with purple streak, front locks, outer flicks, long back hair with dark tips, purple inner hair, beret behind.
- Purple inner back hair shows between neck and locks and gives depth.
- Tips stay curled while they travel; the dark tip gradient makes the motion easy to read.
- Hair-off gag: at 41.07-41.20 the whole wig flies up in 0.13 s behind closed eyes. It drops back 46.77-46.90 and spreads wide on landing (46.90-46.97), closing again by about 47.1.

## 8. Skin and shade (sampled colours)
- Face/forehead #f9e7e3, blush #fbd7d6, shoulder #f7e1dd, shoulder pink #f7d3d0, neck in shade #dcb1b2, skull shade #dcb2b3.
- One warm pink shade colour is used everywhere. The neck shade is a hard shape under the jaw; the crown is a soft gradient.
- Blush is a soft oval of about 0.3 FW under each eye, always on. Red line and shade above the lid and at the eye corners.
- Hair light #dedbf0 (lilac-white), shade #b8b2bc, ear fur #f2eae8, tips #535665, beret #1c223c.
- Hair shade is hard-edged with a few soft lilac and pink patches; no strand noise.
- Neck: head level or up, chin to collar shows about 0.17-0.25 FW of neck (by eye). Head down it disappears behind the chin. The bow and collar move with it (r 0.97), so the neck never looks stretched.

## 9. Mouth, tongue, teeth, cheeks
- Big smile at 22.03: 46 px wide, 44 px high = 0.20 x 0.19 FW. Upper teeth: thin white band, about 10 % of the height. Tongue: pink, lower 35-40 %, with a lighter middle. Rest dark red. Flat top edge with pointed corners, round bottom.
- Frown at 20.90: single line, about 0.12 FW wide, both ends down.
- Talk or "oh" at 13.00 and 33.67: tall slanted oval, 0.11 FW wide, slid to one side with the head turn, teeth only at the upper corner.
- Dip with nearly closed eyes and half-open mouth (21.47-21.57), then full smile by about 21.8: mouth opens during the rise, 0.3 s.
- Tooth-line grin (small, white, closed) at 24.7-24.9 and 54.63.
- Cheeks: outline bulge or puff NOT seen. The jaw outline changes with head angle; no clear stretch with the open mouth could be judged.

## 10. Expressions and effects
- Every eye swap hides behind a blink. Swirl -> star: lids closing 36.63-36.77, closed 36.77-36.83, new eyes open by 36.90-37.0. Head dips at the same time and rises with the new face.
- Swirl eyes: white wobbly spiral on dark iris, small mouth. Three black coils pop beside the ear, 0.13 s in, hold about 0.25 s, blur to grey dots and vanish in 0.07-0.1 s, repeating about every 0.45-0.55 s.
- Star eyes: white 4-point star with yellow edge in the iris. 4-5 yellow stars rise from the jaw to the forehead in about 0.9 s, twinkling in size.
- White glowing eyes with raised brows (44.6-46.5).
- Wink at 48.9-49.5, held about 0.5 s, with head tilt.
- Glasses: fade in above the head 24.97, on the forehead 25.00-25.07, land on the nose 25.10 = 0.13 s. The head keeps dipping to 25.4 as if hit, then smiles. Small, cheap and very charming.
- Heart hands: a small scribbled heart grows on the collar 53.47-53.63. Arms swap within 2 frames: one hand 53.63, both 53.67, pose set 53.70. Hidden by the head dip at the same time.
- Afterwards the hands bob WITH the head: heart 217 px, wrist 198 px, cuff 143 px of travel against head 191 px (r 0.7-0.8, delay 0 to 33 ms). Fingers stay locked in shape but tilt.
- Body form change (adult <-> chibi): 22.23-22.40, 26.4-26.5, 31.4-31.63, 42.7-42.8, 52.3-52.5 s. Each 0.1-0.25 s, by real squash of the body while the head keeps acting. Legs shrink, head stays.

## 11. Decorations
Beret with rim light, 3 hairpins with highlight, scalloped cardigan with cross flowers, thigh bows, big off-centre bow, ring, two-layer frill, collar. Each hanging piece has its own small motion; pins are stiff.

## Could not judge
- Decay of swings after a full stop; tail tip numbers; true head angle; whether the head is tracked or keyed.
- Ear tip travel in head space: template drift, numbers thrown away.
- Mouth opening curve: colour count was disturbed by other red areas, thrown away.
- Sound was muted.
- 006-034s_eyes_mouth_enlarged_overlay_glitch.jpg has strips of another sheet in the middle; the 8 enlarged crops are valid.
- Points in 0543-0576s_heart_tracked.jpg sit beside the named part in places (seeds were off); heart/hand numbers describe the nearby area.
