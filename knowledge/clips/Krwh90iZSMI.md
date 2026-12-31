> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Krwh90iZSMI - simple body anglex x&y rig (Live2D 4.2 lesson, chupuko)

URL: https://www.youtube.com/watch?v=Krwh90iZSMI   Length: 2034 s (33:54). Recorded 2026-12-29.
Model: girl with dark-tipped grey hair, side tails, denim overalls, striped shirt, heart pendant, heart belt buckle, bracelet, socks. No tail, no cat ears.

## How it was watched
- Lesson longer than 15 min: chapters and the whole auto caption track (255 lines) were read.
- Overview: every 2 s from 0 to 2032 s, about 1,017 frames (360p, small cells). Not watched as running video, no sound heard.
- Close sheets: about 369 more frames (720p/1080p), steps 1/30 to 1/10 s for movement. Total looked at: about 1,386.
- 202 further frames (1897.6-1898.5 at 1/30 s, 1900-1911.5 at 1/15 s) were measured by script only (top of hair, hem of trousers), not looked at one by one.
- "px" = pixels of the 1920x1080 video unless said otherwise. Percentages read off sheets are +-10 % or worse.
- In 1726s_physics-settings.jpg the cell labelled 1712 is a wrong (stale) frame. Ignore it.

## Chapters
0:00 intro | 1:27 parameters | 3:01 body X (overalls 4:36, straps 7:32, shadow 8:03, shirt 8:11, necklace 9:02, belt ~10:34, arms 10:54) | 13:13 neck shadow on head angle | 15:30 body Y (whole upper body 15:58, legs 16:10, arms 20:45, torso ~24:44) | 27:58 physics | 31:05 preview | 32:19 outro

## Rig structure (said and seen)
- Tracker input BodyX/Y/Z is separate from "body X/Y/Z physics" (range -30..0..+30). All shapes are keyed on the physics parameter, so tracking passes a pendulum first and gets bounce. Head angles are built the same way. (1:26-2:58)
- Body X moves the TORSO only, legs stay. She calls it a "twist of the body"; moving legs too is a matter of taste. (2:58-3:23)
- Body Y order: one warp for all but the legs, up/down; then each leg; then arms; then torso stretch; last, corrections in small warps.
- One side is rigged, copied and reflected. For X the parameter is mirrored too; for Y it is not (both legs go the same way). (19:50)
- She says a movement that looks subtle in the editor reads much stronger in use. (13:19)

## Body X, torso turn (450s_bodyX-torso.jpg, 212s_layers-necklace-belt.jpg)
- At full turn the pocket centre moves about 10 % of bib width against the belt buckle (464 s one way, 466 s the other). Bib, straps, pendant go with it; the shoulder outline hardly moves.
- Near side of the bib bulges out past the shirt, far side is pulled in.
- "Top plus": a hidden extra piece of overalls beside the arm opening, outside the main warp. It stays while the front slides, so cloth seems to wrap round the side. (5:42-6:58, close view 362 and 402 s)
- The overalls' shadow on the shirt is its own layer, reshaped so it shows on the other side when she turns. (7:44-8:09)
- Order of separate warps: overalls, straps, shadow, shirt, pendant, belt, arms, shoulder skin.
- Arms: on a turn, one arm is pushed in under the sleeve/shoulder and the other out a little. (11:18-12:01)

## Neck and neck shadow (850s_neck-shadow_angleXY.jpg)
Measured in sheet px; neck width = 102.
- Front view (866 s): chin to collar line about 81 = 0.8 neck width.
- Looking up (886 s): chin rises about 53, visible neck about 134 = 1.3 neck widths. So this neck gets longer as well.
- What hides it: (a) a grey-brown under-jaw plane appears between chin line and neck; (b) the neck shadow is a separate layer with its own angle X/Y warp, still covers roughly the upper half and has a slanted lower edge; (c) side locks cross the neck edge.
- On a side turn (872, 876 s) the shadow follows the jaw and fills the neck on the side the head leaves. Corner keys use "extended interpolation" and are touched up by hand. (14:41-14:55)
- She strongly recommends a separate neck shadow because it adds depth. (14:32)

## Body Y, up and down
Legs (1128s_legs-bodyY.jpg)
- Path with points at hip, knee, ankle, below the foot; end points outside the warp. (18:32)
- Up (+30): legs straight, on tiptoe. Down (-30): knees go in, shins and hems go out. Hem to hem width grows about 24 % (75 to 93 sheet px); hips keep their width.
Arms (1302s_arms-bodyY.jpg)
- A warp box enlarged so its centre sits at the shoulder works as a rotation joint. Read off the box: about 8 deg out when up, about 11 deg in when down. The 45 deg at 1302 s is only a demonstration.
- The opposite sign is also fine; she suggests trying both. (21:12-22:18)
- Rotation makes the armpit/sleeve go wrong; repaired by keys on the other warp and by redrawing the sleeve mesh. (22:18-23:52)
Torso (1516s_torso-bodyY.jpg)
- Up: chest pushed up and torso stretched, sleeves flare. Down: torso shorter and narrower at the shoulders, sleeves drop. Then every small part gets its own correction.

