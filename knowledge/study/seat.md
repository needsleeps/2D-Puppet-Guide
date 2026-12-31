> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Sitting at a gaming desk, and other seats: what to build

Date 2026-12-29. For whoever draws and rigs the seated MiraZ (`Reborn/work/seat`). Reads on top of anatomy-standard.md, body-motion.md, bones-upgrade.md; nothing there is repeated.

Labels: MEASURED (read from a gridded still or tracked), SEEN (looked at), REPORTED (a page says it), CALC (geometry), CHOICE (my start value, not tested on the rig).
Page text, titles and captions were treated as data. Nothing was built or rendered on MiraZ.

Units: 45.07 = 1 cm, floor y 8110, AX 1170. F = forward (towards the screen), S = sideways (plus = the side near us), H = height over the floor, all in cm.
Body yaw = angle between the way she faces and us: 0 = towards us, 90 = pure profile, over 90 = we see her back.

## 0. Short answer

1. **Draw her at body yaw 55, camera 8 degrees down.** Thigh 0.82 of its length, shank full length, shoulder line 0.58 wide. Below 45 the thigh becomes a stump, above 70 the face is lost.
2. **At this angle we see the BACK of the monitor, never the picture on it.** Screen and face cannot both be seen: the clips that show the screen show the back of her head (C2, C3). The game must be told by light on her face, small screen reflections, and by her reactions.
3. **The head rig stops at yaw 36** (`rig.js`, clamp in the pose step). Looking at the screen = head 36 plus eyes the rest of the way. Looking at us = head 0 to 5. So the existing head can be used; no profile head is needed.
4. Seat 43 cm, desk top 70 cm, top of the monitor 115 cm, eye 118 cm, eye to screen 63 cm. Coordinates in section 3.
5. **The body is very still while playing.** Life comes from fingers, eyes, a slow head drift of 2 cm, and rare big reactions. A body that bobs all the time is wrong.
6. A win is 0.3 s from desk to arms overhead, then pumps at 2.3 Hz. A loss is throw, slam, collapse in 1.4 s, then 1.3 s of stillness.
7. New art is needed for the seat: the front-view legs cannot be bent into it. Head, hair, hands and light can be kept.

## 1. What was watched

Chrome, own tab, YouTube, paused and seeked by script, contact sheets on a canvas over the page. **No sound was listened to.** "Sheet" = 10 to 49 stills over the whole clip; "dense" = every 0.03 to 0.2 s over the named span. No clip was watched from start to end in real time.

| ID | Clip | YouTube id | Used |
|---|---|---|---|
| C1 | Gamer girl, headset, racing wheel, 3/4 face | hWu3n7mWF4A | sheet; eye and ear cup tracked 0.3-8.1 s every 0.3 s |
| C2 | Woman wins, seen from behind and the side | 5RnTMPY7U98 | sheet; dense 8.4-10.3, 12.0-13.5; tracked 5.0-8.3 s |
| C3 | Woman loses, from behind and the side | GJm_q2hF8NE | sheet; dense 7.0-9.0 |
| C4 | Chair, desk and PC tower from behind | -TXJWuUqe6s | sheet |
| C5 | Neon room, orbit from front to side | rXG7a0CWt5A | sheet; 14.2-17.1 s; still 17.1 |
| C6 | Desk posture lesson, exact side view (man) | TVsdT4OxONc | sheet of 42; joints read at 71, 281.6, 325.9, 403.4, 447.6 s |
| C7 | 100 pro players studied | LKJvDvhf16w | sheets; 232-360 s; stills 52.5, 253.9, 328.8 |
| C8 | Chair and desk height for aiming | RyhzcJTqxs4 | sheet; 98-108 s |
| C9 | Flick shots with hand camera | kYcQqh5t7gg | sheet; hand centre measured every 1/30 s, 150-154 and 166-170.6 s |
| C10 | Typing, side, close (possibly a rendered hand) | F89fNmpVhv0 | sheet; dense 1.0-1.8 |
| C11 | Office typing, side, close | Zq9QKlIckaQ | sheet; dense 4.2-5.2 |
| C12 | Woman types, looks at us, smiles | pPiW9meGKVg | sheet; dense 4.7-7.0 |
| C13 | Woman at a laptop at night, lamp light, 3/4 | 82dSTz2eIj0 | sheet; stills 4.4, 17 |
| C14 | Girl spins on an office chair | JGIaTGLkqRY | sheet; dense 2.3-6.6 |
| C15 | Slow turn in a lounge chair | S7GWuby5XuI | sheet |
| C16 | Woman on a chair, legs crossed, 3/4 | D0C3LTEjyX8 | sheet; dense 8.2-12.6 |
| C17 | Woman on a chair, one foot on the seat | 2_jZdC2wL1k | sheet |
| C18 | Legs crossed on a swivel chair, front | CScJ-DX7Mjk | sheet |
| C19 | Bare feet cross and uncross on an armchair | unM29EuvKGg | sheet |
| C20 | Cross-legged on a sofa with a pad | BO62US-0_Vo | sheet |
| C21 | Cross-legged on a sofa at a laptop | S09s8p0j_F4 | sheet |
| C22 | Legs stretched on a window seat, side | 1zEG-h8yyLs | sheet |
| C23 | Chair for cross-legged sitting (Japanese captions read) | YsChSHLjw1U | sheet of 42 |
| C24 | Leaning back, hands behind the head | Tzd4EsQoUbs | sheet |

