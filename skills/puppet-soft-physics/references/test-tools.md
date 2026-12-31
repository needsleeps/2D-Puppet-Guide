# Test commands and results

Run from `<PROJECT>` in Git Bash. Tools marked (skill) sit in this skill. All only read the page.
Pictures and numbers need `step` and then `deform`; without `deform` the old shape is read.

| Command | Shows |
|---|---|
| `PG=MiraZ.html node work/physics/trace.cjs` | step test of every hair, bow and skirt chain |
| `PG=MiraZ.html node work/physics/hem.cjs` | hem bump, kink, wind range, answer per frequency |
| (skill) `node <SKILLS>/puppet-soft-physics/scripts/chest-phase.cjs PAGE OUTFIT act1 act2` | chest gain and lag against the trunk, own play, sign changes, jolt with its time |
| `node qa/dev/chmax.cjs PAGE OUTFIT act...` | chest range |
| `node qa/dev/chest.cjs PAGE OUT.jpg outfit@act@t0@dt@n` | chest frames |
| `node qa/dev/jerk.cjs PAGE scenes.json` | sudden changes at 60 fps |
| `node qa/dev/jerkall.cjs PAGE OUTFIT "ids"` | the same for groups of acts |
| `python .../puppet-soft-physics/scripts/springfit.py fit|sim|table` (skill) | clip to spring numbers |

`tools/spring.cjs` uses names that no longer exist; do not use it. Plain `python` has no numpy; `springfit.py` does not need it. For numpy, cv2 and pillow use `python`.
For your own page scripts: give a fixed random seed and clock **before** the page loads (`addInitScript`), open a fresh page for each run, and end with `process.exit`; Chrome sometimes does not close and the call hangs for 2 minutes.

## Results of the last round
Step test, published `MiraZ.html`, head 0-30 deg in .4 s (units beside the root):
back hair -139, +41, -13, calm 1.78 s; side -151, +55, -20, 1.67 s; bow 91, -41, +19, 2.08 s; wave back -243, +83, -30; bob -57, +9, .73 s; twin side -91, +44, -18, 2.4 s.

Chest, outfit navy (`chest-phase.cjs`):
| Act | Published: gain / lag / jolt / squash | Build n20: gain / lag / jolt / squash |
|---|---|---|
| jump_back | 1.02 / 0 / 4.1 / .86 | 1.07 / 0 / **30.0 at .32 s** / .30 |
| bunny_hop_steps | 1.04 / 0 / 3.6 / .80 | 1.07 / 0 / **30.8 at 2.53 s** / .26 |
| wave_big | 1.19 / .03 / .7 / .23 | 1.27 / 0 / .9 / .03 |
| idle | 1.03 / .02 / .1 / .03 | 1.15 / -.02 / 0 / .01 |

Reading: the new chest is nearer to the clips (no lag, r .994-.998 against .972-.994, squash one third or less). It has one new fault: at take-off the extra offset drops from +52 to -16 units within .05 s. The spring itself is smooth there (18 units, flat), so the jump comes from the direct part "height minus slow average" running from one cap to the other. That cap is already soft (`42*tanh`, factor .28), so a softer cap will not cure it. Suggested repair, not tested: limit how fast that part may change, or lower the factor .28.
The gain of `idle` means little, because the trunk travels only about 31 units there: a second run of n20 gave 1.05 instead of 1.15. `wave_big` repeated at 1.26, lag 0.
The published page still had the old chest in the last study round. The new one is not judged yet.
