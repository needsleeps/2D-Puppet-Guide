> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Body motion: arms, elbows, hands, hips, legs

Date: 2026-12-28. For whoever animates the MiraZ body. Head turns are in youtube.md and are not repeated.
Page text was treated as data only. Nothing was downloaded from YouTube.

Labels
- MEASURED: tracked points or a gridded still, read here.
- SEEN: looked at, not measured.
- REPORTED: a source says it (URL). "(summary)" = I read only a search summary, not the source itself.
- GUESS: my inference or a tuning start value. Not tested on the MiraZ rig.

Units: SW = distance between the two shoulder joints. Arm elevation = angle of the upper arm away from hanging straight down (0 = down, 90 = horizontal, 180 = up).

## 0. Short answer

1. The body moves first, the limb follows, the hand is last. In a real model with a tracked weight shift the chest started 0.13 to 0.15 s before the foot left the floor, and the far hand reached its extreme 0.32 s after the shoulders.
2. An arm is three rotating links plus a moving shoulder. The hand path is therefore an arc. If the shoulder point stays nailed while the arm goes up, it looks like a doll.
3. In front view an elbow bend is mostly depth. The forearm must get SHORTER on screen, not only rotate.
4. Professional models do not draw every arm pose by deformation. They keep separate arm art per pose family, cross-fade it in 0.13 to 0.3 s, and let that whole arm follow the body afterwards.
5. A foot is either planted (exactly 0 movement) or in the air (about 0.3 s). It never slides.

## 1. How the videos were measured

- Paused, seeked by script, drawn as contact sheets over the page, screenshotted. V1 and V2 were also tracked every 1/30 s by normalised patch correlation in page memory. Points below a score of 0.6 were flagged and are only quoted with a warning.
- Timing error about +/-0.03 s. Position error about +/-3 px tracked, +/-8 px read from grids. V5 repeats frames (about 15 different pictures per second), so its times are +/-0.07 s.
- Showcases exaggerate. Use order and ratios; reduce amplitude for an assistant.

| ID | Video | URL id | What was used |
|---|---|---|---|
| V1 | Iceypuffs full body (tobi-does-draws) | S9BykOyDaH0 | Sheet of 56, legs 29.4-37.4 s, arms 37.6-53.2 s, full figure 53.6-65 s, tracked 31.4-32.2, 43-45.2, 53.5-55.6 s |
| V2 | Coco Fragaria full body (Arazuki) | rhq2ItKhA3Q | Sheet, wave tracked 1.0-3.17 s, camera and pen arms 32.4-41 s |
| V3 | Nagi full-body motion, 3D bone v2 (Takuma Yamada Apps) | VTFXIWti9cU | Sheet, wave 14.6-17.6 s, present and bow 18.9-26.4 s, weight shift 27.6-31 s on a grid |
| V4 | Same motions with bones drawn, front and top view | XgNwtm3Doa4 | Wave 14.9-17.4 s, present 19.1-22 s, bow 23.5-26.4 s, bone grid at 16.4 s |
| V5 | Fist pump and bye-bye, whole arm (Hide) | UJiR_jzWAxo | Sheet, 4.4-6.75, 7.7-12.6, 14.1-17.1 s, gridded stills |
| V6 | Very high range arms and hand tracking (Himono ch.) | 3kU8iqMt1KM | Sheet, 152-211 s, shoulder grid 156.2-158.9 s, legs 98-110 s |
| V7 | Mimisha 2.0 (Maoxy) | 09UC_NanEks | Sheet, foot on skull 13.4-14 s, hands 78.8-106.4 s |
| V8 | Jiao Yan full-body rigging (Maoxy) | 1kwaMqSulOY | Sheet, hand poses 24.4-36.4 s, stances 45-58 s, reversed body axes 120-152 s |
| V9 | Saida Aisu | hm4ju4z6RbM | Sheet, card arm 24.7-28 s |
| V10 | Full body art + rig (Vtuber Graphic) | RMCMymEbqlo | Sheet, arm sets 17.8-27.4 s |
| V11 | Hand Tracking (Malii) | m4Fig7JM3z8 | Sheet, fingers 3.2-7.2 s |
| V12 | Dance cover animated in Live2D (Sync Kage) | loLJWUL5oNg | Sheet, 2.2-9.8 and 12-24 s, figure is small |
| V13 | Full body, juice pack arms (kizuo22) | Om__xqm6h6Q | Sheet only |
| L1 | Live2D JUKU animation lesson, "happy" motion | J3WES15o7b4 | About 56 stills with on-screen captions. Not listened to |
| L2 | Live2D JUKU high-range arm digest | kGPdqdbNnP8 | 16 stills with captions |
| L3 | Soft arm swing lesson (Kinutamayu) | UUPNAlTIOSA | About 58 stills with captions |

Overview only, no useful limb motion: OfRSRxRwO5o (arms at rest behind a panel), NpXap_5rojk (head), xUORZByE1qs (popcorn and sign arms), 88yTMD5MGKI (body bob). Searches used: `showcase live2d`, `Live2Dの作例紹介`, `展示 Live2D`, plus two of my own for arms.