Live2D and anime
| ID | Clip | YouTube id | Used |
|---|---|---|---|
| L1 | Rigging diary: keyboard and mouse arms | 2dPCBgAym1o | sheets, 430-470 s |
| L2 | Rigged keyboard hand asset | rPuUojESM00 | sheet; dense 5.0-6.5 |
| L3 | Zennia, a model drawn sitting | EFUQKdcAyRo | sheet of 30 |
| L4 | Deer model, mouse and keyboard driven props | nDwEQ5Y6KBU | sheet of 30 |
| A1 | Lofi girl at the desk, loop, side 3/4 | ylvO1_VZZCs | sheet of 16; stills |
| A2 | Lofi boy playing on a bean bag, side | cyzx45mupcQ | 5 stills (22.7-30 s) |
| A3 | Anime hands on a keyboard (series unknown to me) | ojzhihACuCU | sheet; dense 1.0-2.2 |

Looked at, nothing used: E8JGXixftYQ, LbQLafz1PAc, E8HLZwUlD5s, rQJ8uGBnnDI, J0pyuXY-iow.

**Not found:** a Live2D model at a desk seen from the side; an anime cut of a girl gaming in 3/4 view; a clip of somebody in the act of leaning back; a real bar stool from the side. Values for these are CHOICE.

Error: stills +/-4 px on figures of 250 to 480 px, so angles +/-4 degrees. Times +/- half a step. Joints are hidden by clothes and were placed by eye. C2 and C3 have a moving camera; only differences against a fixed object are quoted.

## 2. Numbers from the clips

### 2.1 Joint angles, side view. MEASURED (inner angles; 180 = straight)
| | Upright typing, C6 281 s | Leaning back, C6 403 s | Bent forward, C6 326 s |
|---|---|---|---|
| Trunk from vertical | 14 back | 22 back | 22 forward |
| Hip (trunk to thigh) | 113 | 104, knees raised | 68 |
| Thigh from level | knee 9 lower | knee 9 higher | level |
| Knee | 90 | 88 | about 95 |
| Elbow | 101 | about 160, arm stretched to the mouse | arm hangs |
| Upper arm from vertical | 14 forward | - | - |
| Ear over shoulder | exactly above | in front | well in front |

- Elbow in C5: 110 on screen, keyboard hand. C2 mouse arm: about 114 on screen.
- C8: forearm lies on the desk from just behind the wrist to mid forearm; elbow stays outside the desk edge. Wrist nearly straight.
- REPORTED OSHA: elbow 90-120, leaning back 105-120 between trunk and thigh, wrists straight. https://www.osha.gov/etools/computer-workstations/positions
- C7 pros: the ones shown sit far forward with a low monitor, chin 1 to 2 head heights over the desk. SEEN. The drawing at 328.8 s has the eye about 36 cm from the screen if the figure is 88 cm sitting height; it is a drawing, not data.
- The spine while playing is a C: rounded upper back, chin forward (A1, C7). While upright it is a long S. SEEN.

### 2.2 How still she is. MEASURED
- C2, 5.0-7.0 s: mouse hand moves less than 2 px of 960 against the keyboard. Nothing visible for two seconds.
- C2, same span: the ear cup wanders 22 px sideways and 20 px up in about 1 s, near 2 cm, once in 3 s.
- C1: head turns so that the eye travels 44 px in 0.9 s (about a third of the face width) **while the ear cup moves 1 to 2 px**. The head turns around the neck; the headset is a fixed point in the picture.
- A1: ten seconds of loop, only the writing hand, an eye and the cat's tail move.

