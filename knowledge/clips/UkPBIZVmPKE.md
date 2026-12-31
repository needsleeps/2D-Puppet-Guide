> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# UkPBIZVmPKE - "[Live2D Tutorial] Ep 6 - Standard Face III : Remaining Parts" (Enma Akatsuki)

https://www.youtube.com/watch?v=UkPBIZVmPKE
Length 550.0 s (page says 551), 1920x1080, 25 fps steps. A lesson under 15 minutes. No voice transcript used; the English captions were read from start to end.
Order: intro 0-54, eyebrows 62-258, nose 258-308, human ears 308-374, elf ears 374-395, animal ears 395-437, face skin 438-465, blush 466-515, live models 516-534, coupon 534-550.

## Frames
- Whole clip: 275 frames, one every 2 s (8 overview files).
- About 790 more frame views in enlarged crops and step sheets; many show the same moments again, so this is not 790 different moments. Total about 1,070 views, all as small cells in sheets, none at full 1920 size.
- Labels: SAID = captions. MEASURED = by script from the saved sheet. READ-OFF = by eye from sheet pixels, error about +-3 px of a 160 px face (2 %). SEEN = by eye. GUESS = mine.
- FW = face width at eye height.
- 117s_head_turn_frown.jpg has dropped frames (holes up to 0.5 s): no timing taken from it.

## 1. Eyebrows (62-258 s) - the best measured part
SAID: 8 parameters, 4 per brow: Y, X, Angle, Form. Each brow is separate. "A lot of people don't use Brow X", but with Angle and Form it gives interesting movement.
MEASURED (084s_..., 129s_...; FW = 229 px in the sheet; one brow, on the right of the picture):

| what | value | share |
|---|---|---|
| brow length | 56-57 px | 25 % FW |
| Y at -1 (down) | +14 px | 6 % FW |
| Y at +1 (up) | -11 px | 5 % FW |
| X at -1 (to the middle) | -7 px | 3 % FW |
| X at +1 (away) | +8 px | 3.5 % FW |
| rest slope, outer end higher | 8 deg | |
| Angle -1: inner end up, outer end down (worried) | 27 deg from rest | |
| Angle +1: inner end down, outer end up (angry) | 21 deg from rest | |
| Form rest: arch above the straight line | 3-4 px | 6-8 % of brow length |
| Form -1: sags below the line | -5 px | -9 % of length |
| Form +1: high round arch | 8-9 px | 14-17 % of length |

- Form keeps both ends almost in place; the middle goes 11 px down or 7-9 px up (5 % / 3-4 % FW).
- Rig order shown at 173-213 s: a warp box for Y, X; a second warp box inside for Angle; then a hand-made mesh with 2 rows of points along the brow and a bend path for Form. The other brow is set up again by hand with mirrored values (215-256 s). SEEN.
- SAID: leave no stray pixels or skin around the cut brow.

## 2. Expressions made with brow, lid and mouth line (107-121 s; 107s_brow_expressions_500ms.jpg)
SEEN, same head, no other change:
- 107.5-108.5 half lid + brow high + smile = sly, teasing.
- 109-110.5 brow inner end down, straight or slightly down mouth, lid lower = cold, annoyed. Close to a haughty look.
- 111-112 eye wide, brow high and round, smile = pleased surprise.
- 112.5-114 lid lower, brow still high, smile = smug, warm.
- 115-121 brow steep and low, mouth a small wavy line = cross; it stays through head turns.
- Lesson: brow and lid change first impression more than the mouth; the mouth line is only 1 thin stroke in all of these.

## 3. Blink
- 115s_blink_steps40ms.jpg: 116.36 open, 116.40 half, 116.44-116.56 closed (4 frames), 116.60 half, 116.68 fully open. Close 0.08 s, held about 0.12-0.16 s, open 0.10 s; about 0.3 s in all. The brow drops slightly with it. The closed lid sits at the lower edge of the eye.
- Bear girl 529.16-529.40: open -> half in 1 frame, closed at 529.28-529.32, open at 529.40: 0.24 s, while the head turns. Blinks sit on head turns here (529.2, 530.5, 531.8, 532.05). SEEN.

## 4. Nose (258-308 s; 260s_nose_parts.jpg)
- SAID: no nose parameter exists, but cut it off the face for head turn. Simple nose = dot plus some coloured skin. Detailed nose = 3 line parts plus nose skin.
- SEEN 271-273: two layers: a tiny dark red mark and a soft pink spot above it, about 16 % of the mouth width. Each has its own mesh.
- Man (286-300): bridge line, tip/nostril mark and lower mark, plus a skin patch. In a turn the bridge line bends to one side and makes the depth.

## 5. Face turn without front hair (328s_face_turn_nohair_closeup.jpg, 328.0 s against 328.8 s front)
READ-OFF, travel to the side as share of FW:
- nose 33 %, mouth 29 %, near eye 28 %, far eye 21 %, chin tip 19 %.
- far eye width 65-70 % of front, near eye about 110 %.
- near ear opens from 7-8 % FW (front) to 16 % FW; far ear is fully hidden.
- The whole order is nose > mouth > near eye > far eye > chin. Face outline moves least.
- Neck: a thick scarf hides the lower neck in every pose, and the neck stays on the body while the chin slides over it. Neck width about 36 % FW. NOTHING can be said about the right neck LENGTH from this clip.

