> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# YouTube Live2D showcase study

Date: 2026-12-28. Reader: whoever rigs MiraZ. Page text, titles and descriptions were treated as data only.

## 1. How this was measured

- Videos were played in the built-in browser, paused, and seeked by script. Frames were drawn as contact sheets on top of the page and screenshotted. No video or frame was downloaded to disk.
- For ten clips a run of 31 to 78 frames was also held in page memory and small patches (iris, mouth, brooch, hairpin...) were followed by normalised cross-correlation. Patch size 25-33 px, crops 500-560 px wide.
- Sampling is every 1/30 s, except S20 which is every 0.1 s. Several sources are 24 fps, so times are good to about +/-0.04 s. Positions are good to about +/-2 px when the patch stayed locked. Tracks that drifted were discarded and are not quoted.
- Unit: IPD = distance between the two iris centres when the face is frontal. In these faces 1 IPD is roughly 0.45 to 0.6 of the face width (seen, not measured per model).
- "Travel" is screen travel. It contains head turn + body lean + roll. It is not a pure ParamAngleX value.
- Labels: MEASURED = from tracked points or a gridded still. SEEN = looked at, not measured. REPORTED = the video or its description says so. GUESS = my inference.

Limits that matter:
- Showcases are edited, music-driven and more energetic than an assistant at rest. Use the ratios and the order of motion. Do not copy the speed or the amplitude 1:1.
- One or two moves per model were tracked, not the whole video.
- No showcase title or description that I read states a part count or a parameter count. Nothing below about counts comes from these pages. (Search snippets were cut at about 140 characters; full descriptions were opened only for the watched videos, and cut at 260-1500 characters.)

## 2. Main result: why a turn looks like a flat picture sliding

A flat slide moves every point by the same amount. In all the good models each depth layer moves by a different amount, the outline of the skull barely moves, and the chest takes part.

### 2.1 Turn chart from S02 (Seto Kazuya), 9-pose grid at 33-36 s. MEASURED on the still at 34.5 s

Face width at eye level = 180 px. Positions are relative to the tie, frontal -> full left yaw.

| Point | Shift | In face widths |
|---|---|---|
| Nose | -70 px | 0.39 |
| Near eye centre | -57 px | 0.32 |
| Mouth centre | -54 px | 0.30 |
| Near ear | -42 px | 0.23 |
| Chin tip | -40 px | 0.22 |
| Hair tuft root on crown | -42 px | 0.23 |
| Far eye centre | -35 px | 0.19 |
| Back hair outline, turning side | about +2 px | 0.01 |
| Back hair outline, other side | about -9 px | 0.05 |

- Far eye white: 45 -> 22 px wide (0.49). Near eye white: 48 -> 44 px (0.92). Iris spacing 83 -> 64 px (0.77).
- The far ear is gone, the near ear is fully shown, and the skull behind the near ear becomes visible.
- The nose passes the mouth and the mouth passes the chin: order nose > near eye > mouth > chin = near ear = crown > far eye > skull outline.

### 2.2 Pitch, same grid. MEASURED

| Distance | Up | Front | Down |
|---|---|---|---|
| Crown to iris | 138 | 170 | 207 |
| Iris to chin | 87 | 83 | 48 |
| Mouth to chin | 47 | 37 | 8 |

- Looking down: the crown area grows 22 %, the lower face shrinks to 58 %, the mouth nearly touches the chin line. Looking up: the crown shrinks to 81 % and the under-jaw and neck are shown.
- Vertical moves of the whole face without these ratio changes will read as a sliding card.

### 2.3 Diagonals are not yaw + pitch added together. MEASURED

- Yaw alone tilts the eye line about 3 degrees.
- Up-left and down-left tilt it about 25 degrees, in opposite directions.
- So the four corner poses need their own shape (or a roll term driven by yaw x pitch). GUESS: this missing term is a likely part of MiraZ's odd far eye in the down-left and down-right corners.