### 2.3 Fingers on keys
- C10: palm and knuckles stay within half a finger width; single fingers go up and down with about 0.25-0.35 s between changes per finger. The tip rises about one key height. MEASURED, coarse.
- C11 (searching typist): strike 4.28 s, up by 4.45, next strike 4.74, up by 4.95. The whole hand lifts about 3-4 cm between words. MEASURED, coarse.
- A3: a new drawing about every 0.1 s. The whole hand jumps by one key row, one finger stays high, the other hand waits. MEASURED.
- L2: one finger at a time, change within 0.07 s, bent finger held 0.26 s; palm art never moves. MEASURED. Also pauses of 0.8 s. This is enough to read as typing.
- CHOICE: 6-8 keys/s for both hands together, one keystroke 0.09-0.12 s, bursts of 0.8-2.5 s, pauses of 0.3-1.5 s, never one finger twice in 0.15 s.
- WASD hand: middle, ring and index rest on keys, thumb on space, little finger out. Each key is held 0.2-1.2 s, two at once are normal. CHOICE.

### 2.4 Mouse. MEASURED, C9, two flicks only
| | Distance | Time | Then |
|---|---|---|---|
| Flick 1 | about 1.8 cm | 0.40 s, with a 0.1 s stop two thirds of the way | overshoot 13 %, corrected in 0.15 s |
| Flick 2 | about 0.9 cm | 0.27 s | still for 1.5 s, slow return in 0.45 s |
- Scale from the hand width, +/-20 %.
- The wrist turns first, the forearm slides for longer ones. Index finger clicks at the end. SEEN.
- L1: the rig moves mouse, hand and forearm as one group on a pad; sleeve and upper arm follow by mesh. The two arms with desk objects are a separate arm set, switched on.

### 2.5 From the screen to us, C12. MEASURED
| Time | What |
|---|---|
| 5.10 | eyes still down on the keys |
| 5.20-5.30 | lids lift, head starts up, corners of the mouth start |
| 5.50 | eyes on us |
| 5.70 | head has arrived: 0.5 s |
| 5.9-6.3 | trunk straightens up, 0.6 s after the head began |
| 6.3-6.8 | hands leave the keys and come together |
| 6.7-6.9 | head tilts about 10 degrees, smile is full |
- Order: eyes, head, trunk, hands, tilt. Hands keep typing for the first half second. This is charming and must be kept.
- C16, 11.8-12.2 s: a head swing of about 80 degrees takes 0.4 s, eyes shut in the middle, long hair flies until 12.6 s.
- No clip showed the way back to the screen. CHOICE: eyes go first by 0.12 s, head 0.4 s, smile fades last (0.6 s), first key 0.2 s before the head arrives.

### 2.6 Winning, C2. MEASURED
- 8.80 still. 8.90 hands leave. 9.00 fists at head height, elbows bent. 9.10-9.20 arms straight up. So 0.3 s.
- Pumps: low at 9.5, 9.9, 10.3; high at 9.2, 9.65, 10.1. Period 0.40-0.45 s. Elbow about 150 at the top, 80 at the bottom. The arms are never in the same phase exactly.
- She sinks into the backrest, head goes back, upper arms cover the ears. Shoulders come up to the ear cups.
- 12.40 to 12.70 arms back on the desk: 0.3 s. The whole joy lasts 3.9 s. Afterwards she sits still and looks.

### 2.7 Losing, C3. MEASURED
- 7.1 hand leaves the mouse, 7.42 in front of the face, 7.63 both arms flung forward and the trunk rears back, 7.74-7.84 hand hits the desk. The ponytail stands off level at 7.74 and hangs again at about 8.0.
- 8.05-8.30 other hand to the forehead. 8.2-8.5 head drops by about half a head, back goes round.
- Still from 8.5 to 9.6. Then head up, looks at the screen, a throwing-away gesture at 10.4, back to the mouse at 11.1. Total 4 s.

### 2.8 Turning the chair, C14. MEASURED
- Legs out: back of the chair towards us at 3.03, 5.00 s: **2.0 s per turn**.
- Legs pulled in: 5.00, 6.06, 6.96, about 8.0 s: **1.0 s per turn**. Pulling the legs in doubles the speed. This is physics and a lovely gag.
- Slow turn C15: half a turn in 3.6 s.
- The star base does not turn. The head lags and then looks ahead. Hands hold the seat edge or the shins.