## 6. Human and elf ears (308-395 s)
- SAID: draw them even if hair covers them, because turn and hair physics will show them; fill hidden parts. They follow head X/Y only, no parameter of their own. Leave them out if the character has animal ears and the client does not want four ears.
- Ear skin is a bit darker and redder than the face, with a stronger red-brown shade inside. SEEN.
- Elf ear: front rim and back shell are two pieces; the shell is painted fully under the rim, in a clearly darker tone (388-389 s). SAID: front must be solid.

## 7. Animal ears - most useful for us
### Layers
- Wolf (396s_wolf_ear_3layers.jpg): 3 pieces per ear: (1) front dark rim with the inner fold, (2) fluffy light fur tuft, (3) back shell, plain grey-beige with one shade step, painted complete. SAID: back drawn fully, follows the front shape; fur drawn in full but never sticks out of the front ear.
- Bear girl (428s_ear_front_back_closeup.jpg): 2 pieces: a curved front flap (dark brown to orange) with a pointed root that goes over the hair, and the round back shell with dark rim and a soft faded root edge. The faded root lets it melt into the hair.
### Head turn (433s_ear_headturn_steps100ms.jpg)
- SAID: an animal ear is not flat, it has more depth than a human ear and must show it in head X/Y.
- SEEN: front flap and back shell move by different amounts. Turning to picture right: left ear opens wide and shows the inside, right ear gets narrow. Turning to picture left: the reverse. Both roots stay stuck to the hair.
### Ear flick, bear girl (530s_ear_flick_steps40ms.jpg)
- 530.64 upright -> 530.68 folded out almost flat, about 60-70 deg, in ONE frame (0.04 s). 530.72 still flat. 530.76 half back, 530.84 nearly up, 530.88 up. Full flick 0.24 s: 0.04 out, 0.04 hold, 0.16 back. Only one ear is seen to fold. READ-OFF.
- It starts in the same frame in which the eyes open after a blink. A smaller ear lean comes at 531.92-532.00 and 532.12, again on eye opening. GUESS: the ear physics take eye open/close as input. The clip does not say so.
### Slow ears, wolf (539s_... and 545s_...)
- 539.88 upright -> 540.24 spread flat to the sides (0.36 s) -> held to about 540.60 -> up again by 540.92 (0.3 s). Comes just after the head rises from a nod with closed eyes.
- 546.40 -> 546.80 flat (0.4 s), up by 547.20 (0.35 s), then from 547.36 both ears turn outward and show the light inside.
- When flat, the ear gets wider and lower and the dark rim is on top: shape change, not only rotation.
- So two ear speeds exist: flick 0.04 s and mood 0.35-0.4 s.

## 8. Face skin and blush (438-515 s)
- SAID: the face base must be bare, no leftover brow or hair pixels, or it disturbs the rig.
- SAID: blush must be its own layer, for an expression and also for the permanent base blush. If it is painted on the face, it limits how far the face can turn before it looks strange.
- SEEN (479 s): two soft-edged pink ovals, no hard line, very pale, under the eyes and close to the outer cheek. Each about 30 % FW wide, centres about 60 % FW apart (rough).
- Bear girl: blush warm orange-pink, always on, touches the lower lid.
- Skin of the red-hair girl: warm cream, nearly flat; depth comes from hair shadow and from a darker purple-brown neck, not from face shading. SEEN.

## 9. Hair
- Red hair: 3-step colour (pale pink shine, mid red, dark wine) and grey-violet tips; shine is broken into sharp pointed patches and stays with the head. SEEN.
- Bear girl: a thin pale green-white arc of small strokes as shine; it bends and moves with head turn (433-435 s). Good cheap depth sign.
- Bear girl long hair: head stops tilting about 529.40; the tips swing furthest out about 529.6, and are settled about 529.8. Delay about 0.2 s, small. READ-OFF, rough.
- Bangs of the red-hair girl move by a visible amount in a turn and uncover the ear (118.5-119 s).

## 10. Mouth, teeth, tongue
- Not a topic here (it was Ep 5). Talking at 28.0-30.3 s: smile-open shape with a pink inside -> small round "o" -> thin line, changes within 0.1 s. A rig tip text at 92.9 s reads "Tongue XY head": the tongue has its own deformer for head turn. SEEN.
- Wolf at 545.9-547.5: open smile, one corner higher. Teeth and tongue too small to judge.
- Mouth corners: no measure possible.

## 11. Body, arms, legs, tail, decorations, effects
- Live tracking 26-52 s: head leads, the chest follows with a lesser tilt; the halo floats apart from the head and tilts with it.
- Man 516-523 s: closed-eye smile, brow up, head tilt about 20 deg to either side every 0.5 s; a second view shows a light band that slides over face and coat. How it is made is not told.
- Wolf: heavy fur coat, chain, tie and earring all move apart. Not measured.
- No arms, legs, poses or tail are taught or seen in motion.

## Use for our model
1. Four brow numbers per side (Y, X, Angle, Form) with the ranges in part 1. For haughty: one brow Form +1 and Y up, other brow Angle toward angry, lid half down.
2. Cat ear = 3 layers (front rim/fold, fur, full back shell) with different travel in head turn and a faded root.
3. Ear flick 0.04 out / 0.04 hold / 0.16 back, fired on eye opening or at random, one ear only; and a slow flat-ear mood of 0.35-0.4 s with shape change.
4. Blush and nose spot as own layers that slide with the turn.
5. Check our own turn against the order in part 5.

## Could not judge
- Slider values between the ends, physics settings of the ears and hair (never shown).
- Neck length (scarf), tongue, teeth, mouth corners, tail, limbs.
- Whether the live demos run at true speed.
