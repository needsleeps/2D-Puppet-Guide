---
name: puppet-head-turn
description: Build or repair the head turn, look up and down, nod, tilt and neck of a 2D puppet (Live2D style or WebGL mesh) so it reads as a solid head, with shift tables from clips, timing, neck rules, headwear and a script that prints the shift of every part. Use when a face looks crooked, flat, sliding or stretched while turning, when the far eye, ears, bun or hair move like a mask under a wig, when the chin flattens, when the neck looks long, rubbery or like a stiff post, or when a fast drag tears head and body apart.
---
# Head turn and neck

A turn reads as depth because parts travel DIFFERENT distances in a fixed order. If all travel the same, it is a sliding picture. Measure before editing.

Marks: **[clip]** measured, **[code]** in MiraZ `app/rig.js` in the last study round, **[guess]** untested start value. FW = face width, NW = neck width. "Of nose" = shift divided by the nose shift, relative to the collar.

References:
- `references/depth-and-share-tables.md` read when setting keys: every part, body shares, nod, samples, MiraZ values today
- `references/clip-timings.md` read when timing a turn, nod, tilt or settle: time stamps, dips, blinks, disagreements
- `references/neck-headwear-faults.md` read for neck, headset, hair in turns, and the history of failed versions
- `scripts/turn-table.cjs` prints the table for all parts of a page

## Order of work
1. Print the table: `node <this folder>/scripts/turn-table.cjs [page] [yaw] [up] [down]`. It only reads the page.
2. Capture the user's real page in its default mode with a real mouse drag. More than 15 MiraZ versions were judged from own stills and failed.
3. Judge the outline first (skull, cheek, chin), then the line brow centre, nose, mouth, chin (one smooth curve), then the eyes, then hair.
4. Change one thing. Retest all angles, hair hidden and shown, full size.
5. Compare with the target drawing or clip, not only with the previous version.

## Targets at full turn

| Part | Shift | Width |
|---|---|---|
| Nose | .33-.40 FW (samples .15-.26) | tick becomes a longer slanted line |
| Near eye | .65-1.0 of nose | .96-1.18 |
| Mouth | .6-.9 of nose | .75-.86, far end tilts up |
| Chin | .5-.9 of nose | |
| Far eye | .4-.65 of nose | .5-.65, iris a narrow ellipse |
| Near / far ear or horn | .5-.7 / -.1 to .2 of nose | far ear .75-.8 |
| Fringe | near 1.15, far .6 of nose | |
| Far cheek | .04-.12 FW | |
| Face outline | | .91-1.04, never squashed |
| Buns, bows, back hair | 0 to -.11 FW, the OPPOSITE way | |
| Collar | .03 FW or less for a pure turn | |

The order matters more than the values: nose > near eye > mouth > chin > far eye > outline > back hair. Collar above .85 of the nose means no depth at all (yK2u 2188.5).
MiraZ at yaw 34 passes this order (the last round): nose .346 FW, near iris .64, mouth .66, chin .54, far iris .51, bun -.19 of nose.

## Method
1. Draw target views: turned, up, down. Mark landmarks on front and target, solve a smooth warp (thin-plate spline), store it as a residual on top of the depth warp. Mirror the FACE field only; never mirror unsymmetric hair.
2. Keep two fields: skin contour, and features (eyes, brows, nose, mouth). Both in one field at the same spot tear the lash tip.
3. Nod around the head's OWN axis (pitch first, then yaw). The wrong order rolled MiraZ's corners by 12-15 degrees; the right one 3. If a style wants a corner tilt (clips show up to 13-25), drive it as roll so it can be tuned.
4. Add the pitch residual to the yaw residual, then inspect the four corners. Good models are within .01-.017 FW of simple addition.
5. Looking up: jaw longer, forehead rises little, a patch under the jaw appears. Looking down: more crown, lower face down to about 58-80 %. Up and down are not mirror images.
6. Hold the chin shape with points round the jaw. Too few and it flattens looking up; too much and it becomes a triangle. No jaw section straight for more than a quarter of its length.
7. Never hide a fault by cross-fading faces, limiting the angle or stretching the whole picture. Two pictures at 50 % each cover only 75 %, so it goes see-through and lines double.

