> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Live2D Tutorial: How Set up your Model on Vtube Studio!

https://www.youtube.com/watch?v=HFRiQg4K0Do | length 952.7 s | seen at 1280x720, 30 fps

**Frames looked at: about 1,100.** 477 for the whole clip (one every 2 s, 0.5-952.3 s) and about 630 more in 22 detail sheets, some at every frame (1/30 s). A further 100 frames were only measured by script (edge of the hair), not looked at.
The time on each picture is the time of the video frame itself, not the time asked for. One cell in 000s_overview is out of place: it shows 30.93 s where 0.5 s should be; the real 0.5 s frame is in 930s_end_and_gap_frames. Some overview sheets repeat cells at the bottom.
It is a lesson longer than 15 min: chapters and all the automatic captions were read. Sound was off. Between the 2 s samples, parts without a detail sheet were not seen.

## What the clip is
A SOFTWARE lesson: export (0-200 s), import (200-315), camera (315-494), sensitivity (494-675), icon (675-705), movement (705-750), physics (750-806), inputs and outputs (806-876), hand gestures (876-932), goodbye (932-952). About half the time shows menus.
Two models: a simple chibi girl (brown hair, few parts) and the teacher's fox avatar (0-10, 200-286 s). The girl has a simple design. This clip was used for settings and timing.

Units: FW = face width of that model, cheek to cheek. By eye +-10 %. Script values +-2 px of 1280.

## Settings shown (522s_settings_panels_enlarged)
| Setting | Value | What it did |
|---|---|---|
| Blink sensitivity | 50 at first, he settles near 70 (caption) | at 100 the eyes shut while he says he is not closing them: about 583.0-584.55 and 584.87-585.6 s, open only about 0.3 s between |
| Eye open sensitivity | 100; tried 0 | 0 gives a half-lowered, sleepy lid (613-616 s) |
| Mouth open / smile / brow | 10 / 60 / 30 | smile high on purpose "to look happy"; brows kept small because tracking shakes |
| Face angle X | in -30..30, out -30..30, smoothing 15 | head |
| Body angle X | in from face X -30..30, out 10..-10 (INVERTED), smoothing 20 | body answers 1/3 of the head and slower |
| Physics strength | 50, tried 100, then about 70 | |
| Wind | 0; tried 100 | he keeps 0: wind fights the real physics |
| Dragging physics | 0; tried 100 | hair answers when the whole model is moved |
| Expression fade | 0.5 s | gesture held 0.50 s before it counts |
| Movement Y | he advises little | with feet on the floor, up-down travel makes the model float |

## Hair
- Chibi: heavy fringe in one piece, two flicks per side, long back hair, two-leaf tuft. About 10 orange highlight dabs in a broken band, soft edges, in groups of 2-3. They stay on the hair during the turn; I saw no separate slide.
- Head turn 842.5-843.5 s, measured (842s_head_turn...): head side moved 74 px = 0.28 FW; lower back hair moved 32 px = 0.12 FW, i.e. 43 % of the head.
- Head at 90 % at about 843.27 s, lower hair at 90 % at about 843.6 s: **delay about 0.3 s**. Hair then creeps on for about 0.5 s more. **No overshoot measured.** The hair is soft and slow.
- Wind at 100 (780-781.7 s): the lower hair edge moved only 1-3 px against the head (about 1 % of the head-with-hair width). Very weak at the outline; inner strands not measured.
- Drag physics (799-806 s): the model is thrown about 0.2-0.5 FW; hair swing is small. Not measured.

## Ears and tail
- Girl: small human ears at the hair edge, no tail.
- Fox: tall ears, roughly 1/3 of the hood width high, black tips with a red line, white rim, inside fading from red to white, loose fur at the base. In 274.0-275.0 s they follow the head as one stiff piece; I saw no twitch or fold.
- Under the fox hangs a striped pole or tail with a gold bell. It swings a little; not measured.