## 2. Weight shift, hips, legs, feet

### 2.1 V1 full figure, 53.5-55.6 s. MEASURED
Figure about 880 px tall without ears.

| Event | Time |
|---|---|
| Chest starts sideways | 53.57 |
| Free foot (screen right) starts to lift | 53.70 (0.13 s after the chest) |
| Hands start to follow | about 53.73 (0.17 s after the chest) |
| Free foot has landed closer in | 54.10 |
| Other foot starts, lands wide | 54.07 to 54.37 (0.30 s) |
| Chest at 90 % / at rest | 54.27 / about 54.45, then a slow 3 px drift for 0.5 s |
| Trailing hand at 90 % | between 54.5 and 54.9, noisy track (0.2 to 0.6 s after the chest) |
| Return: chest leaves / foot lifts | 55.07 / 55.22 (0.15 s) |

- Travel: chest 84 px (0.095 of height), waist about 51 px (0.6 of the chest), leading hand 54 px, trailing hand 45 px, planted foot 0 px. The waist track jumped in the middle; only its end value is used.
- The two feet take turns. One lands, then the other leaves.

### 2.2 V1 single step, close up, 31.4-32.2 s. MEASURED
- Foot moves 242 px (0.9 of a shoe width) with an overshoot of 12 px (5 %) that is gone 0.14 s later.
- In the air 0.27 to 0.30 s. Highest point 98 px (about 0.4 shoe width) at 0.13 s, a little before half time.
- Path is an arc: up fast, across, down. The other shoe stays within the tracking error.
- The trouser leg widens and tilts from the hip; the hem swings after landing. SEEN.

### 2.3 Quiet weight shift, V3 27.6-31 s. MEASURED on grid
- Ribbon range about 26 px on a 840 px figure = 3 % of height. One full left-right-left takes about 2.8 s. Feet do not move, knees move less than the hips.
- This is the right size for idle. The V1 size (9.5 %) is for accents.

### 2.4 Other leg facts
- SEEN V8 45-57 s: stance variants (legs together, apart, one knee in) are parameters on the same art. Feet stay on the same spot while the torso sways. Captions name upper body X, Y, Z, lower body Z and pelvis as separate, switchable reversed axes.
- SEEN V6 104-110 s: raising a leg sideways tilts the pelvis and moves the standing hip over the standing foot. The lifted foot points down.
- MEASURED V7 13.52-13.65 s: standing leg to foot-on-skull is a cross-fade of about 0.13 to 0.17 s between two leg drawings, while the new leg is already moving. The other leg does not change. The cape keeps swinging until about 13.95 s.
- MEASURED (earlier note, bilibili.md): hips and knees can go opposite to the chest, shoe 0.
- SEEN V12: each jump is squat, up, land, squat. One jump: on the floor at 4.13, in the air at 4.26 and 4.39, down at 4.52 s, so under 0.4 s.

### 2.5 Sources on standing
- REPORTED: during long free standing one postural change comes about every 20 s. Most common is the fidget (out and back), then the shift, then slow drift. Working limits: shift at most 5 s wide, fidget at most 4 s, drift at least 60 s. https://bmclab.pesquisa.ufabc.edu.br/pubs/pmcvii.pdf
- REPORTED: same chapter counts a transfer when more than 25 % of body weight moves to the other leg.
- REPORTED (summary): one leg may carry over 80 % of body weight in long standing. https://stacks.cdc.gov/view/cdc/224979
- REPORTED: centre of pressure speed in young adults, eyes open, 9.2 +/-1.6 mm/s in total, 6.4 forward-back and 5.2 sideways (women). https://pmc.ncbi.nlm.nih.gov/articles/PMC10170532/
- REPORTED (summary): body sway sits below 0.5 Hz; the 0.5 to 5 Hz part is small corrective force. https://www.biomed.cas.cz/physiolres/pdf/57/57_957.pdf is one of the result pages; the exact page was not verified.
- I found no source with sway size in millimetres that I could read. 3 to 6 mm at the hip is a GUESS.
- REPORTED (summary): normal sideways pelvis tilt, median 2.0 degrees, 95th percentile 5.6 degrees in plain standing. Probable source, not opened: https://jeo-esska.springeropen.com/articles/10.1186/s40634-023-00613-z. No measured value for contrapposto was found.
- Contrapposto rule (art practice, GUESS on numbers): hip rises on the standing leg, shoulders tilt the other way, spine makes an S, head tilts back toward level. Start with pelvis 5, shoulders -4, head +2 degrees.

## 3. Shoulder

