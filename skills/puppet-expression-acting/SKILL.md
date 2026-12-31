---
name: puppet-expression-acting
description: Time and shape expressions, eyes, lids, lashes, gaze, blinks, winks, cheeks, blush, smiles and laughs of an anime 2D puppet so they feel alive, including a heart-stopping laugh-to-eye-contact smile. Holds key numbers, clip timings with time stamps, stills and check tools. Use when expressions look like switched pictures, a smile looks polite or flat, blinks or lashes look mechanical, a gaze looks dead or angry, cheeks do not take part, idle motion looks frozen, or before drawing or changing eyes.
---
# Expression timing

An expression is a small performance: lids, brows, mouth, head and hair change at different moments.

Marks: **[clip]** measured in a clip, **[code]** already in MiraZ `app/rig.js` in the last study round, **[guess]** untested start value. Anything marked [clip] but not [code] is untested on MiraZ. Units: FW face width, EW eye width, IW iris width.

References:
- `references/eyes-and-lids.md` read before drawing or springing eyes: B-06 eye build, blink curves, lash and iris springs, gaze limits
- `references/clip-timings.md` read before timing an expression: every clip with time stamps, conflicts, clips not to copy
- `references/cheeks-blush-ears.md` cheek puff and press, blush layers, face shadow, tears, ears
- `references/history-and-tools.md` what failed on MiraZ and why, commands, clip moments

## Order of work
1. Put 6 to 10 enlarged clip eyes or faces beside your own BEFORE drawing. MiraZ lashes were redrawn and rejected because this step was skipped.
2. Name the feeling and pick its order type from the table below. Do not use one order for all.
3. Set the two end poses. A stranger must name the expression from one small picture (100 px face).
4. Time the change, then film it at 30 frames a second.
5. Repair the worst frame, usually half-lid or the first open-mouth frame, and film again.

## Change from one face to the next
Never move every value at once. MiraZ queue in seconds after the change starts [code]:

| Part | Start |
|---|---|
| lids close, stay shut | 0 to .10, shut about .07 to .15 |
| brows | .05 |
| smile lids | .07 |
| mouth, form, width, comic mouths | .11, still under shut lids |
| teeth, press / smirk, bite / tongue | .11 / .13 / .15 |
| blush | .18 |

- Surprise opens the lids at once, no blink, delays x .55.
- No blink when either face already has shut eyes, when the change is small, or within .7 s of the last one.
- Comic eyes, pupil shapes and other picture swaps happen only while the lids are fully shut (VVpz 38, 68, 72 s).
- Use a slow, moving swap (close .13, shut .33, open .10, mouth in the last .10 s) for at most one change in three (NVsi 122.47 to 123.24).

**With a gesture:** the face starts before the arm: gaze -.12 s, lids -.10, brows -.08, mouth -.05, head 0 to +.05, blush +.10 [guess built from clips]. In the last study round, 907 of 1000 face keys in the act library sat in the same key as an arm or stance change, so face and arm still start together. Do not change the face in the middle of a fast body move; finish it .12 s before or start .05 s after.

## Order by type [clip]

| Feeling | What leads |
|---|---|
| shy | eyes 0, blush +.05, mouth +.2, hair +.25 |
| deadpan | mouth 0, lids +.1 to .2, head dip +.1 to .25, turn +.3 |
| anger | ears and lids 0, face shadow +.15, all done +.3; pass through a flat brow for .4 s |
| punch line | mouth 0, lids +.1, brows +.2, eyes shut +.7 |
| laugh | eyes and mouth within one frame, head peak +.1 |
| smirk | mouth leads the head by .1 to .17 |
| shut-eye smile | head dip 0, lids +.07, lowest +.25, mouth widens +.45, parts +.8 |

One mouth corner may trail the other by .03 to .1 s; from .125 s it looks wrong (3D face study, 2017).

## Heart-stopping smile (30 fps clip)
1. Closed soft smile, gaze on the viewer.
2. Lids shut in 2 frames into a clear upward arch while the mouth is still closed.
3. Two frames later the mouth opens, full in 3 frames. The head drops and tilts strongly.
4. Lids reopen after about 6 frames, WIDE, while the mouth still laughs. This eye contact is the moment that works.
5. Hold with a slow drift. MiraZ then settles into a haughty half-lid smirk.

Shapes: mouth 1.9 times wider than neutral, straight upper edge with teeth band, deep lower curve, inner brows up, stronger blush. Do not only scale one mouth shape.

