> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# eTnjz41nNFs - "[Live2D Tutorial] Ep 7 - Standard Hair"

- Length 880 s (14:40). A silent lesson: all teaching is burned-in English captions. No chapters seen. 0-805 s is drawing/cutting in the editor; 805-871 s shows three finished models moving under live face tracking (left half and right half of the screen are different takes); 871-880 s is an advert.
- Looked at about 1,240 picture cells plus 293 caption strips. Whole clip at 1 frame per 2 s, last 65 s at 2 per second, movements at 7-20 per second. Cells overlap in time, so this is not 1,240 different frames.
- Captions: read from a strip every 3 s, 3-879 s. A caption shorter than 3 s could have been missed; none seemed to be.
- fw = face width, front view. Sizes read by eye from the sheets: about +-10 % (small parts +-20 %). Times +-1 step of the sheet. Colours are 5x5 pixel averages of compressed video: a guide only.
- The live part is face tracking, so timing mixes the person's own speed with the rig's physics.

## What the lesson teaches
| Time | Rule |
|---|---|
| 63-97 | Hair follows Angle X and Y like the face; it has no parameter of its own unless you make one for physics |
| 117-152 | Hair pieces follow the head and are what gives the head depth |
| 171-222 | Three sections: front hair/bangs, side hair (both in front of the face), back hair (behind the head) |
| 225-238 | Draw it as a wig: it must cover the whole skull, with a clean bald head underneath |
| 243-262 | Cut along the hairline; the pink plan lines start at ONE crown point and follow the lock (`262s_`) |
| 264-285 | Bangs: 1-3 pieces, each reaching up to the top of the head; more for complex styles |
| 300-328 | Mind the order: one lock lies on top, and the one below must be painted where it is covered |
| 330-356 | Side hair: at least left + right; split further for more movement |
| 357-380 | Warning: too many pieces is stressful for artist and rigger |
| 387-396 | Side hair that starts at the crown must be cut from the crown, not from the ear |
| 405-420 | Back hair must be fully painted, because physics will show the hidden part |
| 423-456 | Ponytail/twin tails: draw the tied-back cap and the full tail as separate parts, left and right apart |
| 459-501 | Pins, ties, hats are separate, with the hair painted under them. A hat that comes off needs the full hair |
| 504-522 | Ahoge is its own part |
| 525-590 | Rule 1, solid cut: every lock is one closed shape from root to a solid tip |
| 588-622 | Rule 2: front and back hair never share a piece, even in the same place. Red crosses show the hole and the stiff movement when they do |
| 627-670 | Hair passing from front to back (braid, side bun): 2-3 layers. In front of the body = front, covered by the body = back |
| 672-735 | Paint generous margins where the layers meet. In the rig, glue/move them together as one part |
| 780-796 | More pieces = more movement |

## Hair: structure worth copying
- Red model bangs (`017s_`, 197 s): 6 loose locks, each a full curved blade from crown to tip, with its own highlight patch. Highlight colour is painted ON the lock, so it moves with it.
- Behind the bangs, hidden, each lock overlaps its neighbour by about 0.1-0.2 fw (`262s_`: moving one lock shows skin only at the far edge).
- Side hair has two weights: one long thin lock (about 1.5 fw long, 0.05-0.08 fw wide) and one short curved lock at the cheek (`302s_`, 349 s).
- Black cat-ear model (`374s_`): bangs 3+, side locks 3 per side in different length and width, braid, a loose tail, back hair in 2-3 sheets with inner side darker, and a separate round skull cap UNDER the ears. The bald gap is closed by that cap.
- Leaf model back hair (`374s_`, 418-422 s): one big sheet plus loose strands at both sides, 3 or more; the inner underside at the nape is painted much darker/browner than the outside.
- Side loops ("bun rings") are separate from the strand hanging out of them.

