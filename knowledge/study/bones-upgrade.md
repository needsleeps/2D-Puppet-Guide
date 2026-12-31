> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Bones and body motion: what to build next

Date 2026-12-28. Topic folder `Reborn/work/bones`. Reads on top of body-motion.md (V1-V13, L1-L3); those clips are not repeated here.
Labels: MEASURED (read from frames or tracked), SEEN, CALC (geometry or physics), CHOICE (my start value, not tested on MiraZ).
Page text and captions were treated as data. Watched in Chrome, own tab, no sign-in, no likes, no downloads. An advert blocked one sheet; it was taken again.

MiraZ sizes used: head top 540, soles 8110, so standing height H = 7570 units = 168 cm. 1 % of H = 76 units. 45 units = 1 cm.

## 1. What was watched

Finished models
| ID | Clip | YouTube id | Used |
|---|---|---|---|
| M1 | "Live2D that can jump", Claire (Himono ch.) | 78OeU90KI9o | sheet; full figure 14-22.6, 28-35.5, 64-68 s; 24 frames each of 31.40-32.90 and 33.95-35.60 on a grid |
| M2 | Hip sway dance, full body rig (Kvxart) | -07ECr-E24M | sheet; 4.0-6.2 and 11.0-13.2 s on a grid; 4.0-6.53 s tracked by colour every 1/15 s |
| M3 | Jiao Yan full body rigging (Maoxy), pelvis section | 1kwaMqSulOY | 44-60 s, 118-154 s |
| M4 | Hand tracking (Malii) | m4Fig7JM3z8 | 3.1-7.3 s; 4.15-5.35 s every 0.07 s |
| M5 | Running, jumping centaur (Kuriki Haru) | 2Lv830DSpyw | sheet; jump 187-196 s |
| M6 | Nagi v17 (Yamada) | HYbDvDUssds | sheet only |
| M7 | Wasteland Explorer (Nyxa) | NhUUWnYpbEk | sheet only, body hardly moves |

Real people and lessons
| ID | Clip | YouTube id | Used |
|---|---|---|---|
| R1 | March on the spot, front | 9wl_AiNhYP0 | 3.60-6.36 s, 24 frames on a grid |
| R2 | Curtsy, 19th century and modern, front and side | 1cIabcX9vWw | sheet; 24.4-27.6 s, 24 frames on a grid |
| R3 | Elegant bow, motion capture actress (Motion Actor Inc.) | khIve0fHUYU | sheet; 0.60-3.90 s, 24 frames on a grid |
| R4 | Standing torso twist | QQMri8bsjy8 | sheet; 4.6-6.2 s, 9 frames on a grid |
| R5 | Idol dance cover, one dancer, fixed camera | kZ8dgWkSyfE | sheet; 48.95-50.35, 120-123, 121.45-122.05 s |
| R6 | Idol dance, slow tutorial | klmGDK6_sS0 | sheet; 11-15.6 s |
| R7 | Royal curtsy | L1N46ZfOXEk | sheet only |
| L4 | Live2D JUKU, correcting a run cycle | ETG8ogk3n14 | 40 stills, captions around 300-340 and 425-530 s. Not listened to |
Sheet only: fpG8kLDM_6M (Elizabethan bow), P-yaD24bUE8 and l83R5PblSMA (squats, side or oblique), rTAt_SBpW38 (moving camera, no measurements).

Error: grid readings +/-3 px on figures of 216 to 306 px, so about +/-1 to 1.5 % of H. Tracked M2 +/-1 px on 505 px, 0.2 % of H, except its chest row, which catches hair and is only good to +/-1 %. Times +/- half a frame step.

## 2. Numbers

### Hip sway, M2. MEASURED (tracked)
| Height on body | Side to side, % of H | In MiraZ units, each way |
|---|---|---|
| Chest | 2.6, opposite to the hips, 0.15-0.2 s late | 100 (weak track) |
| Waistband | 5.9 | 225 |
| Hips | 7.1 | 270 |
| Skirt hem | 9.4, 0.07-0.1 s after the waist | 355 |
| Above the knee | 4.8 | 180 |
| Shin | 2.1 | 80 |
| Feet | 0 | 0 |
Period 0.93 s (1.07 Hz). Head nearly still. The body is an S that changes sides, not a leaning stick.

