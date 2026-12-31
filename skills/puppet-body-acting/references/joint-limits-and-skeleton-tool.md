# Joint limits and the skeleton tool

## Limits
| joint | healthy adult [R] | advice for the puppet |
|---|---|---|
| shoulder raise | 0-180 | 170 |
| elbow | CDC women 150, about 5 past straight | 0-145 |
| forearm twist (palm down / up) | 75-90 | 75 / 80 |
| wrist bend down / up | textbook 74 / 66 | 60 / 60 |
| wrist sideways, thumb / little finger | 19-20 / 28-35 | 20 / 30-32 |
| hip forward / back / out / in | 120 / 20 / 45 / 25 | 120 / 18 / 40 / 20 |
| knee | 140-150 | 140 |
| ankle up / down | 15-20 / 50-55 | 14 / 55 |
| neck turn / side / down / up | 70-80 / 35-45 / 45-50 / 55-60 | 70 / 35 / 45 / 55 |
| finger knuckle / middle joint | 0-90 / 0-110 | end joint = 2/3 of the middle joint |
| finger spread | +-15 each | thumb excepted |

What people really use (CMU motion capture, 13,000 postures), percent of postures below the value:
| | 1 | 5 | 25 | 50 | 75 | 95 | 99 |
|---|---|---|---|---|---|---|---|
| elbow bend | 13.8 | 21.8 | 38.6 | 57 | 87.4 | 127.8 | 140.9 |
| wrist bend | 8.4 | 17.6 | 26.4 | 33.3 | 41.2 | 57.3 | 68.6 |

A straight 0 degree elbow is therefore rare in real life; leave 10 to 15 degrees.

The textbook wrist figures come from search summaries; the source article could not be opened.

## Tool 1: arm on a real skeleton
Folder `<TOOLS>/biomech`: MyoSim full body on MuJoCo, own Python. The model's joint limits: elbow 0-130, twist +-90, wrist bend +-45, sideways 10 (thumb) / 25, shoulder 0-180. They are tighter than people at elbow and wrist, so a failure there needs tool 2.

Git Bash:
```bash
cd <TOOLS>/biomech; P=./env/Scripts/python.exe
# Which side can the hand show?  SIDE TURN UPPER FORE HAND, then two optional lengths
$P palm.py R 0 100 280 280 2>/dev/null | grep palm
# How comfortable is exactly this pose?
$P armcheck.py fit  R 0 100 280 280 2>/dev/null        # seated or foreshortened: add upper-arm and forearm length, e.g. ... 280 280 .9 .94
# Best elbow for a wrist place: cm from the shoulder on screen, x right, y down
$P armcheck.py find R 0 -5 20 2>/dev/null
```
- SIDE is her own side. Her right hand is on the left of the screen.
- TURN is the chest turned toward screen left: 0 standing in front view, 35 in the seated view.
- UPPER, FORE, HAND are screen angles (0 right, 90 down, 180 left, 270 up).
- The two lengths are visible length / true length. A segment pointing at us is below 1. Leave them out for flat arms.
- One run took 116 s on a busy computer (range 46 to 157 s). Use a long timeout and `2>/dev/null`; the "empty prefix" warnings are harmless.

Reading a line, real output of the first command:
```
free              palm faces us -0.03, screen x 0.94 | worst margin 0.48 (elv_angle) | pro_sup 20 flex -1 elbow 61
PALM to us        palm faces us 0.92                 | worst margin 0.06 (pro_sup)   | pro_sup 84 flex -34 elbow 37
BACK to us        palm faces us -0.99                | worst margin 0.26 (pro_sup)   | pro_sup -66
palm to the head  palm faces us -0.00, screen x 0.96 | worst margin 0.40 (elv_angle)
palm outward                                         | worst margin 0.00 (pro_sup)
```
- `palm faces us` 1 = palm, -1 = back, 0 = edge. `free` = what a relaxed person shows.
- `worst margin` 0 = a joint stands at its stop, 1 = in the middle. The joint in brackets is the one that suffers.
- `angles off` (degrees) must be near 0. If not, the skeleton could not reach the drawn pose and the margin is worthless.

Measured poses (margins):
| arm (right, screen angles) | free | palm | back | to head | outward |
|---|---|---|---|---|---|
| upper hanging, forearm up: 100 280 280 | .48, edge | .06 | .26 | .40 | .00 |
| bent in front of the body: 36 -75 -75 | .39 | .08 | .28 | .39 | .01 |
| both arms high or out, seated win | .4, palm side | near free | .00 | - | - |

Hanging arm: thumb edge is free; palm fully to us .04.

## Tool 2: wider limits
```bash
cd <TOOLS>/bodytools; P=<TOOLS>/biomech/env/Scripts/python.exe
$P relimit.py BIO_OUT.json OUT.json [n]     # elbow 0-150, wrist +-70, sideways -25..35; 178 poses took 315 s
$P shoulder_rise.py                          # collarbone and shoulder path
$P timing_fit.py                             # stroke time against distance
```
41 of 178 failed poses passed with these limits. 115 of the other 137 failed on forearm twist.

## Tool 3: every act at once (MiraZ)
```bash
cd <PROJECT>
node qa/dev/bio.cjs PAGE.html OUT.json PART OF      # samples each act, standing and seated, 10 per second
cd <TOOLS>/biomech; ./env/Scripts/python.exe biocheck.py DIR_WITH_JSON OUT.json   # absolute paths; OUT outside DIR, or the next run reads it as input
```
- Run several parts side by side into one folder. A full check: 424 acts, 1027 poses, 470 s.
- It calls a pose bad when an angle is off by over 14 degrees, a margin is under .04, or the hand side seen disagrees with the drawn side.
- The drawn side comes from two name lists (PALM, BACK) in `biocheck.py`. Enter every new hand picture there.
- The last run (178 bad: fist 36, laugh 23, chest 23, point 19, paw 19, stop 16, claw 14) is older than the palm-side fist and the wrist clamp. **Run it again before using the list.**
- Ten samples a second miss 83 % of one-frame flips. Use the 60 fps tests for those.

## Do not
- Do not judge drawn pictures with MediaPipe: on MiraZ it put the shoulders on the cat ears with visibility 1.00.
- Do not use AMASS, SMPL or MANO data in a product: non-commercial. CMU motion capture is free, credit text in `<TOOLS>/mocap/cmu/READMEFIRST.txt`.
- Do not load the chain XML files directly ("Unrecognized XML model type"). Use `myo_sim.load("myofullbody")`.
