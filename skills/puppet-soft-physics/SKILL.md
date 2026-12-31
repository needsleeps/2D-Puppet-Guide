---
name: puppet-soft-physics
description: Tune spring motion of a 2D puppet so it is soft and natural instead of stiff, nervous or rubbery. Covers hair locks, bangs, chest, whole-body sink, wind, pulling by hand, and how to measure a spring from a clip and turn it into numbers. Holds spring values per part, clip findings with time stamps and tested scripts. Use when hair or chest looks fixed, trembles, swings together like one sheet, arrives late, crosses an eye or keeps swinging too long, when a chest looks loose from the trunk, or when any part needs a period, damping or delay. For skirts, sleeves, ribbons, ears and tail use puppet-cloth-ears-tail as well.
---

# Soft physics: spring law, hair, chest

Units: `fw` = face width. In MiraZ 45 units = 1 cm, figure about 7,500 units. T = time of one full swing, z = damping, tau = delay.
Marks: [M] measured on a clip or on the page, [E] read by eye, [G] guess, test it first.

## Rules that decide most cases
1. **Up-down motion is nearly in phase for everything. Lateness belongs to sideways motion.** Chest, braid, bow and hem follow a dip within 0-.03 s [M, 5 clips]. A chest that lags up and down reads as loose from the body. Two chest versions looked wrong for this reason (our reading).
2. **Hair is driven by the speed of the head, not by its angle.** It moves against the turn first, passes its rest once or twice, and hangs normally again although the head stays turned. Only tilt, lean and wind hold it away [M WQ35, E i8Rl].
3. **Soft = late tip plus one or two small returns.** One return of 25-40 % and a second under half of that. More returns look like rubber, none looks like cardboard.
4. **Every part has its own time.** Spread periods by 10-20 % between neighbours. Equal times make one sheet.
5. **Something beside it must stay fixed.** Brooch, headband or waistband without play makes the soft part readable.
6. **A turn moves the chest by depth, not by physics.** No delay, no swing.
7. **Measure the clip, then the page, then change.** Rounds tuned by feeling were repeated; measured rounds were not.

## Spring law
- Swing: `a = (2*pi/T)^2 * (target - x) - 2*z*(2*pi/T)*v`, fixed substeps of at most 1/150 s. Never one step per frame.
- Next peak on the other side is `exp(-pi*z/sqrt(1-z*z))` of the one before: z .20 = 53 %, .30 = 37 %, .40 = 25 %, .62 = 8 %, .70 = 5 %.
- Chain of nodes: give each node its own spring on a **delayed copy of the root**: `target_i = root(t - tau*s_i) + rest offset`. Do not hang spring on spring; that raised slow swings 1.3-2.2 times [M].
- Take the input from the raw target (tracker or act), not from the smoothed head. Smoothing twice kills the whip.
- Clamp softly (tanh). A hard cap shows as a stop. If a chain spends time at its cap, lower the gain.
- Large and small swings differ in finished models: a large swing loses about 30 %, a small one 65 %. Recipe in `references/spring-numbers.md`.
- Let the delay end in a rest. Sum of tau and spring must be calm within 2 s after a normal turn.

## Start values (rig of the last round, step-tested; check `SOFT` and `HSOFT` in `app/rig.js` again)
| Part | T s | z | tau s | Calm after a .4 s turn |
|---|---|---|---|---|
| back hair, long | 1.15 | .34 | .21 | 1.8 s |
| side locks | .85 | .30 | .12 | 1.7 s |
| twin tails | 1.1 | .25 | .16 | 2.4 s, upper limit |
| bob | .50 | .50 | small | .7 s |
| fringe locks | .56 | .40 | .035 | under 1 s |
| chest, main | .30-.32 | .62 | 0 | .5 s |
| chest, second mass (squash) | .30 | .38 | 0 | .7 s (`springfit.py sim`) |

Real length gives the period: 25 cm .84 s, 46 cm 1.13 s, 97 cm 1.65 s. Lists per hairstyle, Live2D pendulum values and other models: `references/spring-numbers.md`.

## Hair
- Roots lag 0. Tips trail 3-8 frames at 30 fps, long locks 9-14 frames.
- Size order: side locks about 1.5 x the fringe. Front locks about one third of the back hair [E F1Jf].
- Fringe: one lock leads, the rest follow less. A lock may cross an eye for at most .15 s, then must return [E H6RV 18.6-20.0].
- A tip runs on an arc and keeps its length within 3 % [E VitW]. If it gets longer, the chain moves by offset instead of angle.
- Nod: locks open widest at 85-100 % of the fall and close within about .2 s [E i8Rl].
- Tilt or lean: long back hair hangs to the ground, so it turns back by nearly the full tilt [setting read on screen, OjRo].
- Idle: tips move 3-6 x the trunk, following the breath of about 4 s.
- Wind: one base plus gusts that travel across the figure; own phase per strand. All strands together look like a shaken picture.