### 3.1 Anatomy
| Fact | Value | Source |
|---|---|---|
| Glenohumeral : scapula, whole raise | 1.7 : 1 (dynamic), classic 2 : 1 | REPORTED McClure 2001 https://pages.uoregon.edu/biomech/obl/articles/2001_mcclure_jses2001.pdf |
| Scapula upward rotation, arm up to about 147 | 50 +/-4.8 degrees | REPORTED McClure 2001 |
| Clavicle elevation | about 10 degrees (McClure); 11 to 17 degrees, so +6 (bone pins) | REPORTED McClure; Ludewig 2009 https://pmc.ncbi.nlm.nih.gov/articles/PMC2657311/ |
| Clavicle retraction | about 20 (McClure), 16 (Ludewig) degrees; starts after about 25 degrees of arm elevation | REPORTED |
| Clavicle long-axis roll | 31 degrees | REPORTED Ludewig |
| First 30 degrees | mostly the ball joint, scapula nearly still ("setting phase") | REPORTED (summary) https://ouhsc.edu/bserdac/dthompso/web/namics/scapryme.htm |
| Going down | same path within about 5 degrees | REPORTED McClure |

- Derived: with a clavicle of about 0.45 SW, +6 to +10 degrees lifts the joint centre about 0.05 to 0.08 SW. The scapula turning adds a little.

### 3.2 What good models show
- V6 arm down to arm about 160 degrees. MEASURED on grid: the outer shoulder contour goes from (625, 485) to about (665, 455). That is 30 px up and 40 px inward, with SW about 190 px: 0.16 SW up, 0.2 SW in. The contour moves more than the joint because the deltoid bunches. The armpit opens and its line rises. The neck slope shortens. At about 100 degrees the lift is roughly half.
- V5 sleeve. MEASURED: the upper sleeve line at x = 620 goes from y 480 to 385 when the arm passes horizontal; the collar edge stays within a few px. So neck and collar stay, the sleeve cap rises.
- V1 body lean, extreme. MEASURED: the shoulder line tilts to about 11 degrees; one shoulder goes up 71 px while the other goes down 21 px.
- V4 is a counter-example: its shoulder points stay fixed while the arm lifts. MEASURED. It still works because its arm never goes above horizontal. SEEN.

## 4. Arm, elbow and the hand path

### 4.1 Proportions, V4 bones at rest. MEASURED
Upper arm 0.84 SW, forearm 0.91 SW, hand 0.54 SW. At rest the upper arm is 6 degrees out and the forearm 14 degrees out, so the elbow line breaks by about 8 degrees even with a hanging arm. Straight sausage arms are wrong.
- REPORTED (summary): elbow carrying angle about 13 degrees in women, 10 in men; studies disagree on the sex difference. https://pmc.ncbi.nlm.nih.gov/articles/PMC3355210

### 4.2 Foreshortening, V4 wave at 16.4 s. MEASURED
- Upper arm on screen 76 px against 113 at rest (0.67): it points about 48 degrees toward the viewer. Forearm 74 against 123 (0.60).
- So a natural wave beside the shoulder has BOTH segments shortened. Rotating full-length segments pushes the elbow too far out and the hand too high.
- Formula: screen length = L x cos(depth angle).

### 4.3 Order inside one arm
| Gesture | Order | Label |
|---|---|---|
| Wave up, V4 | arm drifts out 15.0-15.3, elbow lifts to the side and stops 15.6-15.9 with the forearm hanging, forearm unfolds 16.0-16.35, palm opens last | MEASURED from bones |
| Present, V4 | arm out 19.25-19.7, hand tucks toward the body 19.9-20.0, forearm opens outward 20.05-20.35, palm turns up during opening, hold to 20.85, retract to 21.7 | MEASURED |
| Fist pump, V5 | elbow bends first and the hand travels out sideways (4.65-4.85), then the upper arm swings up (4.85-4.95) | MEASURED |
| Bow, V4/V3 | hands start inward 23.65, torso 23.85, lowest 24.6-24.9, hold to 25.25, torso up by about 25.7, hands home 26.0 | MEASURED |
- So "shoulder first, hand last" is the default, but an elbow-first lift is also natural. What was never seen is all joints starting and stopping together.
- REPORTED L1 captions (1430-1710 s, paraphrased): move basically from the upper arm; add a small opposite move before the main move; the upper arm may start later and overtake the forearm; a wrist that is dragged along makes it soft; small timing offsets make the nuance.
- REPORTED: shoulder muscles switch on about 160 ms before a pure elbow bend, 10 ms before the elbow muscle. The upper arm braces first. https://www.biorxiv.org/content/10.1101/115675v1.full.pdf
- REPORTED (summary): in reaching, the elbow-shoulder relation is repeatable and does not depend on speed, while the wrist varies freely. Lacquaniti and Soechting 1982, https://pmc.ncbi.nlm.nih.gov/articles/PMC6564198 (page not opened). So drive shoulder and elbow from one curve with a small offset; give the wrist its own timing.
- REPORTED (summary): in standing, leg and trunk muscles start about 100 ms before a fast arm raise. https://link.springer.com/article/10.1007/s00221-020-05751-9