## Skin, shade, texture
- Skin peach. **Lines are red, not black**, and brighter at cheek and chin. This makes simple skin look warm.
- Cheeks: one soft pink patch under each eye, no edge, about 0.25 FW wide, always on, plus a pale lighter spot on the nose bridge. No cheek squash seen with the smile.
- Dark brown inner back hair behind the neck gives the depth. No clear cast shadow of fringe on the face in the close-up (574.5 s).
- Clothes: flat pink, one darker fold band under the chest, red lines. No fabric texture.

## Eyes
- Iris about 0.155 FW wide, 0.22 FW high; violet, darker top, 4 pink dabs at the bottom, white pupil dot and one white round light top left. Upper lash dark wine colour with 2-3 points outside.
- Brows show THROUGH the fringe.
- Girl's blink (660 s, every frame): open 660.37, half 660.40, shut 660.43-660.50, open 660.53. **Closing 0.07 s, shut about 0.10 s, opening 0.03 s.** Next blink 0.5 s later: a double blink.
- Fox blink (274 s): closing 0.13 s through slanted slits, shut about 0.20 s, open again in ONE frame. Rule for our rig: never open in one frame.

## Mouth, corners, tongue, teeth
Best close-up of the clip: 638s_mouth_1-30s_steps.
- Closed line 0.125 FW wide. Talking wide: 0.12 x 0.047 FW. Round "o": 0.08 x 0.077 FW. So width drops to 2/3 while height grows 1.6 times.
- Wide to round 0.07 s (638.40-638.47). Round to closed 0.30 s (638.50-638.80), passing the wide shape on the way. **Opens fast, closes about 4 times slower.**
- From closed to open can be one frame (640.00-640.03), which looks like a jump.
- Tongue: one pink-red mound at the bottom, about 1/3 of the opening, flat when wide, rounder when round. It never lifts or comes out. No teeth on the girl.
- Corners: closed mouth is a flat line. Smile: corners rise and the line bends down in the middle, 949.6-949.8 s (about 0.2 s), held until the fade at 950.6 s. Lids and cheeks do NOT join in, so the smile stays small.
- Fox: jagged white hood teeth as a frame; small yellow mouth with a cat-like W upper edge.

## Neck and body in the turn (842s_862s_neck_body_compare)
- From the front the chin COVERS most of the collar: about 0.06-0.08 FW of collar is visible.
- Head turned and tilted: on the far side the chin still sits on the collar; on the near side about 0.2 FW of collar opens up. The neck does not get longer, the chin slides over a fixed collar.
- The girl wears a high collar, so no bare neck is seen. Skin shading of a neck could not be judged.
- Same-way body (842-844 s) leans with the head. Inverted body (862-865 s): chest goes a little the other way, hips and feet stay still. It gives a soft S-curve and reads livelier.
- No body bounce, no breathing measured. Her arms hang, hands never move, legs are fixed.

## Arms (fox)
- 200.13-200.37 s, every frame: both hands come from behind the skirt cape to above the ears in about 0.23 s. Hands grow in from small, bracelets fade in at 200.30 s. The whole body rises with it, by about 0.3 of the hood width. No clear overshoot; pose then held over 1.2 s.
- 273-279 s: one hand held up with a pen while talking; fingers stay still.

## Decorations
Fox only: mask-hood with red marks, fur ruff, thick red rope loops, gold rope collar, paper streamers, name strip, bead bracelets, layered cape (white, black, red, blue). Many materials with one repeated red: this is what makes it look rich next to the girl.

## Expressions and effects
- Gesture shown at 924-930 s: he says the girl turns angry with the hand up. In the frames the change is small: lids and brows a bit lower. I could not separate it from her normal frown.
- No effects (tears, sparkle, blush change, sweat) in the clip. The man's face and thumbnail pictures are inserts, not model parts.

## Could not judge
Physics strength 50 against 100 in numbers (his head moved differently each time); inner hair strands; ear physics; neck skin; side or back views; any tail with fur; anything between 2 s samples where no detail sheet exists.
