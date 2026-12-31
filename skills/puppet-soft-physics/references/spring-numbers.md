# Spring numbers

## MiraZ values in the last study round (`app/rig.js`, read only; another team was repairing it, so check again)
| Group | T | z | tau | Limit deg | Notes |
|---|---|---|---|---|---|
| back | 1.15 | .34 | .21 | 18 | amp 2.05, idle 12, wind 330; up-down T .55 z .38 |
| side | .85 | .30 | .12 | 22 | amp 2.3, idle 9, wind 215 |
| bow | 1.0 | .24 | .12 | 22 | |
| lock (fringe) | .56 | .40 | .035 | 14 | |
| cloth | 1.05 | .28 | .12 | 12 | amp 1.85, idle 26, wind 200; up-down T .42 z .5 |

Changes per hairstyle: hime back 1.25/.36; braid side .95/.42; updo side .62/.28; bob .5/.5; wave back 1.1/.31; twin side 1.1/.25, tau .16.
Loose edges (`FLAPS`): T .34-.54; neck bow tails .8-.85, z .24-.25; sleeve edge z .30; skirt edge z .25 with three columns at T x .93, 1, 1.09.
Chest (`chestGo`): main T .30/.32 z .62; acceleration gain .20 sideways, .38 up-down; spring stiffens from 22 units sideways, 46 down, 66 up (no hard stop); second mass T .30 z .38; direct part .28 x (height - slow average), soft cap 42 (tanh); turn slide 125 units with no delay.

## What a setting does (root moves 100 in .4 s, `springfit.py sim`)
| T / z / tau | Peaks beside the root | Calm |
|---|---|---|
| 1.15 / .34 / .21 | -96, +28, -9 | 1.9 s |
| .85 / .30 / .12 | -82, +30, -11 | 1.7 s |
| 1.05 / .28 / .12 | -86, +35, -14, +6 | 2.1 s |
| .93 / .76 / 0 (Live2D sample skirt) | -64, +2 | .7 s |
| 1.0 / .20 / 0 | -57, +45, -24, +12 | 2.9 s |
| .45 / .33 / 0 (old chest) | -28, +15, -5 | 1.0 s |
| .30 / .62 / 0 (new chest) | -23, +2 | .55 s |

## Live2D pendulum: length / shaking / acceleration (reaction 1 unless noted)
| Setting | What was seen (WQ35 table) |
|---|---|
| 5 / .95 / 1.5 | nervous, cycle .45 s |
| 10 / .95 / 1.5 | +12, -3 |
| 15 / .95 / 1.5 | +37, -10, +2; cycle .9 s; quiet .7 s after the stop; z about .40 |
| 29.4 | one slow overshoot |
| shaking 1.0 / .5 | swings for 2.4 s / dead |
| acceleration 10 / .2 | dead / sticky |

Recipe from the same clip: fringe .7-.9 s, short tufts .45-.5 s, long back hair 1.2-1.4 s.
Animal ear lesson (DEIw 264-271 s): three segments, length 9.8 / 6.1 / 4.1, shaking .8, acceleration 1.0; input from eye opening, brow and head together.
Dog ear sample: 5.5 / .95 / .9, reaction 1.5: about .38 s, z .22. Skirt sample 10 / .9 / .6 / 1.5: .93 s, z .76. Robe z .5. Coat 1.7 s, z .45.

## Two-stage settle (from clip rCNV-lfYwuk)
Large swings lose about 30 % per half, small ones 65 %. One z cannot do both:
`amp = hypot(x, v*.70/(2*pi)); k = smoothstep(amp/A); T = lerp(.44,.70,k); z = lerp(.30,.09,k)`; A = size of a large swing.
Not used in MiraZ yet. Test it on one pendant first.

## Critically damped step (camera, gaze, posture; no return)
`e=exp(-w*dt); x=s-target; k=v+w*x; s=target+(x+k*dt)*e; v=(v-w*k*dt)*e`
Exact for any dt, so it does not depend on the frame rate.

## Real hair
A wave runs down real hair at about 8,500 units/s (190 cm/s) in MiraZ scale. Floor-length hair swings in about 1.46 s in the rig. Pendulum formula: 25 cm .84 s, 46 cm 1.13 s, 97 cm 1.65 s.