### 4.4 Path and speed
- V5 pump. MEASURED: 0.35 to 0.38 s from hip to overhead. SEEN: the hand swings out beside the body first, then up: a wide arc.
- Point-to-point reaches in free space are almost straight with a bell-shaped speed; the ratio of peak to mean speed is about 1.87. REPORTED (summary) Flash and Hogan 1985, https://pmc.ncbi.nlm.nih.gov/articles/PMC6565116
- Minimum jerk: s(u) = 10u^3 - 15u^4 + 6u^5. Peak speed 1.875 x average at half time; 1 % done at 10 % of the time, 10 % at 25 %, 50 % at 50 %. This is mathematics.
- Curves: speed = K x curvature^(-1/3), the "two-thirds power law". The hand slows in tight bends. REPORTED (summary) https://www.ece.uvic.ca/~bctill/papers/mocap/Lacquaniti_etal_1983.pdf. The exponent changes with the shape, so treat it as a guide.
- Straight or arc? Small reaches in front of the body: nearly straight, bow of 5 to 10 % of the distance. Raises and swings where the elbow stays bent: arc. GUESS on the percentages.
- Fingers: REPORTED (summary): the hand is widest at 60 to 70 % of a reach, wrist speed peaks at 40 to 50 %. https://pmc.ncbi.nlm.nih.gov/articles/PMC2077906 is one of the pages. So shape the hand during travel, finish it just before arrival.

### 4.5 Drag when the body sways, V1 43-45.2 s, bare arms. MEASURED
| Point | Sideways travel | Reaches its extreme |
|---|---|---|
| Shoulders | 250 px | 44.03 s |
| Chest button (weak track) | about 280 px | 44.08 |
| Waist knot (weak track) | about 200 px | 44.15 |
| Elbows | 180-184 px | 44.02 |
| Near hand | 205 px | 44.03 |
| Far hand | 138 px | 44.35 (0.32 s late) |
- The far hand first kept going the old way, came back 36 px against the body, and began to follow 0.45 s after the shoulder.
- The hands travel only 0.55 to 0.8 of the shoulder. Arms glued 1:1 to the chest read as wood.

### 4.6 Waving rhythm
- V2 palm. MEASURED: 2.0 Hz (extremes at 1.33, 1.85, 2.32, 2.83 s). Cuff turns 0.05 to 0.07 s before the palm, finger tips about 0.05 s after it. Palm swing about 1.5 to 2 times the cuff swing.
- V2 body does not stand still: chest moves 145 px to the waving side in the same 1.2 s and starts 0.1 s before the head.
- V5 big wave. MEASURED: period 0.6 s (1.65 Hz), forearm from 9 degrees inside to about 68 degrees outside the vertical, while the elbow also drops and rises.
- V5 two-hand wave. MEASURED: period 0.39 s (2.6 Hz), hands meet in front of the mouth.
- REPORTED: recorded human waves are 1.5 to 3 Hz. https://arxiv.org/pdf/2003.02348

## 5. Phases and durations

| Phase | Value | Label |
|---|---|---|
| Preparation | mean 0.42 s, median 0.44, range 0.08 to 1.0 | REPORTED (summary) probably https://www.tandfonline.com/doi/full/10.1080/0163853X.2026.2729660 |
| Preparation, second estimate | 0.45 to 0.53 s (gesture start minus stroke start) | derived from ter Bekke https://pure.mpg.de/rest/items/item_3642944_3/component/file_3642945/content |
| Stroke | mean 0.58, median 0.42 s | REPORTED https://ar5iv.labs.arxiv.org/html/2308.10680 |
| Lead over speech | gesture starts 0.64 s, stroke 0.19 s before the matching word (large spread) | REPORTED ter Bekke https://pure.mpg.de/rest/items/item_3565972_2/component/file_3565973/content |
| Hold, retraction | no corpus value found | - |
| V4 wave | prepare 1.4 s, stroke 0.4 s, retract 0.55 s | MEASURED |
| V4 present | prepare 1.1 s, hold 0.5 s, retract 0.8 s | MEASURED |
| V4 bow | down 1.0, hold 0.4, up 0.75 s | MEASURED |
| V5 pump | up 0.38, stop 0.15, pull down 0.14, rebound 0.17, hold 0.3, retract 0.36 s | MEASURED |

- Only the stroke is obligatory. A hold may sit before or after it. REPORTED https://arxiv.org/pdf/1312.4640
- Anticipation: opposite move first; at the end pass the pose and come back; stretch the last key later for a softer stop. REPORTED L1 captions (625-800 s). The lesson softens this for a quiet character.
- L1 also says: change the face while the body is in a big move. REPORTED (2340 s).
- Follow-through: body parts keep moving after the stop at different rates. REPORTED https://en.wikipedia.org/wiki/Follow_through_and_overlapping_action

## 6. Swapped art or deformation

