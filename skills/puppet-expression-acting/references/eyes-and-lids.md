# Eyes, lids, lashes, gaze: numbers

Clip ids are YouTube ids (short forms explained in clip-timings.md). E = eye height, EW = eye width, IW = iris width. All values untested on MiraZ unless marked [code].

## 1. The B-06 eye against the page (measured in the last round)

| | B-06 | MiraZ page |
|---|---|---|
| darkest lash lightness (0-100) | 56 | 8 |
| share of very dark pixels | .12 % | 1.62 % |
| lash thickness / EW | .10 | .17 |
| outer wing / EW | .24 | .40 |
| iris width / EW | .45 | .61 |
| lights in the iris | 1 | 4 to 6 |



Proposed targets (design review, not tried yet): lash base RGB 90,45,42 and darkest 58,28,28, no violet; thickness .11 to .12; wing .26 to .30; two long outer spikes and one or two short ones; flat wine iris with one light. The light is COPIED to the other eye, not mirrored, because both eyes share one lamp.

Conflict: an earlier study called the page's thickness (12 to 17 % of width) and wing (38 %) right and only the spikes missing. B-06 is the approved face, so B-06 wins; the owner decides.

Drawing order that works: one or two big shapes first (lash mass, iris), then lights, then fine lines. More pixels alone did not improve the MiraZ eye.

A redrawn lash also needs a new pivot, new tip angles, a new tuck range, and checks at shut, half, open and wide.

## 2. Blink curves

| Phase | Everyday | Acted / slow | Source |
|---|---|---|---|
| close | .07 | .10 | 1pFJ 42.40-42.63; 7ROb 840.90-841.23; pNKJ 1.53-1.73; tts 1.52-2.18 |
| shut | .03-.07 | .30 | same |
| open | .13-.20, soft end | .25 | same |

- Total about .23 s. The Live2D SDK default is .10 / .05 / .15.
- While shut in a slow blink, the lash line sinks another 4 to 5 % IW in .10 s and the crease moves half of that (mAj3 56.97-57.07). Skip this in quick blinks.
- After opening: lid passes by 2.5 % IW, back at .45 s (mAj3 57.13-57.60).
- The two eyes may differ by .01 to .05 s (K4x8 54.80).
- After a deep head dip the eyes open last, in two stages, about .5 s (K4x8 54.7-55.5).
- Set an "open" key right before a scripted blink, or the lid starts from a half value (QMn6).
- Lights in the iris fade out before the lid covers them, at about 40 % open (yK2u).
- MiraZ [code]: opening spring w 25, 46 while blinking. An opening step placed at .65 made the lid stutter at 62 to 70 %; keep the key curve smooth there.

## 3. Springs

Notation: w in rad/s, z damping; pendulums as length / mobility / response / acceleration.

| Part | Value | Source |
|---|---|---|
| iris width after a blink | 1.28, then .92, then 1.0 within .5 s | mAj3 |
| lash tips | flat about .1 s, past vertical .25-.40, rest .9 s | O9D 10.17-11.10; use a third of the size for everyday blinks [guess] |
| lash tufts | 7-9 degrees, period .45-.55 s, z .25-.3 | clips |
| lower lashes | 5 % IW | clips |
| pendulum sets | 9.8/.8/1/.6, 6.1/.8/1/.6, 3.7/.97/1/.6 | O-zt 549; ipH 1178.5; QWx 35-43 |
| inputs of those sets | lid 50, gaze X 10, gaze Y 20 | same |
| other set | 10/.95/1/1, twice in a row | NdU |

MiraZ [code]: 11 springs per eye: iris 10.5/.36, pupil 8.6/.32, lights 8.2/.24 and 11.4/.22, tufts 14-20/.26-.30. They are driven by the lid only; clips also feed them gaze.

- Give a wink its own chain per eye (Ct7J 862.6).
- Weight of the iris jiggle by lid: 0 shut, 1 normal, 0 at widest (7n6dTH7SCxg 2510). Without it the iris shivers while shut.
- The outer lash tip is the anchor; tufts swing from the lid line (jtCa).
- Alternative to swinging: shorten the lashes to 30 % at lid .4 to .5 (NdU 2137.2). MiraZ `lashTips` keeps each hair's length instead, so do not mix both.

## 4. Gaze

| | Side | Down | Up | Source |
|---|---|---|---|---|
| travel, large iris | .10 EW | .13 EW | .08 EW | KrrH |
| travel, iris 59-69 % EW | .23-.27 EW | | | jtCa 23 |
| MiraZ | 46 units (.20 EW) | 17 units | 9 units | [code] |

- Shape of a jump: `1-exp(-t/.09)`, no overshoot (jtCa). The iris narrows at the side; MiraZ width is 1-.22 gx^2 [code].
- Upper lid follows: 13 % E down, 3.6 % up (jtCa); KrrH moves only .04 EW.
- Iris darker looking down, paler up, ±12 % (yzx 398.6-402.6).
- Lower iris light follows gaze speed (Ct7J 433.9-434.9). Lights settle .15 to .17 s after the jump (X3_Q 24.567-24.97).
- Hide big gaze jumps in a blink.
- Lid below .6: limit looking up to .3. Looking DOWN under a half lid reads haughty (pNKJ 836-849).
- The white must end .02 EW inside the inner lash tip (X3_Q 23.80; Ct7J 719.9).
- Lash shadow on the white is its own layer.
- Glances above about 20 to 25 degrees need the head.

## 5. Pupil and wide eyes
Changes of pupil shape hide in one blink. Surprise opens the lid 6 to 10 % past normal for one or two frames. Values that read well as wide on MiraZ: open 1.04-1.06, openL/R -.2, lidT -.45, iris .95. Resting `open` must stay .62; the tracker formulas depend on it.

## 6. Tracking
Blink from a camera: `eye = 1-clamp((blink-.12)/.45)`. Average left and right when they differ by less than .15, or blinks turn into winks. When the camera drives the eyes, switch off random blinks and the face queue. MediaPipe is not reliable for cheek puff and tongue-out. Example ranges (vRGM 209-449): eye in 0-.8 to out 0-1.4, smoothing 10; eye X 8; brow 10.