## Hair movement - measured
### Long back hair, head going side to side (`831 s long-hair swing large`, `831s_..._15fps_b.jpg`, `846s_`)
- Head leftmost 832.07, rightmost 832.60, leftmost 833.00: one full swing about 0.93-0.95 s. Face centre travels about 0.65 fw.
- The hair points away from the direction of travel. The sheet fans widest at 832.40-832.47, while the head is still moving, about 0.15 s BEFORE the head stops. When the head stops the root has already come back and only the ends still trail (832.60).
- Fan size: the ends reach at least 1.3 fw to the side of their rest line (they leave the picture, so more is possible). Roots move almost nothing: the bend grows along the length.
- Second beat: thin side strands reach their widest at 832.60-832.67, about 0.15-0.2 s after the big sheet, tip out by about 0.4-0.5 fw. The ring loops lift too, about 0.15 fw.
- So three delays are visible at once: rings, big sheet, thin strands. That is what makes it look rich.
- The sheet splits into 2-3 tapered points at the end of a swing (832.60, 832.67); it does not stay one board.

### Shoulder hair (`806s_`)
- Head turns over in 0.3-0.4 s. Inner cheek locks swing across the cheek by about 0.1 fw; the thin stray hair on the outer side flips out by about 0.2 fw, 0.1-0.15 s late. The bangs move least.

### Ahoge (`854s_`)
- Loop about 0.7 fw tall and 0.7 fw wide, thick at the root (about 0.1 fw), pointed at the end.
- It both leans and opens/closes: 854.33-854.67 stands up and opens, 854.80-854.93 leans over and closes.
- After the head comes to rest (about 855.1-855.2) it makes about two smaller swings and is still by about 855.9: roughly 0.7 s to settle. First swing about 0.15 fw, next about half of that.
- Toy effect 862-869 (`862s_`): the ahoge swaps to two leaf-shaped pieces and spins like a propeller inside a thin grey ring with speed lines, about 1.3 times the hat width. The ring is a flat ellipse (height/width about 0.2) with the head up and opens to about 0.6 with the head down, so it reads as a 3D disc.

### Head X/Y on the red and braid models (`082s_`, `118s_`, `730s_`)
- Front hair slides further than the skull: the highlight zigzag shifts across the crown and the far-side bang covers more of the brow.
- Braid model: turned away, more of the back bun shows on the near side (it is a separate back layer), and the braid slides over it without a gap.

## Cat ears - the best find of this clip
Files `814s_`, `815s_`, `816s_`, `818s_`, `821s_`, `298s_`.
- Upright: about 0.6-0.7 fw tall, tips about 1.75 fw apart, slightly turned out. Dark rim; the grey-white fur tuft in the inner ear is ragged and hangs OUT over the rim. Two small notches in the outer edge.
- Ear base is painted as hair: the ear colour runs into the crown without a line at the front, and a crease line marks only the inner corner.
- Flat ("airplane") pose: tips drop about 0.5 fw and spread about 0.14 fw each. They end below the crown line, almost level. The inner fur disappears almost fully: only a few tufts show under the edge. We see the BACK of the ear. So it is a real change of shape, not a rotation.
- Slow flatten: 818.40 to 819.05, about 0.6 s, eased, no visible overshoot.
- Quick flick: 816.15 to 816.30 down (about 0.15 s), 816.35 to 816.45 up (about 0.1 s). Together with a hard blink and a head dip of about 0.1 fw, then the eyes open wide. Reads as startled.
- One ear at a time: right ear flat 821.4-822.4, crossfade 822.44-822.96 (about 0.5 s), left ear flat to 824.65, up again by 824.91 (about 0.3 s). Each goes with a head tilt; the ear on the high side stays up. Very lively and cheap: two independent parameters.
- During normal head turns the ears also turn: the near ear shows more inner fur, the far one gets narrow (806.3 against 807.0).