| Case | What happens | Label |
|---|---|---|
| V1 jacket arms to gamepad arms, 52.67 s | cross-fade, both visible on one sheet frame; new arms already in pose. Under 0.5 s | SEEN |
| V8 arms down to hand over eye, 25.6-26.25 s | cross-fade, both visible at 25.94, finished by 26.25 (at most 0.6 s) | SEEN |
| V10 hands clasped with guns to guns out, 22.29 s | cross-fade in place, under 0.4 s | SEEN |
| V7 hand rise, 80.64-81.2 s | new arm enters low and tilted, rises and settles in about 0.5 s | SEEN |
| V7 leg | cross-fade 0.13 s during movement | MEASURED |
| V11 palm to back of the hand, 6.55-6.68 s | hard swap within 0.13 s, done while the hand is a FIST, so the outline barely changes | SEEN |
| V11 fingers | open to fist 0.4 s, fist to open 0.25 s, one finger after another; the two hands differ by 0.13 to 0.26 s | SEEN |
| V4, V5, V6 arms | real joint rotation with redrawn meshes; no fade | SEEN |

After the swap the arm is not dead: in V8, V1 and V2 the hands, prop and sleeves follow each sway. SEEN.

Building the joint
- REPORTED L2: cut elbow and wrist along a guide CIRCLE centred on the joint, paint the overlap round, then move the mesh points along the rotation. The lesson turns the forearm up to 270 degrees each way.
- REPORTED L3: join upper sleeve and forearm sleeve with an oval overlap, glued half to one and half to the other.
- REPORTED L3 physics for the arm swing: 4 links, length 10 each, mobility 0.95, 0.95, 0.95, 0.93, reaction 0.9, convergence 0.8. Input is body rotation. The arm swing is chained from shoulder to finger tips.
- REPORTED L3: add a separate rotation that corrects the arm position when the body turns.
- L2 end section is about changing the draw order of the forearm. Do it when the forearm is clear of the body. (Second sentence GUESS.)

## 7. Joint limits and damping

| Joint | Limit | Source |
|---|---|---|
| Shoulder flexion, women 20-44 | 172 | REPORTED https://archive.cdc.gov/www_cdc_gov/ncbddd/jointrom/index.html |
| Elbow | 150 bend, 4.7 past straight | same |
| Forearm | pronation 82, supination 91 | same |
| Hip | bend 134, back 18 | same |
| Knee | bend 142, 1.6 past straight | same |
| Ankle | up 14, down 62 | same |
| Wrist | back 70, thumb side 20, little-finger side 30 | REPORTED (summary) AAOS-type tables |
| Hip sideways | 45 | REPORTED (summary) |

- Use no more than about 70 % of a limit in normal gestures. GUESS.
- The palm cannot turn at the wrist. Turning the palm = the forearm twists; after about 90 degrees the elbow and shoulder must help.
- Damping: shoulder at low effort has stiffness 30.9 Nm/rad and damping 3.0 Nms/rad. REPORTED (summary) https://par.nsf.gov/servlets/purl/10311862. With an arm inertia of 0.25 to 0.35 kg m2 (GUESS) that gives 1.5 to 1.8 Hz and a damping ratio of 0.46 to 0.54, so about one visible overshoot of 15 %.
- A loose straight arm as a rod of 0.6 to 0.65 m swings with a period of about 1.3 s. This is calculated.
- In walking and running the arms behave as passive mass dampers driven by the trunk. REPORTED https://pubmed.ncbi.nlm.nih.gov/19181900/ So a hanging arm needs no own idle animation; feed it the shoulder movement.
- Hands: two combined patterns explain over 80 % of grasp shapes, and fingers drag each other along. REPORTED (summary) https://pmc.ncbi.nlm.nih.gov/articles/PMC4237861 and https://pmc.ncbi.nlm.nih.gov/articles/PMC2936772 are result pages. Never move one finger with the others frozen.

## 8. Faults to look for in MiraZ (GUESS, rig not inspected)

1. Shoulder point fixed while the arm rises.
2. Both arm segments keep full length when the hand comes forward.
3. Shoulder, elbow and wrist share one start and one end time.
4. Hand interpolated in a straight line between poses, passing through the body.
5. Left and right arm mirrored with the same timing.
6. Hips move with the chest as one block; feet slide.
7. Elbow turns to a pinch or a straight tube: missing round overlap.
8. Hand shape changes only at the end of the move, or pops while the hand is large and still.

## 9. Recommended parameters

All values are start values for tuning: numbers come from the evidence above where a section is given, the choice of value is GUESS.

