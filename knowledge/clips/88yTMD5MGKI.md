> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 88yTMD5MGKI - The Most (ghost emoji) Vtuber Rig [Live2D Showcase]

URL https://www.youtube.com/watch?v=88yTMD5MGKI
Length 32.98 s, 1920x1080, 60 fps. Watched muted, 2026-12-29.

## How it was looked at
- About 660 frame cells viewed on contact sheets (some times appear on more than one sheet). Whole clip at 0.40-0.45 s steps, movements at 1/30, 1/15 and 1/10 s.
- 700 frames (7.95-32.88 s, mostly 1/30 s apart) were held in memory and points were followed by image matching. From 9.5 to 11.8 s frames were up to 0.15 s apart, so no timing is taken from there.
- A tracked point counts only where its match score was above 0.6 AND it sat on the right spot on a check sheet. A first tracking run on uneven frames was thrown away.
- Units: fw = face width at the cheeks. Big figure fw = about 174 px at 960x540. Small full-body figure fw = about 85 px at 1920x1080 (derived from the ratio of the same chest travel, 125 : 61). fw is read by eye, +-5 %.
- Time precision about +-0.03 s. Sheets named "grey" crops come from memory frames without colour.
- What is measured is the finished picture. Which part is tracker input and which is Live2D physics cannot be separated.

## Clip map
| time | what |
|---|---|
| 0.0-3.8 | camera climbs from skirt hem to face; big knit jacket, beret, floating ghost |
| 4.0-9.2 | head sways, eyes closed; tail sweeps behind |
| 9.3-13.0 | turn right, hold, turn left, hold; eyes and mouth open |
| 13.0-15.3 | fast turn back, ears flatten and rise again |
| 15.4-17.7 | head circles, eyes closed, ears flat |
| 17.8-18.3 | transition, layout with small full body + big bust; no jacket or hat |
| 18.3-32.9 | sways, dips, blinks. 25.60 is a hard cut: glasses appear |

## WHOLE BODY - the main lesson
### 1. The figure walks on the spot, and the body bobs once per step
- One foot is lowest at 25.68, 27.40, 29.13, 30.90, 32.63 s: full cycle 1.74 s, so one step each 0.87 s.
- Feet travel up/down about 107 px (1.26 fw, about 11 % of body height). Shoe grows when forward/low, shrinks when back/high.
- Chest is lowest at 25.95, 26.70, 27.60, 28.52, 29.37, 30.27, 31.17, 31.97 s: mean gap 0.86 s, the same rhythm.
- The chest reaches its low 0.15-0.27 s AFTER the foot is lowest (mean about 0.23 s). This reads as weight landing.
- Chest dip sizes: largest 61 px (0.72 fw, about 6 % of body height), usual 27-44 px (0.3-0.5 fw), small ones 13-17 px. Never the same twice.

### 2. Vertical motion is almost in phase; only the AMOUNT differs
Compared with the chest bow, 25.65-32.85 s (small figure). r = correlation.
| part | vertical travel px | gain | lag s | r |
|---|---|---|---|---|
| ear flower (head + nod + ear) | 102 | 1.58 | -0.03 (leads) | 0.88 |
| chest bow | 61 | 1.00 | 0 | 1.00 |
| waist button | 60 | 0.96 | 0.00 | 1.00 |
| skirt flower, right | 65 | 0.98 | -0.01 | 0.99 |
| wrists | 52 / 68 | 0.87 / 1.01 | +0.02 | 0.98 |
| skirt hem L / R | 53 / 71 | 0.71 / 0.97 | -0.02 / -0.01 | 0.86 / 0.93 |
| knee | 59 | about 0.70 | unclear (r 0.61) | 0.61 |
| feet | 107 | own walk cycle | - | 0.2 |

Big figure against the chest lace: collar 1.00-1.05, choker 0.96, nose 1.06, front hair pin 1.19, all within 0.02 s.
So: do NOT give each body part a long vertical delay. Legs shorten, whole trunk sinks as one, head sinks more.

### 3. Sideways motion is where the parts separate
- Chest sideways travel 48 px (0.56 fw). Waist button gain 0.69, lag +0.04 s (r 0.99). Garter/hip gain 0.31, lag +0.125 s (r 0.89). Pivot is low: big at the chest, small at the hip.
- Head and chest go OPPOSITE ways in the lean: nose x 608 -> 526 (left 0.47 fw) from 28.60 to 29.27 while chest goes 530 -> 588 (right 0.33 fw) from 28.17 to 29.40. Chest ends 0.13 s after the head. This S curve is a large part of the soft look.
- Chest eases into that end with no overshoot: 586, 587, 588, 588, 588, 587 over 0.4 s.