## Chest
- Fasten it to the trunk: own up-down play 14-36 units in normal acts, up to about 60 in a real jump [G, targets; the code stiffens from 46 down and 66 up]. Gain against the collar 1.0-1.35, lag 0-.03 s [M: 0h5C 1.30 / 0.00 s; cfDU 1.23-1.34; Rsyt 1.00-1.08].
- Sideways it moves less than the shoulders (gain .64-.66) and .05-.08 s late [M Rsyt]. Sideways play above 20 units only in jumps.
- After a stop: at most one visible return, still within .3 s [M VVpz: overshoot 21-29 %, still in .30 s]. Both sides settle together.
- Squash: height and width change 1-3 % [G; q_2M shows 1.1 %], never two sign changes in one landing. The version of an earlier round hit ±88 and changed sign within .2 s; it looked wrong.
- Turn: slide the centre toward the far side, keep the arm-side edges nearly still. The far half narrows to about .5, the near half grows. Straps 4 px, centre 96 px in the same turn [M cfDU 16.0-16.4].
- Lean: it turns with the ribs. Breath: it rises with the ribs, 1 cm at most [G].
- Outfit sets the stiffness: stiff coats .4-.85 of the soft value (`SOFTB`).
- Want more life? Give it to ribbon ends, pendant and charm first, not to the chest.
- Shoulders, chest and knees jerking together is an input fault: look for a jump in the shared body curve with `jerk.cjs`, do not raise damping.

## Whole-body sink
Breathing or settling lowers the trunk about 1 cm (45-53 units, .6 % of the height). 313 units was too much. Knees bend with it, feet stay.

## Order of work
1. Name the fault: late, stiff, nervous, too long, one sheet, off its root. One fault at a time.
2. Find a clip of the same part and the same drive (turn, nod, dip, stop). `puppet-study-first` lists them.
3. Track root and tip, get T, z, lag, gain (below). Two clips if they disagree.
4. Print the range of every chain on the page first. A chain with range 0 is a wrong name, not a low gain: back hair was once dead for rounds because `Lock` did not match `RLock/MLock`.
5. Fix in this order: root position, input curve, delay, period, damping, size. Size last.
6. Step test again, then all hairstyles and outfits, then the largest act.
7. Watch it at 60 fps. Stills at 3-6 per second cannot show jerk or lateness.

## Measure a spring from a clip
1. Choose a move that **stops**: turn and hold, landing, end of a nod. Need .5 s of quiet after it.
2. Read root and tip every 1/30 s (1/60 for anything under .5 s per swing). Root = hair tie, collar, waist seam. Write `time,root,tip` in percent of fw.
3. Go to `<SKILLS>/puppet-soft-physics` first. `python scripts/springfit.py fit track.csv [stop_time]` prints lag, gain, T and z. Peaks before the stop are left out because the root still pushes.
4. `python scripts/springfit.py sim T z tau` shows what the numbers will do; compare the peaks with the clip.
5. Trust it only when the match is above .7 and two half swings are longer than 3 frames. On made data with 1 % noise it returned T .87-.93 for a true .80 and z .25-.28 for .25, so expect ±15 %.
Tracking in the browser: `puppet-study-first`. Side-by-side sheets: `puppet-frame-compare`.

## Checks before showing
| Check | Pass |
|---|---|
| step test, head 0-30 deg in .4 s | first move against the turn; first return 25-49 %, second under half; under 5 % in 2 s (twin tails 2.4 s) |
| `scripts/chest-phase.cjs PAGE OUTFIT act...` (full command in `references/test-tools.md`) | lag 0-.03 s, r above .97, gain 1.0-1.35 |
| jolt value of the same script | under 5; if it grows after a change, find that frame |
| neighbour chains | bump under 40 units, no skin or gap between them |
| largest turn with largest tilt and swing | roots hidden, no lock over an eye longer than .15 s |
| before and after ranges | written down and told to the owner, also when a part now moves less |

"405 acts, 0 errors" proves only that nothing crashed. Commands and today's results: `references/test-tools.md`.

## Do not
- Copy clips with glued hair (1pFJ, b8Rw, 2fRq, HFRi).
- Hide a wrong root with more damping.
- Use the old values "stiffness/damping 26/6.6, 32/7, 84/8, 38.5/5.2": they belonged to a law that is gone.
- Use the old rule "chest .03-.08 s later, .50-.85 of the head": wrong for up and down.
- Drive a camera-tracked parameter with added physics. Add it only to parts the camera cannot see.

## References
- `references/spring-numbers.md` spring tables, Live2D values, two-stage damping, formulas.
- `references/hair-and-chest-clips.md` clip findings with time stamps.
- `references/test-tools.md` commands, results of the last round, open faults.
- `references/touch.md` pulling hair, ears, tail and cloth by hand.