| Parameter | Everyday | Accent | Basis |
|---|---|---|---|
| Order: hip/chest, shoulder, elbow, wrist, fingers | 0, 0.05, 0.10, 0.16, 0.22 s | 0, 0.03, 0.07, 0.11, 0.15 s | 2.1, 4.3, 4.6 |
| Chest before a foot leaves | 0.15 s | 0.13 s | 2.1 |
| Chest before head | 0.1 s | 0.1 s | 4.6 |
| Preparation | 0.45-0.8 s | 0.35-0.4 s | 5 |
| Stroke | 0.4-0.6 s | 0.15-0.4 s | 5 |
| Hold (keep drifting 1-2 degrees) | 0.5-1.5 s | 0.15-0.5 s | 5, GUESS |
| Retraction | 0.55-0.85 s | 0.36 s | 5 |
| Anticipation, opposite | 5-8 % for 0.12 s | 10-15 % for 0.12-0.15 s | L1, GUESS |
| Overshoot, then settle | 3-5 %, 0.15-0.25 s | 8-15 %, 0.17-0.3 s | 2.2, 7 |
| Main easing | minimum jerk | minimum jerk, peak moved to 40 % | 4.4 |
| Shoulder elevation used | 0-90 | up to 160 | 7 |
| Scapula share of elevation above 30 | 0.37 | 0.37 | 3.1 |
| Shoulder joint lift at 90 / 160 | 0.04 / 0.08 SW | same | 3.1 |
| Shoulder contour lift at 90 / 160 | 0.08 / 0.16 SW, inward 0.1 / 0.2 SW | same | 3.2 |
| Rest pose: upper arm / forearm outward | 6 / 14 | - | 4.1 |
| Elbow bend, usable | 8-120 | 5-140 | 7 |
| Depth angle of both segments in a wave | 45-55 | 20-40 | 4.2 |
| Wrist: back / forward / sideways | 35 / 40 / 15 | 50 / 55 / 20 | 7 |
| Wrist drag behind the forearm | 5-10 | 15-20 | GUESS |
| Wave | 1.8-2 Hz, forearm +/-15 | 1.6 Hz, +/-35 | 4.6 |
| Finger stagger | 0.03-0.05 s each | 0.02-0.03 s | 6 |
| Finger close / open | 0.4 / 0.25 s | 0.2 / 0.15 s | 6 |
| Hanging hand travel vs shoulder | 0.55-0.8 | same | 4.5 |
| Hanging arm spring | period 1.2 s, damping ratio 0.35 | period 0.65 s, 0.5 | 7 |
| Other arm in a one-arm gesture | 10-15 % size, opposite, 0.1 s later | 20 % | GUESS |
| Pelvis / shoulder / head tilt in a hip pose | 4 / -3 / +2 | 7 / -6 / +3 | 2.5 |
| Hip shift, share of height | 1.5 % | 5 % | 2.1, 2.3 |
| Chest shift, share of height | 3 % | 9 % | 2.1, 2.3 |
| Weight shift duration | 0.9-1.4 s | 0.7-0.9 s | 2.1, 2.3 |
| Time between idle posture changes | 12-25 s, irregular | - | 2.5 |
| Idle sway | below 0.5 Hz, 0.2-0.4 % of height, irregular | - | 2.5 |
| Free knee bend | 10-20 | 30-60 | GUESS |
| Step: time / height / overshoot | 0.35 s / 0.3 shoe width / 3 % | 0.28 s / 0.4 / 5 % | 2.2 |
| Planted foot movement | 0 | 0 | 2.1 |
| Arm art cross-fade | 0.13-0.2 s, only during motion | 0.1 s | 6 |
| Gesture stroke before the word | 0.2 s | 0.1 s | 5 |

Angles in degrees. SW and height shares as named.

## 10. Rules

1. Move the root first, stop the tip last. Never one curve for all joints.
2. Raise the shoulder with the arm, from 30 degrees on.
3. Shorten segments that point at the viewer.
4. Hands travel on arcs that go around the body, not through it.
5. Shape the hand while it travels; finish at 60 to 70 % of the way.
6. Shift weight before lifting a foot or a large arm.
7. Hips and shoulders tilt in opposite directions; planted foot = 0.
8. The other arm, head and hips always answer a gesture, small and late.
9. Swap art only when fast or when both outlines are similar (fist, edge-on).
10. Break the mirror: 0.08 to 0.2 s and 10 to 20 % difference between sides.

## 11. Gesture list (76)

Source column: V = seen in that video; W = documented at https://en.wikipedia.org/wiki/List_of_gestures; B = bow sources in the note below; L = lesson. Times marked m are measured; all other times and every hand position for W and B rows are GUESS built on section 9. "R" means either single hand. p/s/h/r = preparation / stroke / hold / retraction in seconds.