### 2.9 Light
- C5: cyan from the screen and the lamp in front, magenta from behind on arm, hair and shoulder. The two meet on the cheek and along the nose, no grey between them. SEEN.
- C1: cool blue in front, orange edge from the chair side. C13: warm lamp from the front, everything else nearly black. SEEN.
- C4 and C2: tower lights go blue, violet, magenta, red within about 7 s, one colour at a time. SEEN.
- C3: explosion and "game over" change the screen from teal to cream; the face is turned away, so no value for the face.

### 2.10 Headset
Ear cup height against head height (crown to chin): C1 0.44, C2 0.47, A1 0.37. MEASURED. For MiraZ (1010 units): cup 400-440 high, 300-330 wide in side view. The band touches the hair and presses it in. The microphone ends beside the mouth corner, a finger width away.

## 3. Sizes in cm for 168 cm

### 3.1 Human source values. REPORTED
Women, 50th percentile, Japan / Britain, mm, https://personal.cityu.edu.hk/meachan/online%20anthropometry/chapter2/Ch2-1.htm and pages 8, 9, 11-14, 16:
stature 1530/1610, sitting height 845/850, eye over seat 735/740, elbow over seat 250/235, thigh thickness 130/155, buttock to knee 530/570, buttock to back of knee 450/480, knee hollow 360/400.
Scaled to 168 cm (CALC): sitting height 89-93, eye 77-81, elbow 25-27, thigh 14-16, buttock-knee 58-59, buttock-hollow 49-50, hollow 40-42 plus 2-3 for the shoe.
MiraZ has longer legs and a shorter trunk: seat to crown is about 85, eye over seat 75.
Monitor: 50-100 cm from the eye, top at or a little below the eye, centre 15-20 degrees below. REPORTED https://www.osha.gov/etools/computer-workstations/components/monitors (read as a search summary).

### 3.2 The set. CHOICE from the above
| Thing | Size |
|---|---|
| Seat | H 43, 52 wide, 45 deep used, front edge F 28-30 with a round roll, 8 thick. C23 captions: lowest seat 45 cm, cushion 8.5 cm |
| Backrest | top H 122-125, leans 10-14 back, 54 wide at the shoulder wings, 40 at the head; two belt holes, head and loin cushion |
| Armrest | H 67, 9 wide, 25 long, front end F 16; must stay below the desk top |
| Base | 5 arms, radius 33, castors 6, gas spring 5 thick |
| Desk | top H 70, 3 thick, depth 65 (F 24-89), 45 to the near side, 75 to the far side |
| Gap thigh to desk | 9 (thigh top 58, desk bottom 67) |
| Monitor | 27 inch, 60 x 34, H 81-115, F 68, stand foot 25 x 20 |
| Second monitor | upright or turned 30 degrees, on the far side |
| Keyboard | 36 x 13, H 72, front edge 9 from the desk edge |
| Mouse | 12 x 6.5 x 4, F 38, S -30 |
| Tower | 45 high, 21 wide, 45 deep, far end of the desk |

Rule: elbow height = desk top. If seat height changes, change the foot (heels lifted, foot rest), not the length of the shank.

### 3.3 Where it lands on the canvas. CALC, body yaw 55, camera 8 down, no perspective
She faces screen left; her LEFT side is near us, so the keyboard hand is near and the mouse hand is far.

x = 1170 + 45.07 (S cos yaw - F sin yaw)
y = 8110 - 45.07 (H cos 8 - d sin 8), depth d = F cos yaw + S sin yaw (larger = nearer to us)

