> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 1YkJsVhBna0 - Live2D Showcase, "RuriSee"

- Length 97.2 s. Model on screen about 2.0-92.6 s. 0-2 s is a logo, 93-97 s an end card.
- Layout: large bust view plus a small full-body view of the same rig at the left (x 0-0.35 of the frame) for most of the clip.
- Looked at: about 860 sheet cells in 31 sheets (357 cells from the interrupted run, 503 new; times overlap, so this is not 860 different frames). Whole clip at 2 s steps or denser; most of 5-93 s at 0.1-0.4 s; measured parts at 1/30-1/15 s.
- Black cells in the sheets are frames the browser dropped, not cuts. Labels are media times.
- fw = face width at cheek level, front view. Sizes were read by eye from sheets: about +-10 %, times +-1 frame of the sheet step. Colours are 5x5 pixel averages from compressed screenshots, so a guide only.

## Neck (visible length by angle)
Files: `041 s neck-chin-up closeup`, `face-closeups_eye-modes.jpg`
| Pose | Chin to collar top | Remark |
|---|---|---|
| Front, level (20.0) | ~0.07 fw | chin nearly touches the collar |
| Front, chin up (33.8) | ~0.19 fw | |
| 3/4 turn + chin up (41.3) | ~0.23 fw | largest in the clip |
- Neck width ~0.48-0.5 fw; it stays about the same width at every angle.
- The neck never reads long, for three reasons that can be seen: the visible gap stays under half the neck's own width; a collar covers its lower part; and the whole upper neck is dark (cast shadow), so it recedes.
- Neck colour below the chin #e1b0a1-#ebbab0 against face #fff1ee and chest #f7e4dd. The shadow covers the full visible neck when level; chin up, it is still shaded top to collar.
- Back hair stays behind the neck on the far side and closes the outline (41.0-41.5).

## Hair
Files: `005-012s_...`, `025-028 s smile-hair-sway 10fps`, `040.5-041.5 s huff-headturn-ears 30fps`
- Short bob with a long side lock on the viewer's left, one thin ahoge-like arc over the crown, pointed outward flicks at the ends. Two outfits of fringe: centre-parted (most of the clip) and a pointed fringe between the eyes (36.87-58.4), switched at a cut.
- Different parts move by different amounts: crown mass hardly deforms; fringe tips follow late; the side lock and the thin outer strands swing the most.
- Head turn 40.73-41.20: outer left strands trail out from the head by ~0.15-0.2 fw at 41.00-41.17 and are back in by ~41.50. So about 0.3 s settle after the head stops.
- Shine: a broad soft band across the crown with zigzag lower edge, #c99e97 / #ab8882, mid #5d484a, deep #2e2225 behind the neck. Not white. It follows the head pitch (sits higher or lower on the crown).
- Fringe drops a thin red-brown edge/shadow on the forehead. Eyes and brows show through where strands cross.
- Two hair clips (orange, cyan) turn with the fringe.

## Ears
Files: `033 s ears-pop 30fps`, `084-087 s ears-alternate 10fps`, `closeups_ears-hands-chibi.jpg`
- Appear 33.00-33.13 as a fade (~0.13 s) while the eyes are shut. They start splayed sideways and rise upright by ~33.77 (~0.6 s). No clear overshoot seen.
- Height ~0.45 fw, base ~0.3 fw. Three layers: back #836564, pink inner #fbc1c0, pale tuft at the inner edge.
- The two ears move separately. 84.0-86.3: viewer-left ear lies almost flat, right one upright, while the head is tilted. 86.4-86.8: they swap in ~0.4 s as the head tilts the other way.
- 40.50-40.80: both go out/flat while the head dips, then the near ear stands straight up by 41.20, after the head has arrived. Seen as lag plus acting.
- I could not tell whether the ears are keyed or driven by head-tilt physics.

## Tail
Files: `033-037 s tail-swing 10fps`, `033-060 s fullbody-tail`
- Thin, even width, dark brown, darker tip. Root behind the hips; length about hip to mid-shin.
- Slow constant swing: right end ~33.6, left end ~35.8, later ends at 39.2 R, 41.3 L, 43.4 L, 45.5 R, 47.5 L. Half swing ~2.1 s, full ~4.2 s (the 41.3/43.4 pair does not fit, so phase restarts at the outfit change near 41.8).
- Tip travels nearly the full width of the small panel, about 3-4 leg widths to each side; at the ends the tail is close to horizontal.
- The curve reverses along its length: at the middle (34.5-34.8, 36.4-36.7) the root has already crossed while the tip still hooks to the old side. Tip lag ~0.3-0.4 s. This S/J shape is what makes it soft.

## Skin, shade, texture
- Very pale warm face #fef0ed/#fff1ee; almost no modelling on the face. Colour comes from cheeks, a red-brown line under the fringe, pink ear shell and the dark neck.
- Eye area: orange-red line at outer lash corner and lower lid; a small mole under the viewer-right eye.
- Nose is only a soft pink dot plus tiny line.
- Fine diagonal hatch lines sit on the cheeks at normal state (62.5, 82.0, 15.0).
- Knees and thighs have a soft pink tint (91.3). Not measured: the sample points were not reliable.
- Cloth carries a watercolour-like camouflage pattern; the raincoat is semi-transparent with body seen through it.