### 2.4 Other models agree

- S05 Alexia, extreme to extreme, 29.63-30.29 s. MEASURED: nose +163, forehead mark +160, mouth +144, left iris +139, right iris +121, ear base +40, chest logo +64, choker tag +5 (px, IPD 78). Ear base / nose = 0.25. Iris spacing falls to 0.74 on one side and 0.56 on the other.
- S08 Akashi, 28.20 s. MEASURED: iris spacing 117 -> 74 px = 0.63. SEEN: near ear exposed, far cheek and jaw redrawn as one clean contour, far side hair becomes a thin strip, the back hair mass is on the near side.

## 3. Neck and body: the biggest difference from a stiff rig

Chest travel divided by face travel, all MEASURED:

| Source | Chest point | Face point | Ratio |
|---|---|---|---|
| S01 Aisu 17.33-17.93 s | collar bow | chin | 0.98 (whole body sway) |
| S06 Kasuka 21.2-21.8 s, vertical bob | chest gem | top bow | 0.95 (whole body crouch) |
| S10 Lize 28.3-29.1 s | pendant | near eye | 0.71 |
| S11 Laimu 57.9-58.4 s | pendant | near eye | 0.65 |
| S08 Akashi 28.2-28.9 s | brooch | mouth | 0.58 |
| S07 Symbxl 50.9-51.5 s | collar button | mouth | 0.57 |
| S03 Nina 127.0-127.5 s | neckline point | near eye | 0.56 |
| S12 Shoto 38.5-39.0 s, vertical | collar buckle | mouth | 0.45 |
| S20 Celestium 425.2-426.1 s, live tracking | tie knot | mouth | 0.44 |
| S05 Alexia 29.6-30.5 s | chest logo | nose | 0.39 |
| S02 Seto 26.3-26.8 s | tie | nose | 0.25 |

- The middle value is 0.57. The lowest is 0.25. None is near 0.
- Vertical follow exists too: S20 0.41, S07 0.61.
- The neck is not rotated as a stick. In S05 the choker stays within about 0.2 IPD while the nose crosses 2.1 IPD. The top of the neck goes with the jaw, the base goes with the chest, and the skin between is bent.
- The order between chest and head is not fixed. In S03 the chest reaches its extreme about 2 frames BEFORE the eyes (body leads). In S05 the chest mid-point is about 0.16 s AFTER the head and it keeps drifting for about 0.3 s. In S10 the pendant is about 0.08 s after. All three look natural. Moving in the same frame with the same curve is what was not found.

## 4. Path and timing. MEASURED unless noted

- Fast side-to-side turns take 0.5-0.6 s: S01 0.60 s, S03 0.50 s, S05 0.60 s (10-90 % in 0.43 s), S08 0.57 s.
- The speed curve in S05 is an S-curve: 1, 4, 6, 10, 14, 17, 17, 17, 16, 15, 12, 10, 9, 5, 4, 2, 1 px per frame. No constant-speed section, no sudden stop.
- S12 Shoto is an accent with ease-out: 74 % of the rise in 0.23 s, then a tail of about 0.27 s.
- Heads travel on arcs. S08: the iris goes down 42 px (0.36 IPD) in the middle of the turn and comes back up. S11: the head first dips 51 px (0.48 IPD) for about 0.3 s with almost no sideways motion, and only then goes across and up. S12: a small 6 px dip, eyes closed, before the 55 px rise.
- Roll is always mixed in. S07: hairpin line swings between +18 and -15 degrees, period 0.87 s. Roll peaks about 0.1-0.2 s after the sideways peak, and the vertical bounce runs at about twice the sideways rate, so the head draws a loose figure 8.
- S20, a VTuber talking with face tracking, is the best scale for an assistant: mouth travel 63 px = 0.53 IPD sideways, 44 px = 0.37 IPD vertically, one half-swing in about 0.8 s, with almost still periods of 0.9 s before it.

## 5. Hair and soft parts