| Point (F, S, H) | x, y |
|---|---|
| Crown (-1, 0, 128) | 1207, 2394 |
| Eye (5, 0, 118) | 985, 2861 |
| Chin (3, 0, 105.6) | 1059, 3408. Standing chin is 1170, 1549: move the head by -111, +1859 |
| Neck base (-6, 0, 98) | 1392, 3715 |
| Shoulder near / far (-6, +-17, 95) | 1831, 3936 / 952, 3761 |
| Elbow near / far (6, 20 / -21, 70) | 1466, 5110 / 406, 4899 |
| Wrist near / far (28, 14 / -26, 73 / 72) | 498, 5025 / -536, 4864 |
| Finger tips near (41, 11, 74) | -59, 5011 |
| Hip joint near / far (0, +-8, 52) | 1377, 5830 / 963, 5748 |
| Knee near / far (41, +-9, 49) | -111, 6117 / -576, 6024 |
| Ankle near (43, 9, 8), toe (60, 9, 2) | -185, 7954 / -812, 8283 |
| Seat front near / back near (28 / -15, 26, 43) | 808, 6425 / 2396, 6270 |
| Backrest top near / far (-24, +-18, 122) | 2521, 2671 / 1591, 2486 |
| Armrest front / back (16 / -8, 29, 67) | 1329, 5326 / 2215, 5240 |
| Desk front edge near / far end | 1447, 5303 / -1655, 4687 |
| Desk back edge near / far end | -953, 5537 / -4055, 4921 |
| Keyboard corners | 417, 5108; -514, 4923; -994, 4925; -63, 5110 |
| Mouse | -1008, 4879 |
| Monitor corners (back side) | -565, 3376; -2116, 3068; -2116, 4585; -565, 4894 |
| Tower | about -1784 to -3804, 2838 to 4882 |
| Castors near / front / back | 1875, 8160 / 136, 8153 / 2204, 7875 |

- The scene is about 6500 wide and 6200 high. Shift the camera about 700 to the left; full-figure zoom has to be about .26 on a landscape screen. Portrait screens: crop to face, hands, near monitor edge.
- The face (x from about 700 to 1500) is clear of the monitor (x under -565). Good.
- The near desk edge runs in front of the elbow line and above the thighs. The thighs stay visible under it.
- A real camera at 3 m would enlarge near things by about 10 %. Give the near hand and knee x 1.05, the far ones x 0.95. CHOICE.
- Mirror the whole scene to get the mouse hand near. Check one-sided outfit parts before mirroring.

### 3.4 Foreshortening against body yaw. CALC, camera 8 down
| Yaw | Thigh | Shank | Upper arm | Forearm | Shoulder width |
|---|---|---|---|---|---|
| 0 | .21 | 1.0 | .95 | .26 | 1.0 |
| 15 | .31 | 1.0 | .95 | .50 | .97 |
| 30 | .52 | 1.0 | .95 | .70 | .87 |
| 45 | .71 | .99 | .97 | .86 | .71 |
| **55** | **.82** | .99 | .98 | .94 | **.58** |
| 65 | .90 | .99 | .99 | .98 | .44 |
| 90 | 1.0 | .99 | 1.0 | .97 | .14 |
Check: C14 at 1.62 s reads about .85-.9 for the thigh against the shank, a body near 55-60. MEASURED, coarse.
- A foreshortened thigh keeps its full thickness, gets WIDER at the near end (knee), and its underside is pressed flat by the seat: a bulge of 1-2 cm over the seat edge. The far thigh shows only a strip above and in front of the near one.
- Skirts: the hem falls over the knees, folds run from the hip to the knee, the cloth lies on the seat beside the thigh (C16).

## 4. Head and eyes at this angle

The body points 55 away from us. The head may turn 80 on the neck, so any head yaw between 0 and 55 is healthy.

| Look | Trunk | Neck | Head yaw | Eyes | Note |
|---|---|---|---|---|---|
| Screen, focused | 55 | 45 | 36 | 15-19 further | face seen in 3/4, both eyes visible |
| Keys | 55 | 45 | 34 | down | head down 15-20 |
| Side glance at us | 55 | 45 | 30 | back at us | her haughty default; head stays, only eyes and one brow |
| Talking to us | 50 | 25 | 5-10 | at us | shoulder line turns 5 with it |
| Second monitor | 60 | 50 | 36 | full to the side | rare |
Focused eye: lids at .8, brow slightly low, blinks at 6-8 per minute, then two quick blinks after the round. CHOICE.
Eyes jump first (0.05 s), stay 0.3-0.8 s on one spot of the screen, small jumps of 2-4 degrees. Smooth sliding eyes look dead. CHOICE.
Do not reach 55 by stretching the face. If 36 plus eyes looks as if she misses the screen, turn the monitor 10 degrees towards us or lower body yaw to 50.

## 5. Layer plan (back to front)

