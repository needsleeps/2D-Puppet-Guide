# Neck, headwear, hair in turns, history

## Neck construction
- Hidden length behind the jaw about 1 NW (M6v2 293.2). A closed back-of-skull layer overlaps the neck by at least .1 FW, or a hole opens in the down corners.
- Shadow slanted, clipped, driven by head X (Krwh 850, NdU 2133, rYtf), wider on the far side. Chin line above the shadow; VitW shows the fault at 1374 and 1461.
- Chin line fades to 0-30 % at the far jaw (ipH).
- Neck texture or tattoo slides .05-.08 FW inside a fixed outline (DEIw, O-zt).
- Choker takes 70-80 % of head roll (88yT 29.17).
- A soft muscle line only while twisted.
- Chest dips .06-.10 FW while the head crosses the middle, no delay; sideways 2-6 frames late, last movement up to 14.

## Neck length on MiraZ (`node qa/dev/neckm.cjs MiraZ.html`, the last round)
| pitch | -20 | -12 | 0 | 6 | 12 | 18 | 24 |
|---|---|---|---|---|---|---|---|
| neck / eye-to-chin, units | 155/365 | 173/403 | 210/449 | 215/479 | 222/506 | 236/527 | 257/540 |
| ratio | .42 | .43 | .47 | .45 | .44 | .45 | .48 |

At yaw 34: 227/430 (.53) level, 260/516 (.50) at pitch 24. Before the repair it was .69 at pitch 24.
Visible neck under the chin in an earlier round by outfit, front then up: o_noir .27 / .38, o_hunter .37 / .40, o_school .11 / .23, o_rofan .06 / .18; clips .05-.20 / .20-.28. A low collar is part of the cause, so check each outfit.

## Fast shake today (`node tools/swing.cjs MiraZ.html`)
Range in FW: nose .743, chin .644, neck top .358, neck base .306, collar .309. Slow corners: nose 1.289, collar .615. Neck lean -14.8 to 11.1 degrees, roll ±9.8, neck jerk up to 2.4 px per frame squared.
An earlier report gave collar .087, neck top .158, jerk .7 after its repair. Whether the body share grew on purpose or the test differs is not known. Collar / nose .42 is above the 17-30 % for a pure turn and normal for a lean.

## Headset and other hard things
- Cup centre in head space [515, 1112, -40]. Depth +70 put it in front of the ear line.
- Hair locks over band and cup are named per style (`HSO` in the code). Closed styles draw only the shell.
- Cup masked by the face outline. No fade.
- Microphone arm 128 degrees in .38 s before a hand comes near.
- First test sheet: 7 hairstyles x yaw -36 to 36 in steps of 12.

## Hair in turns
- Forelock corridor: set minimum distances to nose and inner eye corner and test them at all angles after every change.
- Unsymmetric hair is never mirrored for the other side.
- Parting and horn shifts in clips differ by roll; do not use .4-.5 of nose as a yaw gain.
- Reaction and settling: `puppet-soft-physics`.

## What failed before
| Attempt | Result | Lesson |
|---|---|---|
| 15 and more turn versions checked by own stills | faults were still visible in use | capture the real page and drag |
| cross-fading six views | flat, ghosted middle | one mesh, one projection |
| changing the face only | "mask under a wig" | table for ALL parts |
| nod in screen space after yaw | corners rolled 12-15 degrees | nod around the head's own axis |
| bending neck edges by different amounts | rubber neck | whole rows |
| few chin points | flat chin looking up | points round the jaw, not too strong |
| head and body placed separately | neck sheared in fast drags | parent head to body |
| new face mesh missing in the head list | it stayed behind | add it to the list, then test |
| comparing only with the last version | small gains on a wrong shape | compare with target or clip |

## Commands (run from `<PROJECT>`)
| Command | State in the last study round |
|---|---|
| `node <skill>/scripts/turn-table.cjs [page] [yaw] [up] [down] [playwright folder]` | ran, exit 0. Fringe reports "not in this page or hidden" |
| `node tools/measure.cjs` | CRASHES (a mesh it reads is gone); use the script above |
| `node qa/dev/neckm.cjs PAGE` | ran |
| `node tools/swing.cjs PAGE` | ran |
| `node qa/dev/heads.cjs PAGE OUT outfit hair` | yaw -36..36 x pitch -14, 0, 14; not run now |
| `node qa/dev/turns.cjs PAGE OUT hair zoom vy "yaw,pitch ..." cols [nohair]` | not run now |
| `node qa/dev/neckup.cjs PAGE OUT outfits`, `node qa/dev/neck.cjs` | up views, seated; not run now |
| `node qa/dev/hslook.cjs PAGE OUT OUTFIT HAIR` | headset; not run now |

The script needs Chrome, a Playwright folder, and these names in the page: `ready`, `settle`, `BASE`, `V`, `AX`, `hw`, `DEP`, `torso`. If a name changes, adjust the script.