### Dance accents, R5. MEASURED
- One beat 0.35 s. On the beat the head drops 4.4 % of H and the waistline tilts about 10 degrees, other way on the next beat. The loaded knee opens outward and sinks, the other leg goes straight. The skirt always swings the other way.
- Fast arm hit: both arms from an open V to over the head in 0.20 s (49.79-50.0 s), hands blurred in the middle frames.
- Small hop: dip 1.5 % of H (0.07-0.1 s), air 0.2 s, head up 5 %, toes up about 2 % and pointing down, feet land apart, waist sinks 3.7 % 0.1 s after landing, settled 0.1 s later.

### Jump, M1. MEASURED
- Air time 0.33 s. Head up 12 % of H, soles up 7 %; the rest is the body and legs becoming longer. Gravity check: g t^2 / 8 for 0.33 s = 13 cm = 8 %. The model is honest.
- In the air the legs open, the feet hang, sleeves lift and are widest at the top, the skirt becomes narrow going up and wide after landing.
- The dip before is small there (about 1.5 %). MiraZ should use more.

### March on the spot, R1. MEASURED
- Foot up in 0.60 s, down in 0.48 s, one leg 1.1 s. Foot rises 26 % of H, knee 31 %. Head moves less than 1 %.
- Seen from the front the thigh nearly vanishes (it points at us), the shin keeps its full length and hangs straight below the knee. The knee does NOT travel sideways. The shoe is seen from above and gets longer, toe down. The opposite arm bends up.

### Curtsy, R2. MEASURED
- Down 0.7-0.85 s, lowest moment 0.15-0.3 s, up 0.7 s. Head down 21 % of H, waist 11 %, hem 15 %. Chest bows: neck to waist looks 0.68 of its length, a lean of about 47 degrees. Eyes go down before the knees bend (0.4 s).
- Hands hold the skirt out to the sides. One foot is behind.

### Bow, R3. MEASURED
- Foot leaves at 1.60, chest goes at 1.65, bottom at 2.2 s, hold to 2.95, up in 0.6 s. Top of the head down 24.5 % of H. From about 30 degrees on we see the crown, not the face. Arms open first and close last.

### Waist twist, R4. MEASURED, angles rough
- Chest turned about 60-70 degrees, hips follow about 30: the hip width falls to 0.84. The hips take about half, never zero. Head moves 5 % of H to the side. The knee on the far side bends inward. Folds run diagonally from hip to opposite shoulder.

### Fingers, M4. MEASURED
- Fist: little finger starts, then ring, middle, index, about 0.07 s apart; the thumb is last. Closing 0.45-0.55 s, opening 0.14-0.2 s. The two hands differ by 0.1-0.2 s. While the forearm swings, the wrist trails about 10-20 degrees (SEEN).

### Lesson L4 (captions, paraphrased)
Bend the knee clearly when a foot carries weight; do not hold every key the same length; a pose that floats too long turns a run into a skip.
M3 shows body, upper body and pelvis as separate channels whose sign can be reversed against each other (SEEN).

## 3. The present model, honestly

Measured by `work/bones/qa/probe.cjs` on the frozen page `work/base/MiraZ.html` (same rig.js and acts.js as app). Raw: `qa/probe-before.json`. Pictures in `work/bones/qa/`.

| Point | MiraZ now | Seen in good motion |
|---|---|---|
| Crouch, pelvis down | 210 units (2.8 % of H) | 8-11 % |
| Curtsy, pelvis down | 130 (1.7 %) | 11 % |
| Bow 1 / 1.7, chin down | 253 / 440 (3.3 / 5.8 %) | 24.5 % for a full bow |
| Hips against chest, "sassy" | pelvis -115, chest -114, head -119: one block | chest opposite, head still |
| `sway` size 1 | 68 each way (0.9 %) | 3.5 % each way |
| Twist 18 | chest moves about 28 units against the pelvis (0.6 cm) | about 150 units for 20-25 degrees (CALC) |
| Foot lift q 1 / 1.3 | 300 / 390 (4 / 5 %), knee pushed 121 sideways | 26 %, knee 0 sideways |
| Jump size 1 | 220 at any speed (4.9 cm) | 610 in 0.33 s |
| Planted foot | slides 24-34 in left / sassy / crouch, 41 worst in 60 acts | 0 |
| Arm, 5 % / 90 % of the way | 0.27-0.35 / 0.65-0.83 s; even a 318 unit tap needs 0.55 s | hit in 0.2 s |
| Overshoot of the wrist | 0.000 in all seven moves | 3-5 % |