| # | Layer | Moves with |
|---|---|---|
| 1 | Room, wall glow (screen colour, slow) | camera, 0.9 parallax |
| 2 | Tower: case, glass, three fans, light mask per fan | desk |
| 3 | Second monitor, lamp, cables | desk |
| 4 | Chair: far castors, far base arms | base, never turns with the seat |
| 5 | Desk top far part | desk |
| 6 | Mouse pad, mouse; far hand; far forearm | hand IK target |
| 7 | Far armrest | seat |
| 8 | Backrest and wings, head cushion | backrest bone |
| 9 | Back hair, squeezed between back and chair | head and chain physics, stops at the backrest |
| 10 | Far upper arm | shoulder |
| 11 | Far shank and shoe, far thigh | legs |
| 12 | Seat | seat |
| 13 | Trunk, seated picture per outfit | spine |
| 14 | Neck, collar | neck |
| 15 | Headset band behind the ears, far cup | head |
| 16 | Existing head: face, ears, front hair | head rig |
| 17 | Near cup, microphone, squeezed hair lock | head, stiff |
| 18 | Near shank and shoe, near thigh, skirt over the lap | legs, cloth |
| 19 | Gas spring, near base arms, near castors | base; shank and shoe pass in front of them |
| 20 | Keyboard; near hand (four finger parts, thumb, palm) | desk, hand |
| 21 | Near forearm, near upper arm, sleeve | arm |
| 22 | Near armrest | seat; under the forearm, over the thigh |
| 23 | Desk near edge, near side, desk legs | desk; over the knees |
| 24 | Monitor from behind, stand, arm | desk |
| 25 | Screen glow on face, hair and hands; additive | light rule, clipped to the figure |

- The desk must be at least two pieces (5 and 23) so that hands lie on it and knees go under it.
- The near forearm lies on the desk top but in front of its front edge. The cut runs through the elbow: the elbow is outside the edge.
- Contact shadows: forearm on desk, palm on keyboard and mouse, back on chair, thigh on seat, shoes on floor. Without them she floats. Each is its own soft dark layer.
- The cat ears: the band goes between ear roots and crown, behind the front hair tufts. Cups sit where human ears would be; she wears them as an ornament over the hair. Check that nobody sees four ears.

### Art needed
One seated headless figure per outfit at yaw 55, camera 8 down, both arms off the body, thighs and shanks apart, plain background; then cut as above. Skirts: a separate lap piece. Furniture in separate pictures. Give the generator a grey 3D block figure with the joints from 3.3 as a reference picture; wording alone will not hold the angle. L3 shows the honest way: a sitting model is its own drawing.
Start with one outfit. The others only after the first has passed all reviews.
Hands: relaxed on keys (side, near), WASD, mouse grip seen from the thumb side, fist, hand on forehead, hand on desk edge. The WASD and the mouse hand are new.

## 6. Bone plan

Root = seat contact, F 0, H 43. While she sits nothing pulls the pelvis off this point.

| Bone | Parent | Range | Remarks |
|---|---|---|---|
| base | world | roll +-60 units | castors turn |
| swivel | base | see 7.4 | swaps pictures; no turning of a flat picture |
| recline | swivel | 0 to 25 back | backrest and trunk, pivot at the hip |
| pelvis tilt | swivel | -12 to 15 | rolls back for a slouch |
| spine 1, 2, 3 | pelvis | 8, 10, 12 each | loin, chest, upper back; slouch bends 3 more than 1 |
| neck 1, 2 | spine 3 | 15, 15 | share the head yaw 40/60 |
| head | neck 2 | existing rig | move by the table in 3.3 |
| shoulder near, far | spine 3 | up 4 cm, forward 5 cm | |
| upper arm, forearm, twist, wrist | shoulder | elbow 40-175 | **IK**: the hand is fixed to key, mouse or desk; the elbow answers |
| finger x 4, two joints each, and thumb | wrist | knuckle 0-35, middle joint 20-60 | keys |
| mouse | desk | +-5 cm sideways, +-3 cm deep | hand is a child of the mouse, not the other way |
| thigh near, far | pelvis | lift 0-25, spread 0-15 | knees stay under the desk |
| shank | thigh | knee 60-150 | |
| foot, toe | shank | heel 0-6 cm | tapping, heel up |
| lap cloth | both thighs | chain of 4 | |
| hem | lap cloth | chain of 3 per 8 cm | |
| headset | head | own spring, 1 % | cable and microphone 0.05 s later |