## Physics values (1704s_physics-input-output.jpg, 1726s_pendulum-values.jpg)
| | input | effect | pendulum length | shaking | reaction | overall accel. | output scale |
|---|---|---|---|---|---|---|---|
| body X | Body X, angle | 100 | 10 | 0.8 | 1.0 | 1.5 | 40 |
| body Y | Body Y, angle | 90 | 15 | 0.8 | 1.0 | 1.5 | 44.149 (output shown 90.5) |
- Headers are cut in the picture ("Dura...", "Shaking i...", "Reaction...", "Overall a..."); I read them as length, shaking influence, reaction speed, overall acceleration.
- One pendulum each. Normalisation of angle -35/0/35, position X -25/0/25. Large scale because the parameter runs to +-30. She says to tune it in the tracking program, not only in the editor. (30:19)

## Measured body bounce (1894s, 1900s, 000s sheets + script)
Random preview, 1900-1908 s; model is about 715 px tall.
- Top of hair: highest y=236, lowest y=291: 55 px = about 7.7 % of body height. Hem: 871 to 898, 27 px = 3.8 %. The head travels twice as far as the hem, so the rest is squash of legs and torso.
- Rise 1900.27 to 1901.73: 50 px in about 1.5 s. Small dip back of 14 px (28 %) at 1902.4, second rise 1902.87, then drop 38 px in 0.95 s.
- Next: up 47 px in 1.3 s (1903.9 to 1905.2), down 48 px in 1.9 s. Slow at both ends, fastest in the middle (about 4-5 px per 1/15 s).
- Head and hem reach their ends within about 0.07 s of each other: same parameter, no overlap. Our own rig can delay the chest, arms and hem.
- Single-frame jumps of 40+ px at 1897.8, 1898.37 and 1908.2 are in the recording (restart or capture skip, cause unknown). Not a timing to copy. Because the input is random I cannot say how much of the 14 px is pure overshoot.
- Intro, centre picture (0.3-6.6 s): squat about every 0.8 s, down 0.2-0.3 s, up 0.2-0.3 s, arms out at the top and close to the body at the bottom. Livelier than the slow preview; it may be sped up.

## Hair (1960s_side-tail-hair_step0.033.jpg, 1960s_nod-talk_step0.067.jpg)
- Fringe is several long pointed locks crossing between the eyes; thin dark outline, dark tips fading to grey, one thin light line and one dark curved shine line on the crown.
- Nod 1960.5-1961.0: crown drops about 120 px (about one third of face width) in 0.27 s, back up in 0.2 s. Second nod down about 0.3 s, up about 0.3 s.
- The side tail swings outward and its crossing thin ends fan out while the head goes down, then hang closer together on the way up. Tip is lowest within 1-2 frames of the head: little delay.
- Looking down also shows more crown and shortens the face; the head is not just moved.

## Mouth, teeth, tongue (1961s_mouth_step0.033.jpg)
- Open smile: about 19 % of face width wide, 16 % high. Shape is a rounded V: wide top edge, small upturned corners, narrow bottom.
- Inside: white upper teeth band, small fang point at the corner, pink-red tongue filling the lower half, no hard line between tongue and mouth floor.
- Forms seen: open V smile, flat grin with teeth only (1962.43, 1962.67), small round o (1962.23), tiny teeth slit (1962.27), closed curve (1962.83).
- Forms switch in 1-2 frames (0.03-0.07 s); 1962.20 to 1962.23 goes from open V to small o in one frame. Looks lively but jumpy.
- Lower lip is only a small warm tint under the mouth.

## Skin, shade, cheeks, texture
- Warm beige skin with red-brown outline (not black). Shadow on neck is a warm dusty rose, soft at its lower end.
- Blush: large soft orange patch from under the eye to the cheek edge plus a few short thin red strokes. Constant in this clip; no cheek puff seen.
- Nose is a dot and a small white highlight.
- Clothes: painted grain, stitch lines, soft creases, thicker outer outline. Metal parts have hard white shine against dark grey; this contrast makes small parts look rich.

## Ears
- Human ears with earrings, partly covered by hair. Not animated by themselves. Nothing for cat ears.

## Decorations
- Chain drawn link by link; heart pendant has its own mesh and warp and shifts and skews with the torso turn (552-574 s). Belt buckle, strap buckles and bracelet each move with their part.
- Captions say other guides use glue or blend shapes for jewelry; not shown here.

## Expressions, effects
- Outro: soft smile, open smile, half-lowered lids, brows mostly calm. No effects, no strong emotion.

## Could not judge
- Tail, cat ears, cheek puff, hand/finger acting, body Z lean, steps: not in this clip (Z and steps are announced for the next lesson).
- Real delay between input and body: input is not visible in the preview.
- Sound; fine texture in the 2 s overview.
- The outro was checked densely only at 1960.0-1962.9 s; elsewhere every 2 s.