What the pictures show
1. `s2_stance_now.jpg`: twist cannot be told from standing. Bow looks like a short neck. Crouch looks like a slightly shorter girl; no knee bend. In the deep bow the sleeve caps stick up above the vest shoulder.
2. `s3_motion_now.jpg`: jump and march are readable only when frames are compared.
3. `s6_acts_now.jpg`: "hip sway, hands up", "hug knees" and "curtsy" lose their idea; only arms and face act. The long red dress sinks over the shoes.
4. `s7_ghost_now.jpg`: a second pale hand is visible for 3-4 frames (0.467-0.50 s) when a relaxed hand becomes a picture. Picture to picture is a hard swap without a ghost.
5. `s8_elbow_now.jpg`, NEW fault, very visible: between about 80 and 125 degrees of elbow bend the sleeve becomes a ball with a spiral. Worst in o_rofan (gold and red whirl at 0.5-0.6 s); torn outline in o_navy, o_modern and o_knit. Each forearm raise crosses it.
6. `s4_hands_now.jpg`: "limp" is lost in the cuff when the forearm points up; the cup hand arrives late and the relaxed hand crosses the chest before it.
What is already good: end poses of the arms, the elbow at full fold, faces, light, no arm stretch.

## 4. Rules chosen
1. Pelvis first, chest answers late and the other way, head stays calm. Never one x offset for everything above y 4300.
2. Lowering the body is paid for by knees: shorten thigh and shin, never only slide the trunk.
3. Things that point at us get shorter and a little bigger. From the front a lifted knee goes up, not sideways.
4. Planted foot 0 units. Heel may lift, toe stays.
5. Air time decides height: 5520 x t^2 units.
6. Snap only where a key asks for it. Everything else stays soft.
7. Hands swap in one frame at top speed, narrow at that moment, no transparency.
8. Old act values keep sign, order and meaning. Only what they look like grows. A hand on face, chest or hip is anchored to that part, not to the shoulder.

## 5. Upgrades in order of visible gain

All target values are CHOICES built on section 2, untested on the drawing.

### U1 Two-bone legs with foreshortening (rig.js legW, hips)
- Joints: hip y 3720, knee 6035, ankle 7650, taken from the leg drawing per outfit; thigh 2315, shin 1615.
- Solve thigh angle a and shin angle b from the pelvis drop D: 2315(1-cos a) + 1615(1-cos b) = D and 2315 sin a = 1615 sin b. Check: D 800 gives a 30, b 46 degrees, thigh 0.87, shin 0.70. Keep a small table, do not iterate per point.
- Visible drop from old hy: D = hy x (1 + 2.2 sm(40,220,hy)) for hy > 0. So 40 -> 40, 130 -> 273, 210 -> 668, 270 -> 864. Set STAND.curtsy hy 170 (473) and add bow .8. Library acts use hy up to 270; nothing goes past 11.4 % of H.
- Knee wider by 6 % x sin a, 40-90 units out (curtsy, crouch) or in (shy), sign from kL/kR as now. Remove the foot term `-34*sm(6900,7700,y)`.
- hy < 0 (tip): heel rises 1.6 x |hy|, toe line y 8050 fixed, shoe 8 % longer.
- Skirts: hem follows 0.45 D, spreads 4-6 %, never lower than y 8110. o_rofan and body have no drawn thigh (leg art starts at 5568 and 6498), so there the skirt front must show the knee: a bulge of 60-90 units at y 5200-5900.

### U2 Elbow without the spiral (deformBody, armMesh)
- Cause (from the code, not yet proved by a change): while kk is between 0 and 1 the inner points turn by a mix of w2 and the hard split, so the picture is wound around the joint.
- Use the two solid halves from the start: rotation 0 or 1 per half, round caps, seam on the bisector; blend only the cap width with kk = sm(35,80,|e|). Show the lower half over the upper from 40 degrees. If a blend stays, limit the winding to 25 degrees.
- Test at 0, 30, 60, 80, 100, 125, 150 degrees in all 12 outfits. Pass: no spiral, no gap wider than 2 px at zoom .8, sleeve width at the joint 0.95-1.1 of rest.

