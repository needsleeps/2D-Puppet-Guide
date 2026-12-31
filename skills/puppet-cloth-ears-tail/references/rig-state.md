# MiraZ in the last study round: how it works and what to try

Read from `app/rig.js`, `app/tail.js`; another team was repairing them, so check again.

## Now
- Ears (`headBits`): shell T .47 s z .24, tip T .29/.31 z .27, limit ±16 deg. Target = act value x 20 + low-side tilt x .42 (max 24) + look-down above 14 deg x .5. Flick every 6-14 s, 35 % double after .16 s. No input from the blink; one shared act value for both ears. A fold exists: the front layer (`catL`, `catR`) narrows by up to 70 % when the ear turns outward, the back layer (`catLb`, `catRb`) stays wide behind it.
- Tail (`TAILS`): 12 springs, root stiffer than tip (W 11.5 to 5.5, z .42 to .30), wave phase 3.1 rad from root to tip. Speed 2.1 rad/s = 3.0 s a cycle; happy +.9, tense +2.2, sad -.8. Flick every 3.5-8.5 s, changes side every 20-34 s in 3.4 s. Hidden when seated.
- Skirts (`SKR`, `cloth`): follow the hip, knees push the hem, bell opens with falling speed, wind travels across (`airAt`).
- Edges (`FLAPS`): second small spring for sleeve and hem edges.

## Test results
`ear-tail-step.cjs qa/dev/n20.html o_navy` (values beside the end value):
| Part | Head turn 30 + tilt 10 deg | Hips 90 units |
|---|---|---|
| ear, low side | end 4.2 deg; -4.5, +1.9, -.8, +.4; calm .95 s | still |
| ear, high side | end 0; 1.1 at most; calm 1.20 s | still |
| ear tips | .2 deg: as good as still | still |
| tail tip | still | -65, -143, +89, -17 units; end 77; calm 1.62 s |
| bow | +33, -11.5, +4.9; calm 1.62 s | still |
| hem | still | -84, +26, -8; calm 1.43 s |

`hem.cjs`, published page: neighbour bump 1-13 units (was up to 334). Kink 10-18 deg, but noel 25/37 and school 23-25. Navy hem answers 1.38 x at .5 Hz, 2.25 at .9 Hz, 1.07 at 1.8 Hz; goal is at most 2.0 and under 1.0.

## To try, in this order [G: none of these has been tested on MiraZ]
1. Ear tip: raise its input until a turn of 30 deg bends it 4-8 deg, .07-.10 s after the shell.
2. Separate act value for each ear, second ear .03-.10 s later.
3. Ear fold as depth: the code narrows the front layer to .3 at most and has a back layer (published page and n20). Not looked at here: render ears at act value 0, .5, 1 enlarged and compare with `stills/ear-states_DEIw_479s.jpg`.
4. Small ear jump on long blinks (above .15 s).
5. Tail answers the head: .3 s late, root 2-4 deg, no return.
6. Skirt damping A/B .28 against .45; bow .24 against .40.
7. Lower the navy hem answer at .9 Hz to 2.0 or less.
Do one at a time, then run the step test and show a 60 fps clip.