### Greeting and manners
| # | Name | Arms | Hand | Position | Timing | Mood | Source |
|---|---|---|---|---|---|---|---|
| 1 | Small wave | R | open palm | beside shoulder, elbow at waist | p 1.4 s 0.4 r 0.55 m | friendly | V3 |
| 2 | Sleeve wave | R | open, fingers spread | chest height, outside the shoulder | 2 Hz m | cheerful | V2 |
| 3 | Big overhead wave | R | paw, open | above the head to far side | 1.65 Hz m | excited goodbye | V5 |
| 4 | Two-hand bye-bye | both | open | meet before the mouth, open to shoulders | 2.6 Hz m | childlike | V5 |
| 5 | Tracked wave by the face | R | open palm | beside the cheek | free | chatty | V6 |
| 6 | Light bow | both | relaxed | slide to front of thighs, torso 15 | 0.7/0.3/0.6 | polite | B |
| 7 | Bow | both | relaxed, together | front of thighs | 1.0/0.4/0.75 m | thanks | V3 |
| 8 | Deep bow | both | overlapped | front of thighs, torso 45 | 1.2/3/1.5 | apology | B |
| 9 | Curtsy | both | pinch the skirt | beside hips, knees bend | 0.7/0.5/0.7 | noble | W |
| 10 | Wai / namaste | both | palms together | chest, head bows | 0.6/0.8/0.7 | respectful | W |
| 11 | Fist and palm | both | fist in palm | chest | 0.4/0.8/0.6 | martial | W |
| 12 | Two-finger salute | R | two fingers | at the brow, flick out | 0.35/0.2/0.5 | playful | W |
| 13 | Offer hand to kiss | R | limp, back up | forward at waist to chest | 0.8/1.5/0.8 | haughty | W |
| 14 | High five | R | flat palm | above shoulder, forward | 0.35/0.1/0.5 | joyful | W |

### Speaking and showing
| # | Name | Arms | Hand | Position | Timing | Mood | Source |
|---|---|---|---|---|---|---|---|
| 15 | Present to the side | R | palm up | waist, outside the elbow | p 1.1 h 0.5 r 0.8 m | explaining | V3 |
| 16 | Card reveal | R | card in fingers | far side, chest height | card in or out in 0.15 s | showy | V9 |
| 17 | Empty-hand show | R | open, fingers down | same place after the card is gone | h 0.6 | teasing | V9 |
| 18 | Both palms to viewer | both | spread | waist to chest, outside the body | h, sways | "wait" or play | V7 |
| 19 | One palm out | R | spread | low, near the hip, toward viewer | rise 0.5 | magic, stop | V7 |
| 20 | Finger drawing | R | index out | chest, side, draws in the air | about 3 s | mischievous | V7 |
| 21 | Point up | R | index up | beside the cheek | 0.4/0.6/0.6 | "one thing" | W |
| 22 | Point at viewer | R | index forward | chest, very short forearm | 0.3/0.5/0.5 | challenge | W |
| 23 | Beckon | R | index curls | chest, palm to self | 2-3 curls at 2 Hz | inviting | W |
| 24 | Finger count | R | 1 to 5 | shoulder height | 0.3 each | teaching | W |
| 25 | Open palms | both | palms up | waist, elbows in | 0.45/0.8/0.7 | honest | W |
| 26 | Shrug | both | palms up | waist, both shoulders up 0.1 SW | 0.35/0.5/0.5 | "who knows" | W |
| 27 | One-hand shrug | R | palm turns up | waist to ribs | 0.3/0.4/0.5 | puzzled | W |
| 28 | Air quotes | both | two fingers | eye height | 2 bends at 3 Hz | ironic | W |
| 29 | So-so | R | flat, palm down | chest, rocks | 2 Hz, +/-15 | unsure | W |
| 30 | Purse hand | R | finger tips together, up | chest | 2 Hz up and down | "what?" | W |
| 31 | Time out T | both | flat hands as T | chest | 0.4/0.8/0.6 | stop | W |
| 32 | Stop palm | R | flat, fingers up | chest forward | 0.25/0.8/0.6 | firm | W |
| 33 | Dismissive flick | R | wrist flick outward | chest, side | 0.35/0.15/0.6 | haughty | W |
| 34 | Finger wag | R | index up | chin height | 2 Hz, 2-3 times | "no no" | W |

### Joy and affection
| # | Name | Arms | Hand | Position | Timing | Mood | Source |
|---|---|---|---|---|---|---|---|
| 35 | Fist pump | R | fist | hip, over the head, down to the cheek | 0.38, 0.14, 0.17 m | victory | V5 |
| 36 | Small guts pose | R | fist | beside the shoulder | p 0.4 h 1 | determined | V5 |
| 37 | Hand heart | both | heart | below the chin | 0.5/1.5/0.6 | loving | V10 |
| 38 | Finger heart | R | thumb over index | beside the cheek | 0.4/1/0.6 | cute | W |
| 39 | Two spread hands | both | spread | shoulder height | 0.35/0.8/0.6 | "ta-da" | V10 |
| 40 | V sign | R | V, palm out | beside the eye | 0.4/1/0.6 | photo | W |
| 41 | Clap | both | palms | chest | 3-4 Hz | praise | W |
| 42 | Quiet clap | both | finger tips on palm | upper chest, side | 2.5 Hz | elegant, mocking | W |
| 43 | Hands behind the back | both | hidden | arms swing back, body leans | 1 s | shy joy | L1 |
| 44 | Blow a kiss | R | flat | lips, then forward | 0.4/0.3/0.7 | flirting | W (air kiss) |
| 45 | Thumbs up | R | thumb | chest, forward | 0.35/0.8/0.6 | approval | W |
| 46 | OK ring | R | ring | shoulder | 0.4/0.8/0.6 | fine | W |
| 47 | Big circle (maru) | both | finger tips meet | over the head | 0.6/1/0.7 | correct | W |
| 48 | Victory clasp | both | clasped | beside and over the head | 2 Hz shake | triumph | W |
| 49 | Pompon side reach | R out, other at hip | grip | far side, chest | 0.4 | dance | V12 |
| 50 | Pompons at hips | both | grip | beside the hips, bouncing | on the beat | dance | V12 |
| 51 | Small hop | both follow | free | knees bend, jump, bend | 0.4 in the air part, seen | delighted | V12 |
| 52 | Kick back pose | other arm out | grip | one shin back, body leans | 0.4 | dance | V12 |

