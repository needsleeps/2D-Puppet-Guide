> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# yK2uMQV7Afw: How to Make a Full-body 2D VTuber Model | For Beginners (4/10)

Channel: Syafire. Length 2228 s (37:08). Lesson longer than 15 min, so chapters and the full auto captions were read and the key parts viewed closely.

## How it was watched
- About 1,087 correctly timed frames viewed (some moments appear in more than one sheet): 627 overview, 460 close or dense.
- Overview: every 3 s for 63-162 s, 165-285 s and 735-2226 s; every 10 s for 288-728 s (deformer set-up, almost no movement). Thin spots: nothing viewed at 15-25 s and 27-37 s.
- Dense: 3-15 s (0.25 s steps), 50-56 s (0.1 s), 52.4-53.3 s (1/30 s), 1018-1026 s (0.2 s), 1378-1411 s (1 s), 2178-2185 s (0.1 s), 2182.5-2183.3 s (1/30 s), 2185-2216.5 s (0.5 s).
- Quality: mostly 360p, a few stills 720p. 1080p would not load. A first fast pass of about 600 frames had wrong time labels; it was thrown away and is not counted.
- Sizes were read by eye from screenshots; treat as +-5 to 10 %. N = nose width, roughly 0.2 to 0.22 of face width.

## Chapters
0:00 intro; 1:03 warp deformers; 12:24 eye movement; 17:15 blinking; 23:43 brows; 28:56 mouth; then export and VTube Studio test (about 34:00 on).

## Structure taught (captions 2:06-12:20)
- Order: body warp Z > (leg L / leg R rotation, body Z rotation at the navel) > body warp Y > breath warp > neck rotation > face rotation at the chin > eye L / eye R warps > iris position warp.
- Each eye highlight group has its own warp: large highlight, second highlight, glow dots. Reason given (11:18): separate pieces allow lively, bubbly eye physics later.
- Brow: brow > position > angle (three nested levels), plus a form key on the brow art itself.
- Practical fault shown: a part left outside the iris warp stays behind when the eye moves (13:16).

## Eyes and gaze (795-1026 s)
- Sideways look: iris travels about 0.22 of eye width; its edge nearly reaches the inner corner and stops there. White highlight travels with the iris.
- Advice (13:39): do not go too far; check in a mirror.
- Up/down travel is clearly smaller than sideways. Not measured precisely.
- Diagonal corners were auto-made, one eye went wrong and was corrected by hand (16:12-16:35). Lesson: always inspect all four diagonals.
- Mouse follow test 1018-1026 s: only the irises move; lids, brows and face stay still, so it looks flat. No overshoot seen at 0.2 s steps.

## Blink (1035-1423 s)
- Keys: 1.2 wide, 1.0 normal, 0.8, 0.0 closed. The extra 1.2 key gives surprise or liveliness.
- Upper lid does nearly all the work: about 0.53 of eye width (0.64 N) from widest to closed. Lower lid hardly moves.
- Closed lid is a thick, slightly sagging black band, about 0.23 of eye width thick, a little thicker than when open. It lies at the old lower lid height. The dark red outer wing stays and drops with it.
- Eye white is squeezed under the lash. Highlights are faded to 0 opacity instead of being squeezed.
- Visible fault before the fade (1384-1393 s): the white highlight floats over the fringe and skin above the closed eye. Check this on every layered eye.
- Brow and cheek do not react to the blink in this build. We would add that link in our rig.

### Blink timing, 1/30 s
| Clip | closing | fully shut | opening | total |
|---|---|---|---|---|
| Host 52.47-52.70 | about 0.07 s | about 0.07-0.10 s | about 0.10 s | about 0.23 s |
| Host 52.80-53.28 | about 0.07 s | about 0.30 s | about 0.10 s | about 0.48 s |
| Test model 2182.67-2182.97 | about 0.07 s | about 0.17 s | about 0.07 s | about 0.30 s |
- Two host blinks start 0.33 s apart: a short one, then a longer one. Uneven pairs read as natural.
- This is camera tracking, so the timing is partly the performer and the tracker.

## Brows (1548-1731 s)
- Up/down, left/right, angle and form are four separate controls. Up is about 0.1 of face width, down about 0.05 (rough).
- Angle: the inner end goes down for anger; left and right are mirrored by hand. Form pulls the brow into a flatter, sad curve.
- Brows are drawn over the fringe, so they stay readable at every height.

## Mouth, corners, teeth, tongue (1752-2035 s)
| Time | Shape | corner to corner | lip height | opening |
|---|---|---|---|---|
| 1752 | closed | 1.93 N | 0.70 N | 0 |
| 1791 | open | 1.83 N | 1.13 N | 0.40 N |
| 1872 | narrow toothy smile, unfinished | 1.85 N | 0.94 N | teeth fill it |
| 1935 | open smile / middle | 1.83 N | 1.16 N | not measured |
| 1980 | moving to O | 1.48 N | 1.22 N | 0.56 N |
| 2013 | O | 1.34 N | 1.18 N | 0.51 N |
- From closed to O the corners come in by about 30 %, while lip height grows about 70 %.
- Corners: thin dark line running past the red lip with a small upturned end and dot. It keeps a hint of a smile even when closed. In the O it is pulled in but still sticks out, which looks slightly wrong.
- Upper teeth follow the upper lip; two fangs near the corners. Teeth are pulled inward for the O. No lower teeth seen.
- Tongue: one pink mound with a centre line at the bottom of the mouth, partly behind the lower lip. No independent tongue movement seen.
- Lip line, upper lip, lower lip, teeth, each fang and mouth back all have their own keys. A part without a key is left behind (30:00).
- The open lower lip and the O form (36:19) are thicker than our rig needs.
- Speech at 2183.0-2183.23: open to closed in about 0.10 s, closed to open in about 0.10 s.

## Host rig (0-63 s)
- Hair: many long locks with light rim line, broad pale highlight band across the fringe, violet crown shade, dark blue starry inner side. Curled ends. Sway delay and overshoot could not be judged.
- Ears: dark blue outside, lilac fur edge, dark red-violet inside with fur strokes. Height about 0.7 to 0.8 of face width. They follow the head; no separate flick seen in the dense parts.
- Head down, 50.9 s against 52.6 s: nose 0.15 of face width, collar bow 0.11, pendant 0.09. The falling share gives depth from face to chest. These are two poses, not one measured movement.
- Skin: warm pink-beige, soft shadow under the nose and chin, darker red-brown neck, pale nose tip. Tiny pearls under the eyes. Cheeks have no movement of their own that I could see.
- Decorations: pearls, pink bow with bell on lace collar, cord with blue pendant, small stars painted inside the hair.
- Expression: mostly calm, brows and small smile; no strong emotion or effect.

## Tracking test (2178-2217 s)
- Blink, brows, gaze and mouth work. Collar and chest shift together with the head, as one piece at this stage. The teacher says body and head are not rigged yet (36:49).

## Not present or not judged
- Tail: a blue tail tip is visible by the legs in the full-body view; never moves. Not judged further.
- Arms, legs, body bounce, poses, hair physics, cheek movement, tongue movement, particle effects: not taught here. The model stands still.
- Sound was muted; speech was taken from auto captions, which contain mistakes.
- Slider numbers on screen were too small to read; key values come from the captions.

## Files
Sheets are named by start-end second and subject. Best ones: 1752-2013s_mouth_key_shapes_large, 1385-1402s_blink_key_shapes_large, 0052-0053s_host_blink_30fps, 2182-2183s_tracking_blink_mouth_30fps, 0050s_0052s_host_face_large.
