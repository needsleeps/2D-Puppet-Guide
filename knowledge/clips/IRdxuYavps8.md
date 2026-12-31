> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Live2D Cubism Tutorial, full-body 2D VTuber model for beginners, 6/10 (channel: Syafire)

- URL: https://www.youtube.com/watch?v=IRdxuYavps8  Length 331.0 s in the player (playlist says 332). 1080p, up to 60 frames per s.
- How it was watched: about 1,100 pictures by eye, repeats included. Whole clip at 2 s steps (300-331 s at 1 s) on six sheets, then 0.03-0.1 s steps for the moving parts. For 291.0-310.1 s, 835 frames were held in the page and measured; every second one was looked at as an eye strip. Auto captions read to the end.
- FW = visible face width at eye level. "Tracked" = measured from pixels on held frames. All other numbers were read off the pictures by eye: about +-15 % on size, +-0.05 s on time.
- What this clip is: a lesson on blink/lip-sync settings, texture atlas and export. Most of 42-262 s is dialogs and a loading bar. It does NOT teach hair, tail, body or expression rigging.

## Order
0-13 talking intro | 14-40 previews of the series, shop page | 41-60 blink and lip-sync settings | 61-213 texture atlas | 214-249 export to moc3 | 250-320 Cubism Viewer (310.3-313.1 cut-in of the physics window) | 320.5-323.6 outro turn and smile | 323.6-331 end card with a 2D chibi loop.

## What the lesson says (captions and dialogs)
- 0:41-0:58 Eye blinking is ticked for EyeL Open and EyeR Open. For lip sync she says to tick mouth form and mouth open. (At 52 s only the two eye boxes are ticked on screen.)
- 1:06-1:30 Every part in the atlas must sit at 100 % scale, or the model looks blurry; a small source file cannot be rescued later. On-screen tip: 300 is a good resolution (86 s).
- 1:29-1:55 Out of space: add a second atlas and move parts over instead of shrinking them. Hers is 8192 x 8192; the list goes from 32 to 16384 px.
- 2:17-2:35 Automatic layout: margin 2 px, target Mesh, scale automatic, rotation allowed (147 s). Afterwards select all and check the scale is still 100 %.
- 2:42-3:30 8192 is fine for one VTuber model; go lower only for games with several characters.
- 3:45-4:20 Export as moc3, drag it into Cubism Viewer, Display All.
- 4:26 She says there is no physics in the hair yet in this model.

## Hair
- Long waves to the chest, straight-cut side fringe with one big swoop. Two front locks end in a large open hook curl at the chest, plus one thin wavy lock inside each. These hook ends are the strongest shape of the design.
- Sampled at 286 s (RGB, 7x7 px): crown 85/96/152, mid 105/146/189, lighter band 112/173/207. The crown turns violet, not just darker. Highlights are short mint-white strokes across the fringe, broken by the strand lines, and long thin ones on the front locks. (The sampled band is not the brightest stroke.)
- The inner back hair is deep navy with tiny white star specks (visible beside the neck, 1.0 s and 4.7 s). Cheap and rich.
- Fringe passes over the brows; the brows are still drawn readable on top.

## Ears
- Large: height about 0.8 FW, tip to tip about 1.8 FW. Navy outside, wine inner hollow (140/85/122), pale lilac fur with jagged ends over the hollow and at the base.
- In the presenter shots and in the Viewer they move rigidly with the head. I saw no twitch and no lag of their own.
- Chibi end card (326.6-326.9): ears do lag. The head has already dropped while the ears still point up and back (326.70), then they tip over to the other side (326.85), about 0.1-0.15 s late.

## Tail
- Physics window, 310.7-312.8: body swings left and right; the tail appears from behind the body on the far side afterwards. Body furthest left 311.75-311.80, tail furthest out 312.07-312.15: about 0.3 s late. First swing the same, 310.90 to 311.30, about 0.3-0.4 s. It is hidden again by about 312.4.
- In the Viewer (262-285) it hangs behind the legs with a curl at the ankle and stays almost still.

## Skin, shade, texture
- Sampled at 286 s: cheek 232/183/178, nose tip 249/210/199, chest 227/174/161, shadow under the chin 166/92/82, lip 204/78/82. The neck shadow is a warm red-brown, far more saturated than the cheek, not grey.
- Painted look: soft airbrushed blush over cheeks and nose, a small light on the nose tip, coloured line art (brown on skin, navy on hair, wine on clothes). No visible paper or grain texture; richness comes from painted folds, ribbing and lace.

