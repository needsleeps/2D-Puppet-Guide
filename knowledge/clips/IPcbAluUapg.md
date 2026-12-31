> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# [Live2D Tutorial] Ep 5 - Standard Face II : Mouth

https://www.youtube.com/watch?v=IPcbAluUapg - 788 s (13:08), 1920x1080. Viewed 2026-12-29.

## What was looked at

- Whole clip, one frame per 2 s, 0 to 786 s: 394 frames on 13 sheets.
- 589 more frame views, enlarged, at 1 s to 1/30 s steps. Total 983 views; some times appear twice.
- The English captions (44 lines) were read. The sound was not heard.
- Sizes are read by eye from the sheets, so allow about 10 %. Colours are 3x3 pixel averages of the compressed video.
- Movement at 110-129, 368-395 and 600-744 s is the author dragging sliders. It shows SHAPE and ORDER, not natural speed. Natural (webcam tracked) speed is only at 16-47 s and 746-770 s.

## Mouth: parts and order (352-366 s)

Front to back: upper lip, lipstick (optional), lower lip, upper teeth, lower teeth, tongue, inner mouth.

- One mouth set, drawn closed, makes every shape. Captions: always start from the closed mouth, never the open one (6:07-6:23).
- Each lip is the mouth line plus a patch of skin that hides the cavity. No skin may cross the line, or it shows when open (2:49-2:54).
- Lip colour is its own layer, following the lower lip through every shape (504-516 s).
- The cavity is painted bigger than the lips; only the opening shows it (4:45).
- Teeth and tongue are clipped to the cavity; only the cavity follows the lips exactly (9:10-9:30, 10:40).
- At open 0 the cavity is squashed flat behind the lips (9:54). At 602 s its dark ends stick out past both corners until fixed: a fault to test for.

## Mouth corners and form (110-129, 368-395 s)

Percentages are of the neutral closed line width.

| Shape | Width | Curve |
|---|---|---|
| neutral, closed | 100 % | centre hangs 7 % below the corners |
| smile, closed | 98 % | centre 21 % below; corners rise 9 %, centre sinks 4 % |
| sad, closed | 91 % | centre about 6 % ABOVE the corners |
| neutral, part open (124 s) | 61 % | rounded, 33 % tall |
| sad, open (127 s) | 49 % | nearly round, 44 % tall |
| smile, full open (378 s) | same as closed smile | D shape, height 65 % of its width |

- Corner behaviour: a smile keeps its width as it opens; neutral and sad pull the corners IN.
- The skin patch bends too: two raised lobes over a smile, a peak over a sad mouth.
- Slider between sad and smile while open (380.1-381.9 s): D, then a wide bean with a raised lower edge, then a round O. The bean is an extra key ("add more keyform", 10:32).
- 664-693 s: half-open shapes get their own correction. Without it the lip ends come loose (668-673 s show stray bits beside the mouth).
- Fully open smile: the upper lip is not straight. Its centre dips about 5 % of mouth width.

## Size on the face (share of face width at the eyes)

- Neutral line 21 % (64 s), closed smile 20-21 % (108, 616 s).
- Open smile 21 % wide, 16 % tall (70 s); a later key is about 26 % wide (688 s).
- Small round "o" 8 % wide and tall (72 s).

## Teeth, tongue, cavity (378 and 393 s, enlarged)

Share of the opening, big smile at 378 s:

- Upper teeth: one band, about 20 % of the height, two small fangs near the sides, grey lower line. Lower teeth: about 15 %, with two points.
- Tongue: 66 % of the width, top edge 41 % down, a small notch in the middle of the top.
- At 393 s (medium): teeth 16 %, tongue 86 % wide, top 37 % down, no lower teeth. A less open mouth shows MORE tongue.

| Part | RGB |
|---|---|
| skin | 255,238,224 |
| upper teeth | 249,249,255 centre; 234,233,245 near the corner |
| cavity centre | 140,46,54 |
| cavity sides | 95,31,43 |
| tongue back/top | 196,94,124 to 209,112,128 |
| tongue front | 228,134,135 |