### U3 Three-part spine (torso, hips, poseTargets, STAND, RHY)
- Weight of hx by height: foot 0, shin 7000 .30, knee .68, pelvis 1, waist 3050 .83, chest 2400 .55, shoulder .45, head .45-.55. For a held stance the head stays over the standing foot side.
- Add chest offset `cx` (lateral, own spring w 9, z .6, about .15 s late). RHY.sway: pelvis 150 a, chest -45 a, tilt 5 a. a 1.6 gives 240, 3.2 % of H, close to M2. groove: hx 190 a, tilt 7 a, dip 120 a per beat.
- Tilt: sassy pelvis 6, shoulders -4, head +2 degrees; left/right 4 / -2.5 / +1.5; accents up to 10.
- Smooth S: use one cubic through pelvis, waist, chest, neck. No step larger than 1.5 degrees between mesh rows.

### U4 Bow and lean with depth (torso, headSetup)
- bow 1 = 32 degrees, 1.7 = 48. y = 3500 + (y-3500) cos; width x (1 + .06 at the shoulders, .09 at the head) for bow 1. Remove `P.bow*250*c`.
- Targets with the present hy and head slide: chin down 375 / 795, shoulders 245 / 535 (CALC, was 253 / 440 and 133 / 248). Do not go past 48 degrees: we have no crown drawing, and at 60 the face would need one.
- Negative bow: chest up and wider 1.5 %, chin 40-60 higher, chest line opens.
- Sleeve cap: blend the arm mesh with bodyW where w1 < 1, so cap and vest shoulder share the same movement.

### U5 Readable chest turn (torso, armPoint, draw order)
- Treat tw 18 as 24 degrees. Chest as an elliptic tube, half width 610, half depth 380: centre moves 155, far shoulder width .84, near .97. Pelvis follows .4 of the angle, .1 s later. Waist rows between them shear, which gives the diagonal folds.
- Far arm joint 60 in and 20 up, drawn behind the chest edge; near arm 40 forward (length x 1.03). Far knee 50 inward.

### U6 Speed per key and living arrival (setArm, applyKey, SPR)
- New key `q`: 0 soft (today), .5 brisk, 1 snap. At 1: base wait .02, elbow +.02, wrist +.045, d .16-.22 up to 1900 units, longer moves at least .28; wind-up .08-.10 s of 6-8 %; then overshoot 5 % and settle in .18 s. Goal: 90 % at .22 s for up to 1900 units, .32 s for 3400.
- For all keys add the target speed to the spring (t + 2 z v / w). CALC: removes about .10 s of lag at w 15, z .74 without making the move harder. Then default 5 % at .18-.22 s, 90 % at .55-.70 s.
- Default overshoot 2-3 % through the wrist only. The checker limit of 19000 units/s must become 36000 for q 1 keys and stay for the rest.
- Do not add `q` to old acts automatically. Candidates: snaps, punches, slaps, pointing.

### U7 Hand change without ghost, props upright, limp (handStep, deformBody, drawArm)
- Swap in one frame at the highest wrist speed (u .45-.55). Alpha always 1. In the .05 s before and after, squeeze the hand across the fingers to .72 as if it turned edge-on. The arm's own hand is cut in the same frame, not faded.
- If the arm hardly moves (D < 14) give a wrist flick of 12 degrees, .12 s, and swap in the middle.
- Prop hands: hand angle = mix(forearm, world upright, .9) from the first visible frame; tolerance 8 degrees for tea, 15 for rose, mic, lolly, phone. Cover the wrist by the cuff; if the wrist bends over 60 turn the elbow target, not the cup. With that the prop can appear at u .45 instead of .7.
- limp: when the angle between hand and forearm passes 90 draw the hand in front of the cuff and move its root 70 units out along the forearm. Pass: at least 80 % of the hand picture visible in up/limp and claw/limp in o_navy, body, o_rofan.

