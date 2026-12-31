---
name: puppet-cloth-ears-tail
description: Make cat ears, tail, skirts, coats, sleeves, ribbons, bows, pendants and charms of a 2D puppet move as living or hanging parts, with layers, delays, spring values and fold times per part measured from clips, plus a step-test script. Use when ears look glued on or only rotate, a tail swings like a stick or looks unlike the hair, a skirt or coat moves like a board or slides off the waist, a sleeve leaves the wrist, a ribbon or charm is stiff, or when adding any of these parts. The spring law, hair, chest and how to measure a clip are in puppet-soft-physics.
---

# Ears, tail, cloth and ribbons

Units: `fw` = face width; 45 units = 1 cm in MiraZ. T = time of one full swing, z = damping.
Marks: [M] measured, [E] read by eye, [G] guess, test it first. Read `puppet-soft-physics` for the spring law.

## Two kinds of parts
- **Muscle parts: ears, tail.** They act first and swing second. A mood or a sound moves them although the head is still. Pure physics makes them look like cloth.
- **Hanging parts: skirts, sleeves, ribbons, charms.** They never start by themselves. They need a root that never leaves its place, a delay and a rest.

## Numbers per part
| Part | Move time or T | z | Late against root | Size | Source |
|---|---|---|---|---|---|
| ear fold down / up | .30-.45 s / .20-.40 s | one small return | .1 s after the head | half the ear stays visible | [E] 6 clips |
| ear flick | .13 out, .07 hold, .15 back | - | - | one ear only | [E] 0h5C |
| ear tip | T .3 s | .27 | middle .03-.07, tip .07-.15 s | limit 16 deg | delay [E] t5MW, zAWm; spring = rig |
| tail, calm | 3-4.2 s a cycle | - | tip .3-.6 s after root | root 44, tip 180 deg | [E] 0h5C, 88yT |
| tail, happy / tense | 1.6 s / 2.1 s a cycle | - | same | | [E] YEkA, oL6K |
| long skirt | T 1.0-1.1 s | .25-.45, see conflict | .10-.15 s sideways | hem 1.2-1.5 x the hip | [E] z8rk, [M] oL6K |
| short stiff skirt | T .7-.8 s | .4 | .08 s | | [G] |
| coat tail | crosses in .35-.4 s | .45 | .1-.3 s | hangs against the lean | [E] vRGM |
| sleeve hem | T .4-.55 s | .30 | .10-.25 s | cuff weight 1, falling to .3 | delay [E] gX7H; spring = rig |
| neck bow tails | T .8 s | .25 | .10 s | | rig value, not from a clip |
| ribbon, charm, earring | T .5-.6 s | .2-.3 | .06 s | 25-30 deg | [M] q_2M, K4x8 |
| brooch, pin, waistband, hat brim | none | - | 0 | 0 | keep still |

Up and down everything is nearly in phase (0-.03 s). The delays above are for sideways motion.

## Ears
1. Layers: back shell, front shell, pink inside, front tuft, root tuft of head hair over the seam. The root tuft hides the turning point.
2. A fold is a **turn in depth, not a rotation**: pink narrows to 0-.3 of its width, the back of the ear shows, the outer edge drops, the tip bends last.
3. Chain of 2-3 segments as children of each other. Two bends in one mesh stretch the ear instead of curving it (DEIw 144-172 s).
4. Tuft turns only 20-30 % of the shell.
5. Tilt: only the ear on the low side falls, in .2-.33 s. The high ear stands and gets slimmer. Mirror the sign for the other ear.
6. Second ear .03-.10 s after the first. Same frame looks like a switch.
7. Blink: ear jumps up 6 % fw at eye closure, falls 17 % in .17 s, back in .2 s (DEIw 277.6). Use a third of that for a calm adult, and not on every blink [G].
8. Brows and ears together change the mood without the mouth: both down .40 s = annoyed, up .33 s with 20 % overshoot = alert (DEIw 479-482).
9. Idle: a flick every 6-14 s, one ear, a third of them double. Never in rhythm.
10. Order in a head pat [E]: touch, lids .07 s, ears .13 s.

Conflict: in QWxg the head wings lead the head by .15-.2 s, in others ears follow. Both are right: an acted ear leads (attention), a swinging ear follows. Decide per act.