**A smile needs the eyes.** Lower lid up .05 to .09 EW, outer upper corner down .11 EW, upper centre fixed (KrrH 339.80 against 342.00). Without lower lids and cheeks it reads as polite (fhq8 160.9). That is correct only for a smirk.

**Release of a laugh:** mouth first, eyes .3 to .6 s later, one blink, corners last over .8 to 1.2 s (3dzX 32.6 to 33.95).

## Blink
- Everyday: close .07 s, shut .03 to .07, open .13 to .20 with a soft end. Opening is 2 to 2.5 times slower than closing. Never open in one frame.
- Acted: shut 5 to 16 frames. Accent: .06 / .14 / .13. Nervous: four blinks in 1.6 s.
- Rate per minute: rest 17, talking 24 to 26, staring or stern 5 to 8. Vary the gap; rare doubles (MiraZ 2 to 5.4 s, 18 % doubles [code]).
- Upper lid does two thirds of the way, lower lid the rest. Equal travel looks like a reptile. The shut line is a thick lash curve.
- After opening, the lid passes its rest height by 2.5 % IW and is back at .45 s. The old note "a lid does not bounce" was wrong (mAj3 57.13 to 57.60).
- Brows and cheeks stay still in a plain blink; they drop .01 to .02 FW only in an acted one.
- The iris is squeezed wide and springs back within .5 s, lashes whip and settle in .5 to .9 s. Springs: `eyes-and-lids.md`.

**Wink:** prepare .27 to .3 s, move .07 to .10, hold .35 to .5 with the head leaning to that side, return .25 to .3. Each eye needs its own spring chain. Both eyes must be drawn the same way: a painted lid beside a comic symbol eye was wrong in ten MiraZ faces.

## Gaze
- Eyes arrive first, head follows 30 to 40 % of the way .03 to .05 s later, only for a real look. Small jumps (±.05 to .10, every .6 to 1.5 s) never move the head.
- Limits: side .10 EW with a large iris, down .13, up .08 (KrrH). Under a half lid (below .6) limit looking up to .3, otherwise only white shows.
- Upper lid follows the gaze: 13 % of the eye height down, 3.6 % up (jtCa).
- Idle: contact 2 to 4 s, a glance .4 to 1.2 s with the head still, then back [guess].

## Lower lid
Move the lower line, lower lashes and eye white with the SAME key shapes. Draw a smooth rim over the clipping edge, otherwise a jagged white or skin gap shows at half-lid. Check keys at .3 and .5, not only 0 and 1.

## Character
- B-06 decides the face. Its eyes are quieter than most clip eyes: thin brown-red lashes, flat wine iris, one light. Take TIMING from clips, not their decoration.
- Haughty: lids about 80 %, chin up, thin calm brows, long narrow eyes, small one-sided smirk. Strong brows and a stare read as angry. Round cartoon eyes read as someone else.
- Smirk: brow to iris distance down 15 %, mouth 1.4 times wider. `lidT` above 0 raises the outer corner (fierce), below 0 lowers it (sad).
- Each mood gets its own head pose. If the face is unreadable in a full-body view, enlarge the head tilt and brow, not the symbols.
- Idle: slow sines with unrelated periods, 6 to 7 % FW drift in lively clips, chest 40 % of it. A hold drifts up to 5 %; a dead hold over .5 s looks frozen.

## Comic signs
Fire and aura: three rows (dark and wide, middle, thin bright), hot core inside the front rows, all rooted below the floor, a few embers. Low opacity over a light page turns grey, so use saturated colour at .6 to .85. Focus lines run past the screen edge and start at two distances. Forehead gloom fades into the hairline.

## Check
- [ ] Strip every 1/30 s for five different pairs, A to B to A. No double mouth, no odd half-moon eye.
- [ ] Shut, .3, half, normal, wide lids x centre and four gaze corners, zoomed. White never passes the inner lash tip.
- [ ] Eyes only (mouth covered): a real smile and a smirk must differ.
- [ ] 300, 100 and 40 px face width beside B-06.
- [ ] Turned ±26 to 36 degrees with the expression on.
- [ ] 60 s idle, counted: 14 to 20 blinks, 8 glances with a still head [guess].
- [ ] Play at normal speed. "0 errors" from `allrun.cjs` proves only that the code runs.

Related: `puppet-mouth-tongue` mouth shapes, `puppet-head-turn` blinks on turns, `puppet-body-acting` gestures, `puppet-soft-physics` hair, `puppet-skin-shading` blush colour, `puppet-study-first` clip study.