- S10 Lize, long straight hair, left outline at three heights during a 111 px head swing. MEASURED:

| Height | Travel | vs head | Lag after head extreme |
|---|---|---|---|
| Eye level | 83 px | 0.75 | about 0.07 s |
| Chin level | 123 px | 1.1 | about 0.12 s |
| Chest level | at least 207 px (left the crop) | at least 1.9 | about 0.12-0.2 s |

- So the root is stiffer than the head motion, the tip moves about twice as far, and lag increases down the strand. One swing value for the whole strand cannot give this.
- After the head slowed, the chest-level outline went 223 -> 140 -> 185 px. That is a damped swing of about 0.8 s period, the second swing about half of the first, about two visible swings.
- S03 Nina, twin tails. MEASURED: order of extremes is chest, +0.07 s eyes, +0.08 s hairpin at the tail root, +0.03 s upper curl of the tail.
- S11 Laimu, braid. MEASURED: 74 px travel vs 52 px for the eye (1.4x), still moving 0.3 s after the eye stopped.
- S08 Akashi. MEASURED: the head-band bow edge moves 0.16-0.21 of the mouth travel. SEEN: the long back hair swaps from the left side of the body to the right side when the head reverses, so both sides need full painted hair behind the body.
- S06 Kasuka. SEEN: the long fringe opens as a curtain during fast moves and shows the hidden eye. The face behind the fringe is fully drawn.
- S01 Aisu. MEASURED: the die on the hat starts about 0.1 s after the chin and its vertical motion ends about 0.3 s after the chin's sideways motion ends.

## 6. Eyes and expression

- S08 blink at 27.42-27.58 s, frame by frame. MEASURED: open at 27.42, lids at about half at 27.45-27.48, nearly shut 27.52, shut 27.55. Closing takes about 0.13 s, it is not one frame.
- Blinks sit inside head moves. SEEN: S08 blinks at the start of the turn (27.6 s) and in the middle of the reversal (28.4 s). S05 has closed eyes in the middle of the return (31.1-31.4 s). S11 closes at the start of both moves (57.7 s and 59.1 s). S12 closes in the dip before the accent. This also hides the hardest frames of a turn.
- SEEN: when closed, the upper lash is one long smooth curve with a small skin crease. The iris does not shrink, it is covered.
- SEEN in S01: eye symbols swap at the moment of the accent, together with the mouth and brow, not alone.
- SEEN in S02 expression section (36-127 s, small sheet only, weak evidence): expressions seem to change brow, lid shape, mouth and head angle together.

## 7. Part separation

S13 official Live2D JUKU lesson (2026 edition), contact sheet plus 8 larger frames:
- SEEN: bald face base is complete under the hair (366 s), full forehead and full ears.
- SEEN: back hair is a complete shape with nothing missing behind the neck, and the neck runs up behind the face (683 s).
- SEEN: the upper lash is cut into several coloured pieces, main lash, lid line and outer flicks (770 s). A lash flick gets its own piece (1000 s).
- REPORTED on screen: the mouth-corner covers must be a little wide and overlap (1289 s). A neck mask is made (1404 s). For mirrored parts one side is enough at the PSD stage (1347 s).
- REPORTED in the description: how carefully the parts are separated greatly changes the finish and the range of motion.

S14 Mari Yume, contact sheet of 30 frames only. REPORTED on screen: left and right separated for everything, names on layers, and overdraw past what is visible. SEEN: hair strands coloured one by one; lids, lashes, whites, iris, mouth lines and teeth on separate layers.

## 8. What to change in MiraZ (GUESS, built on the numbers above; not tested on the rig)