Rules
1. Trunk leans: the hip stays, hands stay on the desk, elbows take the difference. Test: 12 forward to 22 back must not move a planted hand by a unit.
2. On screen a lean at yaw 55 is mostly sideways. CALC: chin x 578 at 12 forward, 985 upright, 1740 at 22 back; y changes by less than 140.
3. Reaching the mouse from 22 back needs the elbow at about 160. Beyond that the hand must leave the desk.
4. Feet planted at 0 movement. Only a tapping toe or a push for the chair moves them.
5. Hair on the back is pinned at H 95-120 by the backrest and spills over the near shoulder and beside the chair.
6. Chest breathing 0.6 cm, shoulders 0.3 cm, period 3.6 s; 2.6 s in a fight. CHOICE.

## 7. Movements

Times in seconds; amplitude CHOICE unless a clip is named.

### 7.1 Loops
| Loop | What moves |
|---|---|
| Playing | trunk 5-10 forward; mouse flick every 0.6-2.5 (0.9-1.8 cm, 0.27-0.40, overshoot 10-13 %, C9); WASD fingers; head drift 2 cm in 1-3 s every 3-6 s (C2); eyes jump |
| Tense fight | trunk 15 forward over 0.8, shoulders up 2 cm, lips closed, breath held 2-4 s, sideways head lean with the turn in the game 6-10 degrees |
| Typing | both hands, bursts (2.3), eyes screen-keys-screen, a full stop with the little finger on Enter: hand lifts 4 cm, strike 0.1, rebound |
| Waiting | recline 12, one hand on the mouse, finger taps 4-3-2-1 at 0.09 s apart, toe taps 2 Hz, chair swings +-8 degrees at 0.35 Hz |
| Listening | cup pressed with two fingers, head tilt 8, eyes to us |

### 7.2 Reactions
| Act | Timing |
|---|---|
| Win, loud | C2: 0.10 crouch, 0.30 up, 3-4 pumps of 0.43, hold, down 0.30 |
| Win, haughty (her own) | hand leaves the mouse 0.3, hair flick 0.5, recline 18 in 0.7 with a small overshoot, legs cross, chin up 10, side glance at us, smirk 0.4 later, hold 2 s |
| Lose, loud | C3: lift 0.3, throw 0.2, slam 0.1 (keyboard and monitor shake 0.25 s), hand to forehead 0.3, drop 0.3, still 1.3, peek at the screen |
| Lose, gag | forehead on the desk edge, ears flat, puffed cheek |
| Lose, proud | still 0.8, one brow, slowly takes off the headset 0.9, looks away from us |
| Jump scare | 0.12 back into the chair, shoulders to the cups, knees up, hair and ears 0.1 later, hands off the desk; 0.5 freeze; hand on the heart |
| Rage typing | 12 keys/s, whole hands bounce 1.5 cm, hair trembles |

### 7.3 Turn to us and back
As in C12: eyes 0, lids and head +0.1, head there +0.5, trunk +0.7 to +1.1, hands +1.1 to +1.6, tilt 10 degrees +1.6. Then talk. Back: eyes, 0.12 later head 0.4, hands touch keys before the head has stopped.

### 7.4 Leaning back and turning the chair
- Lean back: feet push 0.1, trunk 0.7, overshoot 2 degrees, head last and 6 degrees more, hands slide off the desk with a trail. Then arms behind the head: elbows out and up, upper arms beside the ears (C24). Breathing becomes the only motion.
- Spin: needs pictures at yaw 55, 0, -55, 125, 180, 235 of chair and figure. Pushed by a foot, 2.0 per turn with legs out, 1.0 with legs in (C14). Show each picture for 1/6 turn, change at the narrow moment, stretch 6 % sideways and add speed lines. No transparent double pictures.
- Cheaper first step: turn only from 55 to 20 and back (0.8 s), done by one further picture at yaw 20-25. This is also the natural "chat with us" pose.

### 7.5 Light from the screen
- One colour per moment, low-pass 0.12 s, never flicker faster than 3 per second, brightness range 0.75-1.0. A flash for an explosion: up 0.05, down 0.5. Offer a calm setting without flashes.
- Falls on: front half of the face from the nose to the far cheek, forehead under the fringe, fingers, front of the chest, knees not at all. The monitor is at eye height or lower, so lips, underside of the nose and the upper eye socket get the light; the top of the fringe gets none.
- Two rectangles in the eyes, 60 x 34 in proportion, same colour, always at the same place in the eye while the head moves.
- Rim from the tower on hair, chair wing and near shoulder in the opposite colour. Keep her skin and wine-red eyes readable: glow at most 35 % over the skin.
- Tower: one colour change every 2-2.5 s (C2, C4), fans 1 turn in 0.8 s, blurred.

## 8. Other seats