## Mouth, corners, teeth, tongue (0.9-1.7 s at 1/30 s, best part of this clip)
- Lips about 0.34 FW wide when shut; 0.39 FW with the thin dark corner ticks that run past the lips and curl up.
- Closed to fully open 0.07-0.10 s (1.23 to 1.33); open to closed about 0.07 s (1.40 to 1.47); full syllable about 0.3 s.
- When opening, the upper lip stays in place under the nose; the lower lip goes down about 0.05 FW. Inner opening about 0.08 FW high.
- On the wide open shape both corners rise about 0.03 FW. On the round shape (1.63-1.67) the lips narrow by about 20 % and the corner ticks stay out.
- Upper teeth are one white band with two small fangs (each about 0.035 FW). First only the white band shows (1.27), then fangs, then tongue: a clear order.
- Tongue: a pink mound with a centre groove at the bottom of the opening, visible only from about half open. It does not travel on its own.
- Lower teeth: none seen.

## Cheeks
- Painted blush only, plus small pearl gems under the outer eye corners. No cheek lift or squash seen, even in the smile at 323 s.

## Eyes and expressions
- Automatic blink in the Viewer (tracked frames at up to 60 per s; 292.8, 300.85, 301.6): closing 0.05-0.08 s, shut 0.08-0.12 s, opening 0.10-0.13 s, total 0.25-0.30 s. Opening is slower than closing.
- Six blinks between 291 and 310: 291.35, 292.88, 294.73, 300.87, 301.62, 307.52. Gaps 1.5, 1.9, 6.1, 0.75, 5.9 s: irregular, once a quick double. (There seems to be an edit cut near 303.4, so the last gap is not certain.)
- Shut eye is one thick black lash curve with a wing at the outer end, no lower line.
- Presenter: right brow higher than the left most of the time, which gives a sceptical, proud look (1.0, 4.7 s). Useful for a haughty face. Her tracked eyes shut for up to about 1 s (3.5-4.5): camera tracking, so not used as blink timing.
- Outro 322.75-323.0: eyes still shut, head starts to move, then eyes open DURING the turn (322.90) and the smile opens on arrival. Head moves about 0.5 FW sideways and 0.15-0.2 FW up in 0.25 s, then holds. Hardly any overshoot.

## Body, breath, arms, legs
- Viewer idle (tracked at the mouth, 291-303 s): smooth up-down wave, period about 3.1 s (tops 293.25, 296.28, 299.47, 302.60; bottoms 291.57, 294.80, 297.82, 300.92), travel about 0.085 FW from top to bottom. Sideways drift under 0.01 FW.
- The Viewer model follows the mouse with head and body (265-290), but hair and tail do not lag there.
- Arms, hands and legs keep one pose the whole time. No bounce of the chest or clothes that I could make out.

## Decorations and clothes
- Pink ribbon choker with lace edge, metal ring and grey pearl; twisted cord necklace with a blue drop stone; big pink bows behind the hair at ear height; face gems; nose ring; blue forehead gem half under the fringe.
- Off-shoulder pink cardigan with ribbed edge and buttons, cream lace top, pleated cream skirt, long patterned stockings. Extra outfit parts wait in atlas 2: black T-shirt, overalls skirt, bun hair in about 15 pieces.

## Effects: chibi wink loop (324-331 s)
- A drawn loop, about 1.85 s per round (winks start near 324.85, 326.67, 328.6, 330.4).
- 326.3-326.6 the head turns away and slightly down as wind-up, hair fans out (0.3 s) | 326.63 hands come up | 326.67 wink, 1-2 frames later white star burst from the winking eye | stars fly outward and are gone by about 327.0 (0.3 s) | pose holds to 327.27 | snaps back in about 2 pictures.
- Head drops about a quarter of a face width into the wink. Hair ends still swing forward at 326.73-326.83, after the head has stopped.

## Could not judge
- Sound against mouth shape: watched muted.
- Eyelid in-between shapes between two frames; hair strand count; physics settings (text in the 311.5 s window is too small to read).
- Tail and hair travel in FW during the physics cut-in: figure is small, only timing is given.
- Whether the presenter's hair lags in the 323 s turn: hair moves with the head, any delay is below what I could separate.
- One end-card frame near 330.9 s did not load in time and was not used.