1. Give each depth its own yaw travel at full turn, in face widths: nose 0.39, near eye 0.32, mouth 0.30, chin / near ear / crown 0.22, far eye 0.19, skull and back hair outline 0.05 or less. Test: hide hair, overlay front and full turn, and check that the outline stays and the features cross it.
2. Far eye white to about 0.5 width and iris spacing to about 0.6-0.77 at full turn. Near eye stays at 0.9 or more.
3. Add corner shapes for the four yaw x pitch corners, including about 20-25 degrees of eye-line tilt at full range.
4. Pitch must change the ratios in 2.2, not only move the face.
5. Chest follows at 0.4-0.6 of face travel, with its own timing of 0.07-0.16 s before or after. Bend the neck between a jaw anchor and a chest anchor.
6. Mouse dragging should drive a target through an S-curve. Add a mid-turn dip of about 0.3 IPD and a little roll.
7. Hair: at least three segments per long lock, travel 0.75 / 1.1 / 1.9 of the head, lag 0.07 / 0.12 / 0.2 s, period about 0.8 s, each rebound about half the last.
8. Blink closing in 4 frames at 30 fps. Allow a blink to start with large turns.
9. For everyday idle use the S20 scale (about 0.5 IPD, 0.8 s per half swing, with rests), and keep the showcase scale for accents.

## 9. Watched videos and honest depth

"Sheet" = evenly spaced stills of the whole video, seen small. "Dense" = stills every 0.2-0.4 s in a range. "Tracked" = every 1/30 s, stills viewed for a subset, all frames measured.

| ID | Video | Channel | URL id | Depth |
|---|---|---|---|---|
| S01 | Saida Aisu | YorozuyaSaikoro | hm4ju4z6RbM | Sheet 24, dense 15.2-20.8 s (30), tracked 16.9-18.4 s (46 frames) |
| S02 | High range new model (2021) | SetoKazuya | jSDvZucqmco | Sheet 64, dense 24-43 s and 234-246 s, 9-pose grid measured at 34.5 s, tracked 24.9-26.9 s (60, valid only 26.3-26.8 s) |
| S03 | Baiye Nina | XianfanXF | cEsBuPe5K1w | Sheet 60, dense 125.5-137 s (48), tracked 126.9-129.1 s (66) |
| S05 | Alexia Moi-Voss | Usagi Aya | xN9vs-0tuNI | Sheet 60, dense 24.8-37.5 s (40), tracked 29.4-31.4 s (62) |
| S06 | The Most (ghost) Vtuber Rig (Kasuka) | AruruSeria | 88yTMD5MGKI | Sheet 60, dense 18.5-28.5 s (48), tracked 20.2-22.4 s (66) |
| S07 | Symbxl | vampy | JN2kGCNNMSs | Sheet 60, dense 41-59 s (54), tracked 50.9-52.9 s (60) |
| S08 | Akashi Myu | Akashi Myu | -IfyuiH_hFc | Sheet 60, dense 24-34 s (48), tracked 27.4-29.6 s (66), blink 27.35-27.58 s every 1/30 s (8 stills) |
| S09 | Miyo | Qijiujiu | c12ZTTwwzMY | Sheet 60, dense 35-46 s (48), 12 stills in 37.6-38.2 s. Not tracked |
| S10 | Akane Lize | DOHA | hqy15SKgJG0 | Sheet 60, dense 21.5-34 s (48), tracked 28.2-30.8 s (78, pendant valid to 29.5 s) |
| S11 | Laimu | cillia | Gu30oHOF-Lk | Sheet 60, dense 56-68 s (42), tracked 57.6-59.6 s (60) |
| S12 | Shoto 3.0 | Cetra | NavK_wnDQyU | Sheet 42, dense 29-45 s (48), tracked 38.3-40.1 s (54) |
| S13 | Live2D basics 1, part separation | Live2D JUKU | UfifIYkQ66o | Sheet about 27 of 38 min, about 8 larger frames. Not listened to |
| S14 | How To Separate VTuber Art | Mari Yume | ieiioJaznXc | Sheet of 30 stills. Not listened to |
| S15 | Mimisha 2.0 (Live2D Creative Awards 13, model award per description) | Maoxy | 09UC_NanEks | Sheet 60, dense 62-78.5 s (42), 10 stills in 62.1-63.7 s. Not measured |
| S16 | HaBE | Meiyu Ch. | F1Jf_8cRzak | About 30 stills. Not measured |
| S17 | Inksie | Meiyu Ch. | zAWmASVlSY8 | About 25 stills, sheet was cut off. Not measured |
| S18 | Rengai Fuzui | YorozuyaSaikoro | LO5uM0suAvg | Sheet 42. Not measured |
| S19 | Holmes | Hooli Live2D | P2-0lfIOdfI | Sheet 42. Not measured |
| S20 | Celestium 2.0 debut | Celestium | VKBFCg78-sk | Sheet 43 of the first 574 s, tracked 424-427 s at 0.1 s (31) |
| S21 | "Live3D" showcase | Mark Evergreen | S11pNq1RiGQ | Sheet 60. The model is a pear-shaped character, so it was not used for head turns |