### 4. Dip and rise shape
- Large dip: chest down 28.70 -> 29.37 (0.67 s), up 29.37 -> 29.87 (0.50 s). Down is slower than up.
- After it the lows get smaller: travels 44, 27, 32, 17, 14 px. It looks like a decaying bounce but follows the step rhythm, so it may only be the walk plus input.
- Head roll reaches about 15-20 degrees in the lean at 29.2-29.4 (by eye).

### 5. Skirt
- Both hem corners move OUT together when the body is low and IN together when it rises. Hem width about 226 px closed, 264 px open: +17 %.
- Widest at 25.87, 26.87, 27.65, 28.53, 29.35, 30.28, 31.20, 32.03: 0 to 0.17 s around the chest low. It works like air under cloth.
- Each corner 24-30 px (0.3 fw) sideways. Black pleats and the outer thin loop keep changing shape.

### 6. Arms and hands
- Arms hang; no gesture in this clip. Both wrists go out and in together (mirror), 25 px each (0.29 fw), once per step.
- Outermost 25.88, 26.63, 27.47, 28.37, 29.10, 30.13, 31.00, 31.80: 0.07-0.27 s BEFORE the chest low. Arms open first, body sinks after.
- Elbow bends only a little. Fingers seen small; own finger motion could not be judged.

### 7. Legs
- Rear foot is lifted and smaller, front foot longer and larger: depth by scale. Knees stay soft, with a slight inward line. Knee caps are drawn as soft light forms with grey edges.
- Shins run darker toward the ankle (pale green-grey in colour) which separates the white stocking from the white background.

## HEAD TURN 13.0-14.7 s (best measured single move, 960 px units)
| part | extreme at | overshoot, then settles |
|---|---|---|
| front hair pin | 13.80-13.87 | x 432 -> 414 at 14.33: 18 px, 0.10 fw |
| cool side clip | 13.63 | x 594 -> 575: 19 px |
| beret flower | 13.80-13.87 | 228 -> 240 at 14.3: 12 px, 0.07 fw, then 237 |
| far lock tip (right) | 13.67, back-swing peak 14.10 | 583 -> 604 -> 588 at 14.65: +21 then -16 px |
| outer back-hair tip (left) | 14.00-14.03 | 233 -> 267 at 14.7-15.1: 34 px, 0.20 fw |
- Front hair pin moves 344 -> 432 (0.5 fw) in 0.40 s.
- Hair tip delay behind the front hair: about 0.17 s. Tip back-swing takes about 0.67 s and is about twice the head's own overshoot.
- One visible swing back, almost no second one: strongly damped. Soft, not jelly.
- Chest rises slowly over the same move: y 498 -> 456 from 13.37 to 14.5 (0.24 fw), no overshoot.
- Beret stays with the back of the head and slides opposite to the face in a turn, so it is seen on the far side: strong depth cue.

## Hair
- Layers seen: thick fringe over one eye, two side pieces with curled-in ends, thin braid with a daisy, green looped tails, long grey back hair, green inner hair, wavy tips.
- Fringe opens and closes as a curtain: at 28.0 and 9.6 (turn right) a wedge of forehead shows from the parting; at 26.7 and 19.2 it covers it. The covered eye still shows through at low opacity.
- Light band: a broken pale yellow-green bar across the fringe, plus large soft grey patches. It moves with the hair.
- Green pattern flower and thin green strands are printed into the hair, so big areas are never flat.
- Outer back lock changes from hidden to a wide sheet on the side away from the turn (27.6-28.3, 13.8-15.3).
- Loops and tips react mainly sideways; vertical gain 0.75-0.94, lag about 0 to +0.03 s.

## Ears
- Full ear pose change, not only a tilt: upright narrow -> flat and wide, green inside turned to the viewer.
- Flatten: 12.97 -> 13.45, about 0.45 s. Rise again: 13.58 -> 13.98, about 0.4 s. After rising it moves only 5-7 px, no big ring.
- In the 29 s dip the left ear flower drops 130 px or more against 73 px for the chest (gain 1.25-1.74 against the fringe) and is about 0.05-0.1 s earlier at the bottom.
- Ears go flat when the head is down and rise when the head is up in the dips at 25.8, 27.5, 29.3, 32.1. Left and right are not equal in the lean.
- Ear ornaments (daisy, black flower, pearls, lace ribbon) are fixed to the ear and bend with it.