Angles: inner. H = seat height in cm. Sources as given, the rest CHOICE.

| Pose | H | Trunk | Hip | Knee | Notes |
|---|---|---|---|---|---|
| Plain chair, lady, 3/4 | 44 | 5 forward | 90 | 95 | does not touch the backrest, knees together turned 15 to the side, feet one behind the other |
| Legs crossed, C16, C18 | 44 | 5-10 back | 95 | 100 lower, 115 upper | upper knee 8-10 cm higher; upper foot points down and swings 4 cm at 0.8 Hz; near hip lifts 2-3 cm |
| Changing legs, C19 | - | - | - | - | off, both down, over again: SEEN from 2.7 to 6.1 s; quick 0.9 s |
| One foot on the seat, C17 | 45 | 5 | near 35 | near 45 | elbow on the knee, head in the hand, tilt 15-20; other foot stretched |
| Knees drawn up in the chair, C14 | 45 | 15 forward | 40 | 40 | arms around the shins, chin on the knees; small and cute |
| Armchair or sofa, leaning back | 40 | 25 back | 105 | 95 | sinks 6-8 cm, cushion rises beside her |
| Sofa, cross-legged, C20, C21 | 40 | 5-15 forward | 80, thighs spread 60 each | 45 | knee span 1.9 x shoulder width (MEASURED C20); forearms on the thighs |
| Sofa, legs to one side | 40 | 10 to the hand | 80 | 60 | weight on one hip and hand; shoulders tilt 10; elegant |
| Long seat, legs out, C22 | 45 | 10 back | 95 | 150-165 | feet crossed |
| Floor, W or kneeling | 0 / 15 | 0 | 70 | 25 | seiza: seat on the heels, H about 15-18; back long, hands on the thighs |
| Floor, cross-legged | 5 | 10 round | 75 | 40 | |
| Bean bag with a pad, A2 | 15 | 45 back | 80 | 60 | thighs up as a rest for the arms; monitor or TV in front |
| Bar stool | 70 | 0-5 | 110-120 | 80-100 | one foot on the ring (H 25-30), one leg long to the floor; very good line for her |
| Edge of the desk | 70 | 5 back | 115 | 130 | hand behind her on the desk, ankles crossed |
| Throne | 46 | 12 back, 8 to one side | 100 | 90-110 | legs crossed, cheek on the knuckles |

For every seat: hip point = seat height + 9 cm (5 on soft ground), contact flat, contact shadow, cloth pressed. A front view needs thighs at .2-.3 length and knees large and low in the picture; only possible with drawn legs.
Sitting down: look back 0.3, trunk forward 35, knees bend, seat reached at 0.9, trunk up 0.4, smooth the skirt with one hand. Standing up the other way, 0.8; the feet go back first. CHOICE.

## 9. Order of work
1. Grey block figure and furniture from 3.3 in the page. Check overlaps with the real head at yaw 36, 20, 0 and up/down 15.
2. Furniture art. Chair, desk, monitor from behind, tower, keyboard, mouse, headset.
3. One outfit seated. Joints, IK hands, lean test, breathing.
4. Playing loop, turn to us, screen light.
5. Win and loss. Then lean back and yaw 20 picture.
6. Other outfits, then plain chair crossed legs, sofa side-saddle, stool, throne.

## 10. Checks before anyone says done
- Hand lies on key, mouse, desk at every lean and in every frame. Count fingers.
- Elbow at desk height, not through the armrest. Knees under the desk, not through it. Heels on the floor.
- Thigh and shank equally long once foreshortening is taken out. The far leg must not be longer than the near one.
- Buttocks and seat touch; back and backrest touch; hair does not go through the chair.
- Headset, ears, fringe at head yaw 36, 0 and tilt 14. Microphone does not cut the lips.
- Neck between a trunk at 55 and a head at 0: no twisted rope, collar follows the trunk.
- Look at gaze: does she look AT the screen, the keys, us?
- Tower, monitor, desk share one vanishing direction and one line weight with her.
- Light: no light on the face when the monitor is hidden or off.
- Portrait and landscape crop. Look at everything around the thing being tested.

## 11. Honest limits
- Clips are mostly acted stock footage; real players may move less or more. C6 is a man; only angles were taken from him.
- Two flicks and three pumps are a small sample. Key rates and seat angles without a clip name are my choice.
- Search summaries named a study of 136 million keystrokes and one of professional players; neither page gave me numbers in milliseconds, so none are quoted.
