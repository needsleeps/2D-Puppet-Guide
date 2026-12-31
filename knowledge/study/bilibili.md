> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Bilibili study: Live2D head turn, neck, hair, expression

Date: 2026-12-28. Viewed in the built-in browser, no sign-in, nothing downloaded or uploaded.

## How it was looked at

- Every video was paused and seeked; frames were drawn to an on-page canvas as contact sheets and read by eye.
- Playback without an account is limited to about 360p. Measurements are in those video pixels, then given as ratios. Reading error is about 1-2 px for tracked points, 3-5 px for points read off a grid.
- "Tracked" = small image patch followed frame to frame (normalised cross-correlation), frames sampled at 30 per second, points checked on overlay frames. A patch on repeating hair texture can slip; doubtful ones are marked.
- "Grid" = read by eye from a coordinate grid.
- Sound was not listened to. Chinese on-screen captions were read. The site showed machine-translated Thai titles; Chinese titles below come from search results.
- Confidence words: MEASURED, SEEN (by eye), REPORTED (author's caption), GUESS (my inference).

## 1. Main reference: BV19NddBQEeh (35 s, repost by as渡鹤 of 西门小昭)

Depth: whole clip at about 1.2 s spacing; 2.9-7.1 s and 14.6-31.3 s at 10 fps; 1.6-2.9 s every frame; three shots tracked every frame (4.43-5.6, 27.93-29.0, 17.03-17.9). The 7.5-14 s outfit shots were seen in overview only. From about 30.1 s it is an end card.

### Parallax, shot 4.45 -> 5.55 s (face goes from down-left to up-right; hair mass about 315 px wide)

| Point | dx px | dx / hair width | dy px |
|---|---|---|---|
| Front bangs patch between the eyes | +88 | 0.28 | -85 (possible slip) |
| Mouth | +60 | 0.19 | -65 |
| Left iris / right iris | +58 / +48 | 0.18 / 0.15 | -64 / -63 |
| Left horn / right horn | +56 / +46 | 0.18 / 0.15 | -57 / -50 |
| Left hair bun | +13 | 0.04 | -43 |
| Right hair bun | -6 (went -11 first) | -0.02 | -30 |

MEASURED. The far/back items hardly move sideways, and one moves the other way, while the face moves a fifth of the head width. This difference is the depth. A flat rig moves all of these by the same amount.

### Shot 27.93 -> 29.0 s (upper body visible)

Mouth +39 px, irises +58/+56, horn +97 (turn plus roll), buns +11/+18, brooch at the collar +2, shoulders +7 / -6. Brooch dips 6 px (y 222 -> 228) during the turn and comes back to 225. MEASURED.

- The torso stays almost still in this performance, but it is not frozen: it dips and the two shoulders move opposite ways.

### Shot 17.03 -> 17.9 s (right to front, eyes closed on the way)

Mouth -63, bangs -79, buns +5/+19 (opposite direction), brooch -5 and 11 px down. MEASURED.

### Timing

- Mouth reaches 90% of its sideways travel in about 16 frames (0.53 s) in the big turn and 10-11 frames (0.35 s) in the smaller one. 75% is done in about 8 frames in the big turn. Then a long soft tail. MEASURED. The shots start right after a cut, so the ease-in is partly cut off.
- Buns reach 90% sideways at about frame 28-30 and frame 22: 11-14 frames (0.37-0.47 s) after the mouth. MEASURED. In shot 17.03 this lag is not visible.
- No visible overshoot on the buns, just late arrival. MEASURED (two shots).

### Eyes and blink

- Normal close: open 1.98, half 2.02, shut 2.05 = 2 frames. Open: shut 2.58, half 2.62, open 2.65 = 2 frames. MEASURED.
- Two direction changes are hidden behind a long blink: shut 2.05-2.58 s (0.53 s) and about 17.18-17.6 s (0.43 s). In the second one the lids shut about 3-4 frames before the mouth starts to travel, and open in the new pose with a new expression. MEASURED.
- In the turned pose the far eye is narrower and its outer lash meets the face contour. SEEN.
- Iris stays large, with one star highlight, a dark upper band and a violet lower glow; the highlight pattern stays readable. SEEN here and in BV1FWpj63Eya.

### Expression

- Mouth is tiny when closed (a short stroke) and becomes an off-centre, tilted oval when open. It is not a symmetric scaled shape. SEEN 5.62, 6.75, 6.95, 20.2 s.
- Moods seen: sleepy half-lids, pout with inner brows up, small smirk with head roll (16.02), dark look with a grey gradient over eyes and forehead fading in over about 4 frames (17.72-17.85), sweat or tear mark on the cheek (26.2-26.9), blush lines always on. SEEN.
- Brows are thin and mostly under the bangs; the brow angle changes by itself, separate from the lids. SEEN.
- Expression changes together with head pose: nearly every mood has its own head tilt. SEEN.
- Many jump cuts between poses. Some of the "liveliness" is editing. SEEN.

## 2. Best technical sources

### BV1Hw411W7Fy "如何拥有丝滑九轴" (21:46), tutorial, 187k views

Depth: overview of 40 frames, plus captions sampled every 2 s from 16 s to the end and read. Sound not heard. Recipe (REPORTED, paraphrased):

Setup
1. Each feature has its own warp deformer: brows, each eye with the eyeball separate, nose, mouth, mouth interior with lower teeth and tongue separate, face-side shadow, blush and face accessories inside the face, ears. 9x9 grids, but 15x15 for the face.

Yaw (angle X)
2. First place the chin tip against the neck; the chin-to-neck distance decides how far the side face goes.
3. Far half of the face deformer is scaled down, near half scaled up.
4. Brows and eyes: far half shrinks to line up with the face edge, near half moves slightly forward. Nose and mouth the same: far half smaller, then shift forward. Ear goes back to where it belongs. Far part of the side shadow shrinks, near part grows.
5. Then fine tune: contour with a brush, soft chin, jaw line fades out where it should.
6. The brow bone is solid, so in side view the brow must sit further forward than the inner eye corner.
7. Shear (oblique skew) the eye frame, brows, nose and mouth. All face tuning must consider face thickness. Give teeth and tongue their own perspective. Re-adjust the blush.

Pitch (angle Y)
8. Move everything down for look-down, then use a temporary bend. When looking up, the forehead must not rise much; pull it back so it seems to vanish.
9. Move the facial features again on top of the face (extra travel). When looking up include the side shadow so the chin gets thickness.
10. Ears go the other way: up a little when looking down. Ear and face are not on one plane; treat the head as a sphere. Rounder chin.

Corners (diagonals)
11. Auto-synthesised corners look stifled. Apply a shear on each corner. Check that the chin tip lines up and the path is continuous. Slim the face with a brush, shear the features again, turn the head often to check the path, finish with a shear on the mouth.

### BV1BW4y1Z7ju static nine-axis with cat ears (50 s, 忒宝)

Depth: whole clip at about 1.3 s spacing, 0.3-6.3 and 27-50 s at 0.25-1 s, 8 frames on a grid. A clean parameter sweep with no physics, so good for numbers. Head width with hairband = 196 units.

| Point | Turn left dx/W | Look up dy/W | Look down dy/W |
|---|---|---|---|
| Mouth | -0.26 | -0.10 | +0.15 |
| Near eye / far eye | -0.25 / -0.17 | -0.11 | +0.13 |
| Bangs flower clip | -0.24 | -0.08 | n/a |
| Pigtail bow (back layer) | -0.02 | +0.12 | +0.02 |
| Ear tips | near -0.01, far +0.17 | +0.21 | n/a |
| Hair parting | n/a | n/a | about +0.18 |
| Neck | -0.015 | 0 | 0 |

MEASURED on grid. Looking up: face goes up 0.10 W while ears go down 0.21 W. Total relative shift 0.3 W.

- Diagonals add a tilt. Up-left at 38.4 s: eye line about 19 deg, bow line about 16 deg. Up-right at 45.05 s: eye line about 19 deg, bow line about 13 deg. MEASURED on grid. Pure X or pure Y poses have no such tilt.
- At the yaw limit the far pigtail bow is fully hidden and the back hair shell shows on the near side. Back hair is a full drawn dome, visible at 28-50 s once the hairband is off. SEEN.

### BV1vD421G7WZ bald head, face capture and nine-axis (33 s, 忒宝)

Depth: overview every 0.75 s, 18-33 s every 0.6 s, 4 frames on a grid. Face width front = 204 units.

Turn right limit (20.61 s): mouth +0.45 W, chin +0.40, near eye +0.41, far eye +0.27, ear +0.15. Near eye width 0.81 of front, far eye visible width 0.32. Left limit (22.12 s): mouth -0.50, chin -0.47, near eye -0.44, far eye -0.31, ear -0.16. MEASURED on grid.

- The contour changes character: forehead, dent at the eye socket, nose bump, dent, lips, chin. Far iris is cut by the contour. SEEN.
- This is near profile, further than MiraZ needs.

### BV1PYRkBAEmN "100h+ rig, how much detail" (100 s, 曦城)

Depth: whole clip every 1.2-2.2 s, 0.2-3.3, 4.6-7.7, 43-46.1 s at 7.5 fps, 8 bald-head frames on a grid. Captions read.

Bald head, skull width 217 px (screen) near front at 48.30, 230 turned at 47.09:
- Mouth sits 0.01 W off skull centre near front, 0.30 W when turned. MEASURED.
- Far/near eye width ratio 0.86 near front -> 0.56 at 47.09 and 0.54 at 43.02. Eye-to-eye distance 0.49 W -> 0.39 W. MEASURED.
- Skull gets about 6% wider when turned, because the back of the head comes out. A flat squash would make it narrower. MEASURED.
- A soft pink rim shadow about 0.06 W wide appears only on the back side of the skull when turned, and is absent in front. Skull highlight stays on the lit side. MEASURED width, SEEN behaviour.
- Neck leans and bends with the head; choker wraps round it. SEEN.
- Torso yaws so far that the chest pendant moves from centre to near the body edge; the near arm comes in front, the waist sash wraps. SEEN 4.6-7.7 s.
- Author: every skirt layer has its own physics; ears react to brows and eyes; gestures were adapted for all three outfits. REPORTED.

### BV1eQ1czxELt eye physics without jelly look (50 s, ZkSakana)

Depth: overview every 1.3 s, 46.2-48.4 s every 1-2 frames, two editor frames enlarged. The editor numbers were not readable at 360p.

- One-eye blink: close 46.45 -> 46.55 = 3 frames; shut about 2-3 frames; open 46.65 -> 46.75 = 3-4 frames. After opening, lash tip and iris keep settling about 5 more frames. MEASURED.
- Closed lash line lies at the lower lid, curves downward, and the outer wing rotates down instead of just sliding. Lid skin and crease stay visible above. SEEN.
- The parameter list has separate physics rows for left and right eye highlight, and many rows for front hair pieces. SEEN.

### BV1ZC411W7WX eye and brow nine-axis (2:24, 春鹿村村)

Depth: overview every 3.2 s, captions read, 6 enlarged frames.

- Open, closed, neutral and smiling eyes were each tuned for the angles. Doing lash perspective before open/close caused trouble with ordering. Lash perspective: duplicate the lash twice, glue, paint weights, pull. REPORTED.
- Eye look-up and look-down change the shape of the upper lid arc, not only iris position. SEEN.

### BV1iz421R7y4 mouth shapes and linked features (79 s, 春鹿村村)

Depth: overview every 2 s, captions sampled, 12 enlarged frames.

- Mouth to one side pulls brow, lid and cheek of the same side (34.2 s: one brow dips, eye squints, mouth puffs). SEEN.
- Open mouth: separate small round "o" and wide smile, not one scaled shape. The author draws a flat closed mouth split into parts and bends the lip bead in the rig. SEEN and REPORTED.

## 3. Body, neck and hair

### BV1B3yGzbEtN "look at this body motion" (46 s, 黑原缚)

Depth: overview every 1.2 s, 2.0-4.6, 7.2-9.2, 22.6-24.6 s at 7.5 fps, 22.6-24.3 s tracked every frame. Close-up and full body are on screen together.

Full figure about 330 px tall, sideways range: head 29 px (9%), chest 25 (7.5%), hips 11 (3%), knee 11 (3%), shoe 0. MEASURED.
- Hips and knee go opposite to the chest: chest rightmost 292 with skirt edge leftmost 305; chest leftmost 273 with skirt edge 316. Hand also counter-swings. MEASURED.
- Close-up: mouth range 83 px, bow under the neck 70 (0.84), chest badge 54 (0.65). MEASURED.
- One sweep takes 21-27 frames (0.7-0.9 s).

### BV1whFBeTELN painted adult woman, long wavy hair (49 s) - closest to MiraZ in type

Depth: 0.2-3.3 s at 10 fps, rest every 0.8-1.1 s, 0.63-2.6 s tracked every frame.

Range: mouth 75 px, neck choker 41 (0.55), pendant 47, navel 64 (0.85), right hair lock 49, left shoulder curl 26. MEASURED.
- Mouth hits its left extreme at about frame 15-18, right hair lock at 24-30: 9-12 frames (0.3-0.4 s) late. MEASURED.
- The head path is an arc: mouth y is 267 at the left end, 289 while crossing back through the middle, 266 on the right. About 22 px of dip for 75 px of sweep. MEASURED.
- Left outer curl swings, rebounds and swings again (x 27 -> 52 -> 37). MEASURED.

### BV1WaR7BoE7N hair physics and nine-axis, cat ears (24 s)

Depth: every 0.55 s, 3.0-5.4 s at 10 fps, 14-24 s every 0.4 s, 3.03-4.6 s tracked.

- First turn: near iris -49 px, bangs -57, collar -28 (0.57 of the eye). MEASURED.
- Bangs lead the lower lock by about 2 frames at the start. Loose side tail first swings +26 the opposite way, and turns round about 5-6 frames after the head reverses. MEASURED, one lock each; the mouth and later lock tracks slipped and were dropped.
- Ears twitch and fold separately from the head (11.25, 21.6-23.6 s). SEEN.

### BV1tiE7z4Eyh flexible body nine-axis (49 s)

Depth: every 1.2 s, 20.5-25 s at 6 fps, 4 frames on a grid.

- Head sweeps about 18% of figure height, feet fixed, hip belt tilts about +8 / -7 deg, eye line rolls about +/-36 deg (extreme demo). About 0.83 s from side to side. MEASURED on grid.
- Author binds body X and body Z with selectable sign and has a leg-spread switch, giving eight combinations. REPORTED.

### BV1qLgr6zECC forward lean (10 s)

Depth: every 0.27 s to 6.3 s, every 0.13 s to 9.6 s. Leaning in makes the chest grow more than the head and hides the waist: perspective by scale. SEEN.

### BV1qjhz6XEkD and BV1FWpj63Eya (西门小昭's own channel, 427k and 139k views)

Depth: qjh: overview, 0.1-1.9, 4.2-6.0, 11.8-14.1 s at 15 fps. FWp: overview, 1.6-5.0 and 61.2-64.6 s at 10 fps, 4 enlarged.
- Laugh with closed arcs -> half-lid frown -> neutral in about 1.3 s; lids, brows, mouth and head tilt change at different moments (0.4-1.7 s). SEEN.
- Smirk pulls one mouth corner first (13.2-13.6 s). SEEN.
- While she reads, the head drifts all the time by small amounts and never freezes. SEEN.
- Bangs cast a soft warm shadow on the forehead; eye crease is a thin red-brown line; lower lashes are short strokes. SEEN 61.4-63.1 s.

### Others

- BV1rmjA6REWD (60 s): overview, 8-11.6 s at 7.5 fps, 30.6-33.3 s at 10 fps. Long twin tails stay wide and trail the turn. Expression change plus camera push. SEEN.
- Overview only: BV13JwhzZE7d, BV1hw4Rz9Eox, BV16yNueaEE3, BV1aR2HYBEw7 (hand-drawn style, not relevant). First 10 s only, by accident: BV1P1HSzHE9u.

## 4. What this means for MiraZ (GUESS, derived from the numbers)

1. Give each layer its own yaw travel. Starting ratios, mouth = 1.0: bangs 1.1-1.45, nose slightly above 1, near eye 0.95, far eye 0.65-0.8, ear 0.33, collar 0.1-0.55, back hair -0.1 to +0.2. Total mouth travel about 0.26 of head width at the end of a normal turn, not 0.45.
2. Warp left and right halves separately: far eye down to about 0.55 of the near eye, eye gap to about 0.8 of front, skull 0-6% wider, never narrower.
3. Pitch: face and ears move opposite ways. Forehead pulled back when looking up.
4. Author four diagonal keys with a 13-19 deg shear or tilt. Do not add X and Y.
5. Neck and torso: choose per performance. Quiet (西门小昭): collar 0.05 of the face plus a small dip. Lively: collar 0.55, chest 0.65-0.85, hips opposite, feet fixed. A stiff neck needs a mid-value at the neck top, not head-only motion.
6. Path is an arc with a dip near the centre, around a quarter of the sweep width for a lively model.
7. Hair in chains: roots with the head, locks 0.05-0.4 s late, longer = later. Let some curls rebound once.
8. Blink: 2-3 frames shut, 2-3 hold, 3-4 open at 30 fps, then a few frames of settle. Use a longer blink of 0.4-0.5 s to cover a large direction change, starting 3-4 frames early.
9. Change shading with the angle: rim shadow on the back side, jaw line fading, chin underside when looking up.

## 5. Not watched / limits

- Resolution was 360p. Mesh details, physics numbers and fine line quality were not readable. The site offered 1080p only with sign-in; not used.
- One page load returned HTTP 412 and then loaded normally by itself. No check was solved or bypassed.
- Sound, comments and danmaku were not studied.
- BV1EChh6AEmP (body XYZ lesson, 1:51:18) and BV1dXqRY1EKv (body xyz, 33:55) look highly relevant and were NOT watched.
- Performance clips are tracked by a camera; how much is the rig and how much the performer or editor cannot be separated from the video.

## 6. Catalogue

W = watched closely, O = overview only, T = title and stats only (from search or related list).

| Id | Title | Author | Length | Depth |
|---|---|---|---|---|
| BV19NddBQEeh | 26.新v预备备中... 怼脸16连拍 | as渡鹤 (repost) | 0:35 | W |
| BV1Hw411W7Fy | 如何拥有丝滑九轴 | 桃桃儿w | 21:46 | W (captions) |
| BV1BW4y1Z7ju | 静态九轴展示, 后脑和猫耳 | 忒宝 | 0:51 | W |
| BV1vD421G7WZ | 镰恩的光头面捕与九轴 | 忒宝 | 0:34 | W |
| BV1PYRkBAEmN | 工时100h+的万元级建模能有多少细节 | 曦城城城城城城 | 1:40 | W |
| BV1eQ1czxELt | 眼整体物理, 不要像果冻 | ZkSakana | 0:51 | W |
| BV1ZC411W7WX | 眉眼九轴 透视制作 | 春鹿村村 | 2:25 | W |
| BV1iz421R7y4 | 口型制作 五官联动 | 春鹿村村 | 1:19 | W |
| BV1B3yGzbEtN | 谁懂一下这个身体动态 | 黑原缚Kurohara | 0:47 | W |
| BV1whFBeTELN | 厚涂御姐系建模 | 茜原Sihuan | 0:50 | W |
| BV1WaR7BoE7N | 头发物理及九轴展示 | 猫头Mokoto | 0:25 | W |
| BV1tiE7z4Eyh | 可以随意切换形态的超灵活身体九轴 | 海幻Umi | 0:49 | W |
| BV1qLgr6zECC | 搓搓大角度前倾 | 一绪临 | 0:10 | W |
| BV1qjhz6XEkD | 僵尸只是在查看你的配料表 | 西门小昭 | 0:15 | W |
| BV1FWpj63Eya | 这条视频，是一个邀请函 | 西门小昭 | 1:29 | W (parts) |
| BV1rmjA6REWD | 雾屿眠眠小魔女 | 水松涧 | 1:01 | W (parts) |
| BV13JwhzZE7d | 贵族千金少女 Elara | 兔兔纸OVO | 3:08 | O |
| BV1hw4Rz9Eox | 超灵动面捕 绒绒 | 糖爪工坊 | 1:29 | O |
| BV16yNueaEE3 | 实在是太优雅了 | 馒头星的馒头公主 | 1:32 | O |
| BV1aR2HYBEw7 | 谁说live2d不算真的动画 | C01同学 | 0:24 | O |
| BV1EChh6AEmP | Live2D教学14 身体主体XYZ轴 | 小夜_SAYO | 1:51:18 | T |
| BV1dXqRY1EKv | 油管live2d教程 身体xyz | zang臧 | 33:55 | T |
| BV1Qs4y1d7Bi | 3D head rotation trick, large-angle switching (translated title) | unknown | unknown | T |
| BV191421o7gi | Animal ears 3.0, angles and physics (translated title) | 春鹿村村 | 1:19 | T |
| BV1BY411J7xJ | Animal ear build (translated title) | 春鹿村村 | 8:02 | T |
| BV1gH4y177ev | Brow and eye open/close, expressions (translated title) | 春鹿村村 | 0:42 | T |
| BV121uz67E8Z | Shoulder wrap parameters (translated title) | 春鹿村村 | 0:35 | T |
| BV1r44y1K7hV | Crooked mouth (translated title) | 春鹿村村 | 12:59 | T |
| BV114rsYdEbN | 大角度九轴+高精度嘴型 | 逐尾鲨 | 0:46 | T |
| BV1Mt42187q4 | 一个可爱卤蛋九轴 | 七口Chico | 0:40 | T |
| BV1MC4y157tF | 帮我看看九轴 | 蛋黄史莱姆 | 0:37 | T |
| BV1TX4y1t7xc | 全口型+九轴适配的吐舌 | 糖糖锦鲤 | 1:04 | T |
| BV1yRgbzeEaR | 哼哼炫耀美丽九轴 | 陆用发电 | 0:18 | T |
| BV1Sm4y127xM | 想要脸部九轴美容吗 | 涅里Nyeri | 0:18 | T |
| BV1WYP2erEC1 | 做了好几个月的九轴展示 | 奚时 | 1:16 | T |
| BV1B14y1y7s4 | 优化了六个月以前做的模型 | 默师傅炒不完了 | 0:55 | T |
| BV1oE421T7CW | 新人向嘴巴开闭教程 | 脑水回 | 7:16 | T |
| BV16ieneBEko | 手部物理 翻手思路 | 提摩提摩西 | 5:07 | T |
| BV1rV4y1k79N | 摇晃的尾巴教程 | 够不睡都天每 | 2:24 | T |
| BV1RoNB6jEGn | Live2D 5.4 Alpha新功能速览 | 卡米雷特 | 8:56 | T |
| BV1Lt4y1T7TQ | 面捕条件触发表情 | 花丸丸丶 | 19:52 | T |
| BV1rD421N7ib | 极限24h做出来的模型能有多灵动 | 纱纹_Rhodonite | 1:18 | T |
| BV1Rk2jBQExi | 顶级甜美姐姐的不心动挑战 | 奥莉Irina | 0:30 | T |
| BV1Cu411w7kZ | 姐系美人 | 余不绝 | 2:59 | T |
| BV1gfWpeKEUs | 优雅瑰丽 与蝴蝶共舞一曲吧 | 诸葛铁锤nb | 1:22 | T |
| BV1WB94BSEvq | 恋曲, 温柔白月光 | 摘星飞鱼 | 1:24 | T |
| BV1jcUkzpEyP | 2026迷因总结 | 西门小昭 search result | 0:17 | T |
| BV1xg486wEna | 我一个可以打十个 | 西门小昭 search result | 0:10 | T |