## Mouth, corners, teeth, tongue
Files: `013-015 s mouth-wink closeup`, `029-031 s mouth-fangs-tongue closeup`, `025.6 s blink 30fps`
| Shape | Width | Height | Time |
|---|---|---|---|
| Small closed smile | 0.24 fw | line | 20.0 |
| Pout, upturned v | 0.12 fw | 0.04 fw | 33.8, 41.3 |
| Teeth grin | ~0.30 fw | ~0.06 fw | 25.6 |
| Open laugh | ~0.35 fw | ~0.17 fw | 29.4 |
| Surprised trapezoid | 0.24 fw | 0.18 fw | 46.0 |
| Shout, angular, tilted | ~0.25 fw | ~0.17 fw | 40.3 |
- Laugh: flat, slightly bowed upper lip with the corners the widest and highest points; white upper strip with two fangs (each ~0.03 fw); tongue as one soft hump filling the lower ~60 %.
- Colours: tongue #f6b29b, inside #ab635f, surprised inside #be665a. No black.
- Open laugh to teeth grin 13.90-14.03 (~0.13 s): height falls first, width stays, corners rise.
- Mouth line tilts with the head and shifts towards the turn side; one corner higher in the smirk (26.0-26.3, 30.5).
- Tongue never comes out and I saw no independent tongue movement.
- The angry mouth shows the lower row of teeth as well.

## Cheeks
- Three levels: faint patches (normal); wide band across both cheeks and nose (33.3-36.7) #f8c9bb / #fecbbb, fades in ~33.2-33.5 (~0.3 s); slightly stronger with heart eyes #fed3c2.
- No visible cheek bulge, but the closed-smile eyes and hatch lines suggest it.

## Eyes and expressions
- Blink 25.60-25.87: closing 2 frames, shut 5 frames (0.17 s), opening 2 frames, total ~0.27 s. The head begins its next move on the opening.
- Blinks or closed eyes cover most changes: ears 33.0, sunglasses 69.4-69.6, arm swap 64.5, chibi 75.4.
- Wink 13.73-13.77: closes in one frame; the other eye narrows a little later (13.87-14.03); the mouth changes 13.90-14.03; head tilts and dips together with it and is still by ~14.40. The offsets of 0.1-0.15 s make it feel acted.
- Eye modes: normal; half-lidded flat gaze (19.1-22.6); heart highlights (28.8-32.7, 34.4-36.7), fade in ~0.1 s; spiral (42-46); one eye smaller/pale (48-54, unclear); >< shape (90.4-92.6).
- Smug half-lid with small smile (20.0) and closed-eye nose-up huff with a pout (40.9-41.8) are the closest to a haughty heroine.
- Anger: cross mark ~0.6 fw at the hair, orange gradient with pale outline; it pulses by squash and stretch (tall 41.17, wide 41.27).

## Head and body movement
- Huff 40.50-41.20: eyes shut 40.57, head dips to 40.77, then swings up and to the side to 41.10-41.20 (~0.4 s), then rests about 0.5 s with only hair settling. Dip before rise = clear anticipation.
- Jump 60.50-61.90: crouch 60.50-60.75 (~0.5 fw down), rise to the top at ~61.05 (~1.3 fw up), landing dip ~61.35 (~0.9 fw below start), second smaller dip 61.57, then rise to rest ~62.0. Mouth opens on the way up.
- Upper body shifts and leans with each head tilt; shoulders and jacket collar move less than the head.
- Second jump 75.40-76.90 hides the change to the chibi form: the shrink happens in ~0.3 s (75.93-76.27) while the face is mostly out of frame, then a bounce to ~76.9.

## Arms, hands, legs
- Drawing pose (15.6-22.6): right hand with pen moves over the tablet, reach ~0.5 fw, change of place each ~0.8 s; sleeve and pen follow.
- Hand to chin 64.60-64.80: arm fades in and sweeps up in ~0.2 s with eyes shut; stays to ~74. Fingers reach over the chin to the mouth corner (73.0).
- Plush hug (78-92.6): both arms wrap; fingers overlap the toy; toy covers the mouth.
- Legs in the full-body view shift little (small hip sway); no walking. Boots or leg warmers change with the outfit.

## Decorations and effects
- Outfits: dark-sleeved jacket, knit sweater, transparent raincoat with cat-eared hood. Items: tablet and pen, sunglasses, camera, wings, cat plush, anger mark.
- Sunglasses: tinted pink to cyan, eyes visible through them; pushed up to the hair 69.60-69.80 (~0.2 s), then tilt with the head.
- Wings: appear ~61.57 at the landing. Flap high 62.3, low 63.07, high 63.6, low ~64.0, high 64.65, low 65.3: ~1.05-1.3 s per flap, feather tips late.
- Cross earring and hood loop swing separately; earring lags the head by about 0.1 s (25.8-26.1).

## Not judged
- 2.0-5.0 s was seen at about 0.3-2 s steps only: legs and torso close-up, slow sway.
- Whether motion is physics or keyframes; actual parameter names or layer count.
- True texture resolution; source is 1080p video, close-ups are upscaled and show compression.
- Sound was muted, so lip sync was not checked.
- What the pale eye at 48-54 s means.
- Small numbers for the full-body view (only ~170 px high in the sheets).