- Depth comes from three things: dark cavity sides, tongue pinker-purple at the back and lighter in front, teeth greyer at the corners.
- The tongue never leaves the mouth, curls or moves sideways in this clip.

## Mouth timing

- Smile opening, 1/30 s (377.17-377.57 s, author's slider): closed at 377.17, gap at 377.20, teeth only until 377.30, tongue from 377.33, full at 377.57. Order to copy: teeth, then tongue, then lower teeth.
- Tracked talk (24.50-24.73 s): closed at 24.50, slit at 24.53, clearly open at 24.57, largest about 24.73. So 0.07 s to open and 0.2 s to peak.
- The mouth then stays open while the eyes start a blink at about 25.33 s: separate clocks.

## Eyes and expressions

- Blink, 1/30 s (16.10-16.43 s): closing 0.13 s, shut about 0.05 s, opening about 0.15 s. The two lids are not quite level.
- Neutral to sad, 1/20 s (42.10-43.1 s): brows start first (42.15), corners turn down (42.20-42.50), lids sink last (42.3-43.1). About 1 s in all, with the head tilting along.
- Happy closed eyes with a small smile at 36.4 and 12.6-13.6 s.
- Captions at 11:28-11:34: not every character needs a big smile or a loud angry mouth; adjust to personality.

## Cheeks

- No cheek puff, lift or blush change was seen on the girl.
- Green-haired guest model (695-744 s): a scar line runs from each corner across the cheek, joined to the corner in every shape. Captions 11:47: a scar or moustache must follow mouth form.
- The scar has its own open slider: a loose thread starts to fall at 700.80 and hangs straight by about 701.27 (0.47 s). No clear overshoot at 1/15 s.
- 723-744 s shows it on a physics screen, reacting to the mouth. Exact settings were not readable.
- The torn-cheek look itself is gore and does not suit this project. Useful part: anything on the cheek is tied to the corner, with a delayed follower.

## Hair

- Girl: long hair spreads outward on the side opposite to the lean (8.1, 12.1 s) and falls back. Purple patches, near-black base, lighter grey-violet tips.
- Guest, 735.9-737.0 s, 1/20 s: after a head move the pointed fringe lock keeps swinging across the nose line for about 0.8 s, and its small side tip changes shape separately. Travel not measured accurately.

## Ears (wolf-eared man, 758-770 s)

- 763.4 s: ears lie low and outward. By about 764.2 s they stand up: visible height about +55 %, tips from about 123 to 90 px apart on the sheet. About 0.6 s.
- The ears rise BEFORE the head comes up (764.0-764.9 s) and before the smile opens (about 764.8 s). Good order: ears, head, eyes, mouth.
- Inner fur: pale grey with fine strands, dark rim at the outer edge.

## Tail

None in this clip.

## Skin, shade, texture

- Face almost flat, 255,238,224. Neck clearly darker and pinker. Soft pink blot above a tiny dark nose line; pink above the lids.
- Lower lip: soft pink band with a faded lower edge, no outline.
- Lines are dark wine brown, not black, thicker at the mouth corners.

## Body, arms, legs, poses

- Girl (16-47 s) sways and leans with the head; sleeves and coat hem trail. Arms stay down. No gesture, no leg movement seen.
- Halo character (746-757 s): deep bows and leans, the whole torso drops and shifts.

## Decorations and effects

- Halo (747.3-748.3 s, 1/20 s): tilts from about -17 to about +17 degrees in about 0.9 s, level at 747.72, also sliding toward the side of the lean. Reads as a loose 3D ring. Lag behind the head not measured.
- Hair bow with thin petal-like tips, earrings, paper charm, pale wings behind the halo character. No sparkles or tears.

## Could not judge

- Sound and lip sync quality.
- Slider and physics values (small text).
- Exact overshoot of hair, ears and halo; no point tracking was done.
- Ear cause (automatic or toggle).
- The first sheet for 230-238 s was spoiled by an overlapping run and was redone; only the good one is kept.