## Tail
1. Fasten at the spine under the waist, always behind legs and coat. It may be hidden for a while.
2. A wave runs from root to tip; the root turns back while the tip still travels: an S.
3. Slow hang at both ends (.6-.9 s), quick crossing (.33-.5 s). A plain sine looks like a pendulum clock.
4. Range: 60 deg good, 15 too small, 100 snapped (i2yR). Give the bend 6-10 % more width on its outside.
5. It answers the head: .1-.4 s after it, larger than it, no return swing when it arrives (cfDU 49.3-50.4).
6. Mood: rises in .3 s when she wakes up or is pleased, sinks in 1.2-1.6 s when sad (yiIR 42-45). Tip flick .4-.5 s.
7. Change side every 20-34 s, over 3 s.
8. Colour: compare the medians of tail and hair in the same light **before** cutting. Draw it as one straight horizontal piece, tuft at the end, seen from the back and the front.
9. Seated: another tail pose is needed, not the standing one through the chair.

## Skirts and coats
1. Waistband has no play at all. Weight 0 at the seam, slow start, full at the hem.
2. Three levels: whole bell, single panels, hem edge. Each .03-.10 s later than the one above.
3. Follow the **hip**, not the head. Hem sideways 1.25-1.35 x the thigh; one corner rises 7 % while the other sinks (oL6K 1.4-4.0 s, iMWm).
4. Falling body: bell opens; rising body: closes. z8rk 266.9-268.7: hem -16 %, +11 %, -3 %, rest after 1.4 s. 88yT: hem +17 % at the lowest point.
5. After a landing one dip .10-.15 s later, still after about .35 s (78Oe).
6. A knee pushes the hem from inside; the shadow of the hem on the thigh is a child of the hem.
7. Tie neighbour chains sideways, bump under 40 units. Kink between two pieces under 18 deg.
8. A coat needs two layers: front panels before the legs, lining behind them. One flat layer cannot be both.
9. Stiffness per outfit: heavy brocade slow and small, thin cotton quick, pleats keep parallel folds.

**Conflict on damping, not solved:** Live2D samples z .5-.76 (almost no return), finished model z8rk about .15 for the big swing and .38 for the next, MiraZ .28. Do not average. Make an A/B page with .28 and .45, same act, and let the owner choose.

## Sleeves
- The cuff is fixed to the wrist: seam weight 1, falling to .3 at the free hem. Wrist frill follows the wrist with no delay.
- Three layers late by 0 / .05 / .10 s. The lining opens on the outward swing (gX7H).
- Arm raised: the loose part sinks toward the elbow. 95 units looked right on navy, 150 was too much. Puffs at most 45 units.
- Arm turn, elbow and wrist limits: `puppet-body-acting`.

## Ribbons, bows, charms
- Hook position comes from the mesh it hangs on; only the angle is a pendulum. Up and down it is rigid.
- Two pieces side by side get different times, for example .46 and .52 s.
- Bow in a fast rise: width +15 %, height a little less, settled in .6 s (K4x8 54.9, cfDU 79-80).
- Chain: .025 / .058 / .075 s from top to bottom (K4x8).
- Gold: one short flash when it passes the light, not a constant blink.

## Order of work
1. Look at a render of the part at rest: root covered, layers present, hidden art painted. Missing layers cannot be repaired by springs; go to `puppet-part-cutting`.
2. Fix the root. Move the body to its limits with all springs off. No gap may appear.
3. Acted motion for ears and tail (keys for fold, wave, mood).
4. Delay, then T, then z, then size.
5. Run the step test, then walk, jump, seat, wind, and every outfit.

## Checks before showing
| Check | Pass |
|---|---|
| from the Reborn folder: `node <SKILLS>/puppet-cloth-ears-tail/scripts/ear-tail-step.cjs PAGE OUTFIT HAIR` (2-4 minutes, longer on a busy machine) | every part answers; the times differ; ears calm in 1.2 s, hem in 1.5 s, bow in 2 s |
| ear at full fold | back visible, no plain rotation, root covered |
| waist and cuff at body limits | seam moves 0 units against its root |
| tail against legs, coat, chair | behind, never cut off |
| tail and hair colour | same medians, seen side by side |
| 60 fps view | no two parts turn back in the same frame |

Result of build n20 (the last round): ears and hem pass; bow calm 1.62 s; **ear tips move only .2 deg and the tail does not answer a head turn at all**, only the hips (first against them, +60 % return, calm 1.6 s). Both are the next gains: see `references/rig-state.md`.

## References
- `references/ears-tail-clips.md` clips with time stamps.
- `references/cloth-ribbon-clips.md` clips with time stamps, official sample values.
- `references/rig-state.md` how MiraZ does it now, test results, what to try next.