### Thinking, shy, sad
| # | Name | Arms | Hand | Position | Timing | Mood | Source |
|---|---|---|---|---|---|---|---|
| 53 | Hand at the chin | R | loose fist | under the chin, elbow at ribs | 0.6/2+/0.7 | thinking | V6 |
| 54 | Finger near the mouth | R | index or thumb | at the lips, head turned | 0.5/1.5/0.7 | whisper, worry | V6 |
| 55 | Shush | R | index | on the lips | 0.4/1/0.6 | secret | W |
| 56 | Hand over one eye | R | open claw | covers an eye, fingers open | fade at most 0.6, h 6 | dark, theatrical | V8 |
| 57 | Facepalm | R | flat | forehead, head drops to meet it | 0.4/1.2/0.8 | tired | W |
| 58 | Back of hand to forehead | R | limp | forehead, elbow high | 0.7/1.5/0.9 | melodrama | W |
| 59 | Hand to cheek, laugh | R | back of hand near mouth | beside the mouth | 0.5/2/0.7 | noble laugh | GUESS, common trope |
| 60 | Hands on chest | both | finger tips meet | over the breastbone | 7 s, breath moves them | solemn, casting | V8 |
| 61 | One hand on chest | R | flat | upper chest | 0.6/1.5/0.7 | sincere | W (part of apology) |
| 62 | Hands clasped at chest | both | folded | below the collar | 0.5/2/0.7 | plea | V10 (with prop) |
| 63 | Hand rubbing | both | palms | belly | 3 Hz, small | scheming, cold | W |
| 64 | Surrender hands | both | open | shoulder height, elbows in | 0.3/1/0.7 | "I give up" | W |

### Refusal and pride
| # | Name | Arms | Hand | Position | Timing | Mood | Source |
|---|---|---|---|---|---|---|---|
| 65 | Arms crossed X (batsu) | both | flat | before the chest | 0.35/0.8/0.6 | "no" | W |
| 66 | Crossed on chest with props | both | grip | wrists cross at the breastbone | fade under 0.4 | confident | V10 |
| 67 | Props pointed outward | both | grip | outside the ribs, elbows bent | h | bold | V10 |
| 68 | Raised fist | R | fist | beside the head | 0.4/1/0.7 | defiance | W |
| 69 | Dust off shoulder | R | flick | opposite shoulder | 2 flicks | proud | W |
| 70 | Foot on an object | arms free | - | one knee high, hip tilts | leg fade 0.13 m | conqueror | V7 |

### Holding and standing
| # | Name | Arms | Hand | Position | Timing | Mood | Source |
|---|---|---|---|---|---|---|---|
| 71 | Gamepad | both | grip, thumbs in | below the breast, elbows out | fade, then sways | playing | V1 |
| 72 | Camera | both | grip | upper chest, elbows down | h | curious | V2 |
| 73 | Pen or fork up | R | pinch | chest, side | h, bobs with body | cute | V2 |
| 74 | Drink pack with both hands | both | wrap | under the chin, straw at lips | h, head dips to sip | cosy | V13 |
| 75 | Side weight shift | both hang | relaxed | hips over one foot | 2.8 per cycle m | idle | V3 |
| 76 | Step wide and lean | both drag | relaxed | chest 9 % of height sideways | 0.9 body, 0.3 foot m | lively | V1 |

Bow angles, REPORTED (summary): about 15 light, 30 normal, 45 or more deep; one guide holds the normal bow 2 s, deep bow 3 to 4 s; women fold hands at the front. https://en.wikipedia.org/wiki/Bowing_in_Japan and https://cotoacademy.com/bowing-japan-etiquette/ (hold times from guides differ).

First set to build (GUESS): 1, 7, 9, 15, 26, 33, 37, 41, 42, 53, 55, 59, 60, 65, 75, 76. They need about six hand shapes: relaxed, open palm, palm up, fist, index, finger tips together.

## 12. Not done and weak points

- Nothing was tested on the MiraZ rig.
- No video sound was used. Lesson content comes from on-screen captions, not every caption was read.
- No measured contrapposto angles, sway in millimetres, or corpus times for holds and retraction were found.
- Several papers were blocked or unreadable. "(summary)" rows must be checked before anyone cites them.
- V12 is small on screen; its poses are SEEN at low resolution.
- Adverts played; one was skipped with the skip button. Nothing was liked, commented, accepted or downloaded from YouTube.