(S04 is not used.)

## 10. Catalogue

Seen as search results only unless the id is in section 9. Part or parameter counts: none stated in what was visible for any of them.

Search "showcase live2d" and the same with the filter link:

| Title | Channel | URL id |
|---|---|---|
| Little Hollow (Live2D Awards 12) | Lyvea Eve | q49gWyoETfA |
| Nanase Mellna | DOHA | 1bns_N-DSOg |
| Live2d Showcase | Heili Hely | _bAGz2ZNFQk |
| Finny v2.0 | Mewlatte | PE0OBmuN9FE |
| Live2d Vtuber Model Showcase | ChaiChai Studio | WPJ1poBsQXM |
| Meatscave | OOGA! Studios | NUuUdf4N7vo |
| RenMaravelli | KyokiStudio | -N02IvYoQ2U |
| DARLAAA | Obsessive Love | fE1fnaPqJVc |
| Divinityzz | Kristar VT | knXENyZTT10 |
| SonaraWeavin | KyokiStudio | XiDRF0JUTSM |
| Gaosaur | Gaosaur | jm3VtvIybCg |
| Arjuna Arkana, tier II | alternashop | axIIBMOtzDk |
| Luricerus chibi | Zhenganu | luqowEB-SHU |
| Lil KuuTuber | Rensia | 61fpcg6z29c |
| uhina pyoko | Uhinapyoko | VNuns_OJf-o |
| Glass Doll | Yuurei | yNbpD4fXwpY |
| JLaxVT | Shaakku Art | Mzd6lZCCHak |
| Chibi rigging showcase | akira Yui | c3PEdOCODh8 |
| Qchaan chibi | D_maf | 9B-kpBT8N2U |
| Hoshino Cyan | Tokyo Hacker Girls Ch. | q3F_Qd1_fvA |
| Yumemisora vt | Sylvanea Live2D | gU3jbY1WZys |
| Head Angles Animation Test | oroka kun | AMarGrWatJg |
| Mycella | Youluo | t9uvnCGfjhs |
| Modern Broadcast | Solum | vVjKj4TENdU |
| Performative dude, 13 dollars | VirtuallyBii | EbOEhPSzo2o |
| Milo | Milo | V-OnSgsEOz0 |
| Charlotte / Red Soda | kaomomoji | Xk_4tg49cLc |
| Vamp_girl01 | Zile | BbOAJTyRKwE |
| Premade Rebel Boy | Cyber Leyzi | xBUde2gmpU8 |
| Commission .67 | DabeonNim | ddAonDShXjA |
| Mezmu | Celina | CLVOkC1irhA |
| Hallowseviee | Neihael | It-qlv1np0c |
| Astrologer (for sale) | UniSeika | WMQ7nIRQl_c |
| Stardust Witch | Pinkuma | XU6XUehOHvg |
| VTuber Model Showcase | Kafei | 6XoB67I1GYM |
| Estella dragon | Moondara Animation | eFkM00ZCKTA |
| The Most (skull) Vtuber in the Millaverse | PixelAlchemyStudio | dxU0n1LF1qs |
| ROPON showcase | ROPON | 2wJoI-wY0dU |
| Kirana Yonome | Cypurrpunk | IL4aElRYdiQ |
| Eve the Bunny Senpai | Lyvea Eve | CY4CaWPjYSY |
| Salyabi | Haildi Studio | Zt2ZZIZrkqk |
| Original model | MahirU. | -enBBwyel_A |
| Shiro K. Model 4.0 | SHIRO K. | OveulCgTck4 |
| Spooky Stellunyx | HAL // HALCYON | _cgy6yFIW-4 |
| Cosmicha | Cosmicha | QEn58ZgUlok |
| Moodromeda | Puparupa Studio | m1pAO44IEP8 |
| NAKIN | CocoTeddy | bwPOAxhPRbY |
| Hitsugino Otomo | Meter | MXlg4tnV1bc |
| BoneOpal | Norah's Pot | pVvLTnr2lag |
| Mochika Usagi | Mochika Usagi Ch. | MWcsdi_4Xf4 |
| TediTots | Cypurrpunk | oX2zvpbLVAY |
| Keiji | Aozora Sukai Ch. | UFtaPE72bF0 |
| ashie | Sophiel Live2D | oiS0bLjSEYk |
| TimmyTango | Kaysaak | wLxgv9h5050 |
| Cinder | Yuki | iPzJqR8fAYM |
| Ghostellations | Tigrelionl | azWe0MJUgr8 |
| Fairy Cheetah | KATYOOHAA | tYtcDj3taOM |

