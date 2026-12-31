---
name: puppet-body-acting
description: Pose, time and check the upper and whole body of a 2D puppet (shoulders, arms, elbows, wrists, which side of the hand shows, fingers, sleeves, seated and desk poses, neck, gestures, holding and letting go) so that a real person could do it and it still reads as anime. Holds joint limits, exact commands for the MyoSim skeleton tool, timing numbers and clip findings with time stamps. Use when adding or repairing a pose, gesture, act or seated reaction, when a hand faces the wrong way, a wrist, elbow, sleeve, shoulder or neck looks broken, or when an arm jumps, freezes or drifts. For walks, steps, standing-leg changes, jumps and balance use puppet-walk-locomotion.
---

# Whole-body acting for a 2D puppet

Marks: [R] real people or a skeleton model, [C] seen in a clip, [M] learned on the MiraZ rig, [G] guess, try it and look.
Units: MiraZ is 168 cm = 7571 units, 45 units = 1 cm. %H = share of body height. fw = face width. Screen angles: 0 right, 90 down, 180 left, 270 up.

Read when needed:
- `references/joint-limits-and-skeleton-tool.md` limits per joint, exact commands, how to read the output. **Read before changing any arm pose.**
- `references/hands-arms-sleeves.md` hand-side table, elbow build, shoulder rise, sleeves, armpit.
- `references/timing-and-gestures.md` stroke times, delays, recipes (wave, face-palm, bow, crossed arms, win), hold and release.
- `references/seated-and-neck.md` desk, chair, seated neck, win and lose.
- `references/clip-findings.md` clips with time stamps.
- `references/test-tools.md` render and number tests of the MiraZ project.

## Order of work
1. Look at a clip of the action first (puppet-study-first). Write down which part starts, how late the others are, which side of the hand shows.
2. Write the pose as five numbers: upper arm angle, forearm angle, hand angle, hand picture, side shown (palm, back, thumb edge).
3. Run `palm.py` on it. It says which hand sides a person can show in that arm position. **Settle the side before the angles.** In the first repair of the seated win act only the angles were fixed; the hands still faced the wrong way.
4. Run `armcheck.py fit`. A margin under about .1 is suspicious: change the hand picture or move the elbow. Do not hide it by bending the wrist.
5. Set the timing (table below), then draw 14 moments: six in the first .8 s, two in the middle, six while letting go.
6. Look at each joint at zoom 2 to 2.6, hand included, at least 4 times larger than on an overview sheet. Then judge the whole figure in one picture.
7. The same fault in three or more acts belongs in the engine. One round of 187 + 189 per-act corrections was thrown away for this reason [M].

## Which side of the hand
- **Forearm up, elbow bent beside the body:** the relaxed hand shows its thumb edge, palm toward the head (margin .48). Back to us .26. Palm to us only .06, with 84 degrees of forearm twist. Palm turned away from the head: impossible [R].
- **Arms high or out to the side:** the relaxed hand shows its palm side. The back of the hand cannot be shown (margin .00) [R]. A cheering fist there shows the folded fingers, not the knuckles.
- **Forearm bent in front of the body:** a fist may show its back (.28). So "a raised fist never shows its back" is only true for arms high or out.
- **Wave, stop, V sign, OK:** draw the palm although it is near the limit; people and all clips do it with the elbow a little out and the body turned. Thumb points toward her own head.
- **Hand resting on her own chest, face, mouth, crossed arms, held things:** back of the hand to us.
- **Held things (fan_open):** the fan hand showed the finger side at the mouth. Cause: the five old pictures with a thing drawn into the hand (`fan`, `tea`; drawn in 7 acts, counted on the running page) are in neither the PALM nor the BACK list of `biocheck.py`, so every count skipped them. A side check is complete only when every hand picture in use is in one of the lists.
- **Full audit, the last round** (`<PROJECT>/qa/w35/sides/`, 1261 held hands, o_mint): 85 wrong hands in 66 acts. Causes: grip pictures drawn as the other hand (gpage, gpen, gburger, gcall, tgrip), `point`/`hush` with the palm out while touching her own face, `pinch` on a raised forearm, `rock` flipped. Use `gtap` to touch her own face, `gear` to pinch there. Count hands on the running page (`info.cjs`), never by names in the act data.
- **Hanging hand:** loose fist or relaxed hand seen from the thumb edge, never a flat palm.
- Turn palm to back through the narrow edge view or through a fist, in .13 s or less, opaque all the time. Never cross-fade two hands.

## Joint limits to use
| joint | stop | normal gestures |
|---|---|---|
| upper arm raised | 170 | below 120 |
| elbow | 0 to 145, never backwards | 15 to 125 |
| forearm twist | 75 / 80 | below 55 |
| wrist bend up / down | 60 / 60 | below 40 |
| wrist sideways | 20 thumb side, 30 little-finger side | below 15 |
| neck turn / side / down / up | 70 / 35 / 45 / 55 | below 45 / 20 / 25 / 25 |