## Path and timing (30 fps frames)
- 10 to 90 % of a turn: 7 to 13 frames. Slow stop, no hard clamp, head overshoot 0 to 6 %.
- MiraZ springs on a step [code, computed]: yaw 10.5/.8 passes by 1.5 %, pitch 9.8/.74 by 3 %, roll 8.2/.66 by 6 %; 10-90 % takes about .23 s. Fast tilts in clips pass by 16-26 %, return 8 %, calm at .5 s: roll 10.5/.45 gives 15-20 % [guess, for moves above 10 degrees in .25 s]. A calm noble arrival has none.
- All face parts start together (within about 1.3 frames). Depth comes from distance, not delay.
- **Arc:** the head dips .05-.10 FW in a normal turn, .19 in an acted one, lowest at 64 % of the way. Start with `dip = .35 * travel * sin(pi * p)` for acted turns [guess].
- Never yaw alone: the head leans into the turn, roll a few frames behind. Parting, horns and bang roots get only .10-.15 FW from yaw; the rest of their travel is roll.
- Leading move of 10-13 % the other way suits a big acted turn (YE0P).

**Eyes on a turn, pick one:**
- Blink through the centre: shut from 25 % before to 10 % past, open near arrival. Clips do this in 1 of 3 to 7 of 10 big turns. MiraZ: above 26 degrees with 2.2 s cooldown [code].
- Eye hold, for a proud mood: the iris stays on the viewer, offset -.6 to -.8 x yaw, at most .25 EW, then a .2 s blink (1bns 29.46; K4x8 34.84).

## Body share
| Move | Collar or chest follows |
|---|---|
| pure turn | 17-30 % of nose travel, 2-6 frames late |
| sway or lean | collar .55-.75, chest .44-.74, waist .24-.46 |
| pure tilt | 0-.2 |
| nod, bounce | about half; whole-trunk bounce .9 |

Pick by move type. One fixed share is wrong for three of the four.

## Neck
- A firm column: one straight axis, constant width at every angle. The root stays in the collar, the top follows by .04-.05 FW. Move whole rows, never the two edges by different amounts: that looks like rubber.
- The jaw slides across the neck and opens skin on the near side. Do not stretch the neck to fill it. About 1 NW of neck lies hidden behind the jaw.
- **Length test:** neck / eye-to-chin distance stays .42-.55 at all pitches. It was .69 looking up, which read as too long; now .42-.53 (`neckm.cjs`). Visible neck under the chin: .05-.20 FW at rest, .20-.28 looking up; above .35 reads long.
- Lifting the head bone AND the shoulders when looking up counts twice. A low collar shows the same neck as longer.
- Chin shadow: slanted, clipped to the neck, driven by head X, wider on the far side. Chin line above the shadow, fading to 0-30 % at the far jaw.
- Tilt pivot low on the neck; a choker turns 70-80 % of the head's roll.
- Neck and face skin tone match, and the neck picture continues well below the collar.
- A lean built on |x| has a kink at 0; use softplus `a*ln(1+e^(x/a))`.

## Fast drags
- Parent the head to the body: add the torso's displacement at the neck base to the head transform. Otherwise the late body spring shears the neck in a quick reversal, though every still looks right.
- Track nose, chin, neck top, neck base and collar on every frame (`tools/swing.cjs`).
- Chin against collar in the down corners near zero or opposite to the turn: too much automatic roll or body slide.
- Blinks on turns need a cooldown of about 2 s.

## Hard things worn on the head (headset, crown, glasses)
- Never swap drawings by head angle. Build a small 3D solid in head space and project every point with the same function as the face.
- Far cup behind the head, near cup in front, masked by the face outline. No cross-fade: the 8-degree fade tried earlier was dropped. Named hair locks lie over band and cup.
- Before a hand reaches mouth or chin, swing the microphone arm up in about .4 s.

## Check
- [ ] Table printed, order right, no part missing (ears, bun, bow, parting included).
- [ ] Nine angles plus yaw ±24 and ±34 with pitch 12, 18, 21; hair hidden and shown; full size.
- [ ] Real pointer drag through the middle, slow and fast; every frame looked at near the centre.
- [ ] Forelock keeps its distance to nose and inner eye corner at all angles.
- [ ] Neck ratio at pitch -20 to 24, standing and seated (chin to collarbone within 5 % of standing).
- [ ] Every new face mesh is in the head mesh list, or it stays behind in the turn.
- [ ] Headwear: 7 hairstyles x 7 yaws, then a filmed sweep of yaw, pitch and roll together.
- [ ] Limits still fit a tracker (MiraZ yaw ±26, pitch ±16, roll ±14 while tracking).

Related: `puppet-expression-acting` blinks and gaze, `puppet-soft-physics` hair, `puppet-body-acting` seated neck, `puppet-skin-shading` neck colour, `puppet-frame-compare` side by side.