## Expressions, mouth, cheeks
- Shy/pleased (`818s_`): lids close 818.50-818.65, and WHILE they are shut the blush comes in and the eyes come back half open. Change hidden in the blink. Blush fades in over about 0.25 s.
- Blush: one soft band across both cheeks AND the nose bridge, no lines. Skin #f8ecdf goes to #f2d1cd at the cheek. Eyes stay at about half height, brows rise slightly, mouth corners up about 0.02-0.03 fw. Subtle mouth, big effect from ears + lids + blush.
- Dark, menacing face (`841s_`): normal smile at 841.40, eyes shut 841.47, shade already on at 841.47, eyes open 841.60 with small mouth turned down. The whole change is under 0.2 s and again hidden by a blink.
  - The shade covers brows to just under the eyes, with a curved lower edge crossing the nose. The edge is soft for only about 0.03 fw. Skin #feccb3 to #c38f87 (about 25-30 % darker and redder, not grey). Eyes stay bright on top of it. Hair is not darkened.
  - Menace letters (`843s_`): 5-7 signs around the head, each 0.4-0.6 fw, dark violet to wine gradient with dark rim. They fade in within about 0.1 s (843.27-843.37) and move with the head, more than the head does, with their own depth.
- Live mouths are small lines, 0.15-0.25 fw wide. NO tongue, teeth or wide-open mouth was found in the sheets of this clip.

## Decorations and effects
- Hat (`817s_`): falls in from above while fading from 0 to full, 817.85-818.30, about 0.45 s. The hair on the crown darkens under it before it lands (818.05), the ears fade out under it (818.15-818.30), and she blinks at the landing (818.25-818.40). No bounce of the hat. A crystal hangs from the brim on its own swing.
- The hat brim is about 2.7 fw wide and covers the forehead with a real shadow on the bangs.
- Beret: cream lining on the inside, drawn as a full ring behind the head (`478s_`, 486 s). Leaf pin: separate, the hair under it is painted.

## Skin, shade, texture
Blonde model, front (`476s_`), useful because of the hair colour:
| Part | Colour |
|---|---|
| Highlight on crown (cool, slightly green-yellow) | #f6f5d4 |
| Middle | #f4dcb4 |
| Tips of bangs | #e6ad98 |
| Lower bob, shade side | #d49f89 |
| Inside, behind the cheek | #d2a7a1 |
| Thin bright strand | #fde4bd |
| Skin | #fef1eb |
| Cheek under the eye | #ffd8c5 |
| Neck shadow | #d09c9a |
- The blonde goes from cool pale yellow at the crown to rosy peach at the tips. The shade is pink-brown, never grey or dark yellow. Outlines are red-brown, not black. This is why it glows.
- Highlight: a broad band broken by vertical streaks, with hard edges below and soft above, plus one thin bright strand beside each big lock.
- Blush starts right under the outer eye corner and fades down over about 0.25 fw. Lower lash end is red.
- Dark-haired model (`298s_`): base #443d55, crown light #716679, violet reflected light #4f4282 along lock edges. The forehead under the bangs gets a warm orange-brown shadow that fades to skin, #e6c1b1 against #feeede.

## Arms and body (`808s_`)
- Wave 808.4-812.0: forearm up in one sweep of about 0.15-0.2 s, then the hand rocks about 10-15 deg each way, one full rock about 0.8 s, while the body leans with it. The arm part starts under the frame; the elbow was not visible.
- The upper body leans and the chest ornament swings slightly. Legs are not shown in this part.
- Other arm poses exist (hand to cheek 831-837, hand over the eye 854-861), seen only at 2 per second.

## Could not judge
- Tail: no cat tail is shown.
- Tongue, teeth, open mouth: not shown.
- Physics settings: no numbers or physics window are shown.
- Whether the live models use springs or hand animation for the ears (it could be a key press).
- Real overshoot of the long hair, because head and hair never stop together.
- Legs, full body, poses below the hips.
- Editor panels (part names, mesh counts) were too small to read reliably.

## For our model, in order
1. Two independent ear parameters with a real flat shape (back of ear visible, fur hidden), plus a 0.15 s flick and a 0.6 s slow flatten.
2. Hide every face-state change inside a blink.
3. Dark-face shade with the eyes left bright: fits a haughty villainess.
4. Three hair delays: big sheet, thin strands 0.15-0.2 s later, small loops/ahoge with two after-swings.
5. Blonde ramp from cool pale yellow to rosy peach, red-brown lines.
6. Skull cap layer under the ears, locks that run from crown to a solid tip, wide hidden overlap.