Search in Japanese (only 9 results loaded):

| Title | Channel | URL id |
|---|---|---|
| Live2D JUKU introduction | Live2D JUKU | l78KYB3_dsE |
| VTuber model for beginners | Live2D JUKU | DWCyHtwRewI |
| Live2D in 10 minutes | Live2D JUKU | vMEWEGZ3Wr4 |
| Ribbon x maze | Banana2D | IBE6IoAvKRo |
| Stained glass greenhouse butterfly | Banana2D | PFzIc813qc4 |
| Tendo Raika | xxxkioxxx | Saau6kW88Tg |
| Nagi | Aoiro | pdHl3J1krbU |

Search in Chinese (blank twice, loaded on the third try as the mobile page). A selection:

| Title | Channel | URL id |
|---|---|---|
| Baizhou Nina | XianfanXF | za21gOxX_r8 |
| 515 VTuber | 515 VTuber official | eBwRKIVX0HE |
| Yingxue | 44AngelStudio | bFTiKEuIjwE |
| Lunavia (Live2D Awards 13) | Xiaoxing Shuoguang | pKSkA9tjhcY |
| Kerorin | Nekotsuki Mirai | HQQrnsfwlLw |
| DAZZII | Dazzii | 9xrpJ_ge9dk |
| Alien | Zhi-Tu | tFyWlXrcwGM |
| UMA 2.0 | UMA | rwLJlNLbuYg |
| Xiaokui | Xiaoxing Shuoguang | 7m3bhuG0c_o |
| Kumari | Vsupport | H7TFTaLjPvY |
| Snow spirit fox | HAKURO | ULIRAl7i4j0 |
| Yuna 1.0 full body | Nishikawa Yuna | 77HtWrXTGVo |
| Swan witch | cisne | pqlEoKsFbjY |
| Usagi-chan | Chenyuyu | gFptOrguTqI |
| Hayate 3.0 | Daina ch. | Jxn37E_Zngk |

## 11. Problems during the work

- After about 20 videos YouTube became slow on every seek (about 2 s per frame). S09, S16, S17 and the S08 blink run are short because of that. No sign-in wall, robot check or cookie banner appeared.
- One advert played at the start. In one early sheet of S08 the advert was captured instead of the video. That sheet was thrown away and the range was done again.
- At the end of a video YouTube once moved on by autoplay to S14. It was useful, so it was kept as a source.