### U8 Finger bones (armMesh for relaxed hands, buildHands for the 30 pictures)
- One JSON with root, middle, tip per free finger. Mesh cell 30 -> 15. Weight by the nearest finger tube, bend adds along the finger, palm 0, neighbour fingers take .3 of it.
- Free fingers: wave, stop, cover, claw, laugh, offer, chest, cheek, limp, peace, three, ok, rock, point, hush, tea. Fists and grips (fist, paw, beckon, mic, phone) only breathe 1 degree.
- Range +/-10 degrees per joint, spread +/-6. More than 14 needs new drawings: a real fist cannot be made from the open hand.
- Trail: each finger answers the wrist speed, .03, .05, .07, .09 s late from index to little, up to 9 degrees; arrival opens 4 degrees and comes back in .25 s. Idle 1.5 degrees at .11-.23 Hz, each finger its own phase, left and right different.

### U9 Foot lift, step, jump (legW, RHY.march, stomp, jump)
- q 1 = thigh angle 50: knee up 830, foot up 830 (11 % of H); q 1.3 = 62: foot 1230. Sideways 0-25. Shoe x 1.2 long and .88 wide, toe down. Standing hip moves 90 over the planted foot .13 s before the lift; lifted side of the pelvis up 3 degrees.
- One step: up .28, down .22 s, landing with 60 units of knee give. march default .9 steps/s per leg pair; above 1.6 beats reduce height by 1/f.
- New `step`: foot moves 150-220 sideways along an arc 250 high in .30 s, then the other joins. Needs per-foot x offset; both feet must return to 0 before an act ends.
- Jump: height = 5520 x air^2. Size 1 at f 1: dip 300 in .25 s, air .33 s, 600 up, legs stretch 200 (soles 600, head 800), landing sink 320 in .12 s, one rebound of 60, still after .45 s. At f 2 or more the air share grows to .5 of the beat: air .25 s, height 345. Arms get +12 degrees of lift at the top .06 s late, hair and skirt are left to physics.

### U10 Shoulders, forearm ends, idle
- Clavicle: the shoulder joint rises 60 at arm 90 and 110 at 160 degrees and moves in 40 and 90; neck and collar 0. The code already has uL/uR (88 + 70), so only the inward part and the joint need work.
- Forearm twist: spread it from elbow 0 to wrist 1 over the last 60 % of the forearm; no point of the cuff narrower than .9.
- Idle: weight drift 14 units, change of leg 12-25 s with 1.1 s duration, shoulders +/-6 units out of step, chest .1 s behind the pelvis.

### Anchors, needed by U1-U5
poseTargets already moves a hand at the face with yaw, pitch and roll. Extend it: anchor head (to y < 2150), chest (2150-2800), pelvis (> 2800, x < 900). Correction = movement of the anchor point minus movement of the shoulder, then solve() again. Without this a deeper bow takes the hands off the face.

## 6. Order of work and tests
1. U2 and U7 (bugs, no change of meaning). 2. Anchors, then U1, U4, U3, U5 one at a time. 3. U9. 4. U6. 5. U8. 6. U10.
- `PG=<page> node work/bones/qa/keep.cjs OUT.json work/bones/qa/keep-before.json`: 60 acts (10 per file) in body and o_modern, compares the wrist with the nearest of head, chest, hips; also planted foot slip. Run twice on an unchanged page it reports 0 differences. Pass: only intended lines over 60 units, slip under 3. The acts are read from app/lib, so if a writer changes a file, record a new "before" from work/base first.
- It measures wrist positions only. It does not see torn cloth, layer order or beauty: look at side-by-side strips (`qa/strip.cjs`) as well.
- `PG=<page> node work/bones/qa/probe.cjs OUT.json` for the table in section 3.
- app/rig.js and app/acts.js were changed by another worker during this study. Afterwards work/bones/app held the same two files as app. Compare again before merging. Pictures s1, s2, s3 and s6 were made before that change, s4, s7, s8 and all numbers after it.

## 7. Not done
- No upgrade was built or tested. The cause given in U2 is a reading of the code.
- No sound was used. No Bilibili clip was opened this time; the Chinese search ran on YouTube only.
- No clip of a haughty walk or a slow motion walk was measured. Foot roll and heel lift values are CHOICES.
- Volume loss at the knee could not be judged: the knee does not bend yet.
- Before pictures of all 60 acts were not rendered; only the numbers were recorded and five acts were looked at. Renders were looked at in 8 of 12 outfits, 6 hair styles and 7 lights, at small to medium size.