## Tail
- Large, half transparent, pale green, with small white flowers and specks.
- Small figure: tip at far left about 25.7-26.0, far right about 27.9, left again after 29.0: about 2.1 s per side.
- Whip shape: at 28.4-28.7 the root and middle are already on the left while the tip is still right. Tip is roughly 0.5-0.6 s behind the root (by eye).
- Tip travel is more than 420 px (about 5 fw, over 40 % of body height). A speck in the middle travels 91 px or more.
- It passes behind the legs, bends into a C, and gets narrow then wide, so it looks turned in depth.
- Speck against chest: r 0.95 at +0.33 s sideways, only 3 s of data. Too short to prove a link.
- In the big view (8-15 s) the sweep looks quicker, about 2 s per full cycle. Not tracked.

## Skin, shade, texture
- Skin almost white, warm pink on cheeks, around the eye and on the nose side. No hard cheek edge.
- Neck shadow is a flat dusty rose-brown with a clear edge under the chin, much darker than the face. Same dusty rose on the thigh under the hem and on the inside of hands.
- Grey-violet shade on white cloth, 2 steps, sharp edge with some soft gradient. Bow has long folded shade shapes and tiny dots along the edge.
- Knit jacket has cable pattern, black ribbon lacing, flowers and a cat patch. Dress bodice has a white to grey gradient; pleats black.
- Lines are thin and grey, darker where parts overlap.

## Eyes and blinks
- Eyes close during a turn or dip and open when the head arrives: closed 27.20-27.67, open by 27.93; closed at 9.30, open by 9.43.
- Opening takes 0.13-0.25 s; closing about 0.07-0.13 s. Closed time in turns 0.3-0.5 s, longer than a plain blink.
- Closed eye is a thick curved lash line with thin lines under it. Brow is thin and moves with the lid.
- Iris is light green with a darker ring; at 28.0 a heart-like light shape is seen inside. Pupil becomes smaller at 30.75 (surprise look).

## Mouth, corners, tongue, teeth, cheeks
- Closed: short nearly straight line, about 0.10 fw; soft smile at 9.0 has slightly raised corners.
- Open: small rounded "o" or soft triangle, about 0.11 fw wide and 0.09 fw high (26.70 is the largest seen). Inside is olive green, lighter tongue shape low in it. No teeth seen.
- Opens after the head starts to arrive: 20.27 -> 20.33-20.40 (about 0.1 s); 9.50 -> 9.63.
- In a turn the mouth moves toward the far side and gets narrower.
- No wide smile, pout, puffed cheek or tongue out. This clip cannot teach large mouth shapes or cheek puff.

## Decorations and effects
- Glasses from 25.60: thin pale rims with small flowers and a drip, clear lens. They move with the face and pass over the hair.
- Hair pins, pearl pin, wavy clip, headband with frilled bow, braid daisies, choker with buckle and tag, garter with flowers, wrist frills with black flower, pearl chain on the dress, thin transparent skirt loop.
- Ghost flame (pale green to lilac, white ring core, small bubbles) circles the figure, goes in front of hair and behind; its tip changes shape. In front it is half transparent (7.0-7.6).
- 17.8-18.3: new bust slides in over the old one, green triangle panel comes from the right. In the small figure the clothes appear before the head (18.40): parts are revealed in order.

## What to copy, in order
1. Step rhythm 0.87 s under everything; chest low about 0.23 s after the foot.
2. Trunk sinks as one; head 1.2-1.6 times as much. Keep vertical delays below 0.05 s.
3. Head and chest lean opposite ways, chest ends 0.1-0.15 s later; hip only 0.3 of the chest.
4. Hair tips 0.17 s late, one back-swing of 0.2 fw in 0.6-0.7 s, then still.
5. Skirt +17 % wide at the low point; wrists open just before it.
6. Ears flatten 0.45 s / rise 0.4 s with the dip.
7. Tail as a long whip, tip 0.5 s behind the root, 2 s per side.
8. Vary every dip in size; let slow parts ease without overshoot.

## Not judged
- Sound (muted), finger motion, back of the figure, chest or bow-tail physics as separate numbers (bow leaves the frame).
- Hair tip values come from one turn (13-15 s); tips hidden during 15.9-16.4 were not used.
- Ear and head bow leave the top of the frame often, so big-figure ear peaks are incomplete.
- Tail tip, head roll and mouth size are read by eye from enlarged sheets.
- Rig parameters and physics settings are not shown in the clip.

## Best sheets
- 027s_walk_legs_steps, 025s_tail_whip_steps, 027s_skirt_arms_tracked, 027s_tracked_fullbody
- 013s_turn_hat_hair_tracked, 013s_ear_flatten_steps, 028s_ears_hairtips_tracked, 029s_dip_left_steps
- 026s_eyes_mouth_glasses, 019-032s_mouth_eye_crops, 000s_intro_jacket_and_018s_transition
- On *_check sheets red points with "?" are lost points and were not used.