- Sources and hip, knee, ankle and finger limits are in the reference. The right column is about 70 % of the stop [G].
- **A flat palm or back seen from the front can only tip sideways**, so it gets the sideways limit, not the bend limit. Engine clamp: palm pictures -18..28, back pictures -28..18, others +-56 [M]. This replaces the single "flat hand 34 degrees" of the older text.
- True bend = hand direction minus forearm direction, plus the bend already drawn in the hand picture.
- Of 178 poses that failed the skeleton check, 115 were forearm twist, not wrist [M]. The cure is another hand picture or another elbow place.

## Shoulder, elbow, sleeve
- The shoulder point rises with the arm: 1 cm at 40 degrees, 2.6 cm at 100, 4.5 cm at 160 [R]. A fixed shoulder looks like a doll.
- Both halves of the elbow end in one shared circle, diameter = arm width, pivot in its centre. Width at the bend at most 1.15 of the straight arm [G].
- Never shorten a forearm on screen below .17 of its length; below that the drawing turns inside out (sword slash, 18 frames) [M].
- Never blend two arm angles near 180 degrees apart by the shortest way. Wrap to +-180, keep the side it started on.
- A frilled sleeve needs three layers: upper sleeve, lower frill, whole bare arm beneath. The frill hangs by gravity and slides toward the elbow on a raised forearm.
- A cloth or skin piece closes the armpit from 48 to 135 degrees of arm raise. It grows; it is never half transparent.
- Raise both arms in all outfits at 0, 30, 65, 95, 135 degrees. A second sleeve painted on the torso shows only then.

## Timing
| what | time |
|---|---|
| hand stroke | T = .41 + .23 d seconds, d in arm lengths, +-.12 [R]. The visible part is 88 % of it |
| small / large stroke | .48 / .63 to .78 s [R]; excited fists .1 to .2 s [C] |
| order of start | hip and chest 0, shoulder .05, elbow .10, wrist .16, fingers .22 s |
| second arm | .07 to .35 s later, and not the same shape |
| leaving a pose | 1.5 to 2 times slower than entering |
| wave, friendly / graceful | .52 to .60 / 1.15 s per cycle, two or three swings, each a third smaller |
- Change the hand picture at 56 % of the way up (64 % when the arm goes outward), at half on the way home. The empty hand going home shows its back.
- A pose that is held still moves: the hand drifts about 2 %H per second, head and breath go on. A hanging arm in idle swings only 1.5 to 3 degrees; 2.5 to 4 looked restless [M].
- A stroke must end before the next key of the same arm, or claps and punches never arrive.

## Contact and release
- A hand on the face is a child of the head (100 %), a hand on the hip a child of the pelvis, a prop a child of the chest. Two hands on one thing are both children of the thing. Wrist play there +-8 degrees. Slide under 1 %H.
- Letting go of face, chest or hip: go through a passing pose in front of the body for .34 to .40 s, then hang. Not when seated, holding, behind the body, or arms wide out; wide arms sink straight down.
- Held things vanish in the first 20 % of the way home at constant size. Worn things appear when the hand arrives.

## Body softness and lean
- Idle and bounce: the body sinks at most about .6 to .7 %H (45 to 53 units). At 313 units the proportions break. Put softness into chest, ears, tail, hair, thighs and hem. Real crouches, jumps and acts may go deeper.
- Chest leans half of the head tilt and turns 10 to 20 % of the head turn. Hips and shoulders tilt opposite ways in a posed stance: hips 4 to 7 degrees, shoulders 3 to 6 back [C].
- In a crouch only the legs shorten. Head and trunk keep their size.

## Seated
- Measure shoulder, elbow, wrist, desk top and seat **before** moving anything. The desk top lies at elbow height (elbow 90 to 120 degrees). It was 3.5 cm too high once, and more than ten nudges of the hands did not cure it.
- Neck: limit the growth when looking up (neck to eye-chin distance was .47 at 0 degrees and .69 at 24 before the repair; aim .42-.55). Compare with the standing neck at equal scale, hair hidden.
- Elbows that lean on the table stay fixed within a pixel; the hands and head move.
- Paint a hand together with the thing it holds or touches.

## Checks before delivery
- [ ] `palm.py` agrees with the drawn side of every raised, resting or holding hand
- [ ] margin .1 or more, or the pose was looked at enlarged and judged
- [ ] wrist sideways inside -20..30, elbow never backwards, forearm share .17 or more
- [ ] no one-frame move over 60 units (1.3 cm), no jolt over 8 (change of joint speed) except landings
- [ ] 14 moments per act, standing and seated, both arms, all outfits touched
- [ ] start from idle and start from another act both looked at
- [ ] every fault seen in the picture is written down, also those next to the thing being checked
- [ ] a passed number was not reported as "looks good"
