# Hands, arms, sleeves

## Hand side by gesture
| gesture | side to draw | seen in |
|---|---|---|
| wave, stop, high five | palm, thumb toward the head | K4x8 50.4, Rsyt 93, Ohoo 2.2-4.0, eTnj 808.4, 8neT 5.2-7.1 |
| V sign | palm; two hands at different heights, .4 fw or more apart | HFRi, w7gD, pNKJ, WQ35 |
| arms thrown up, fists | palm side of the fist | skeleton |
| laugh behind the hand, hand on chest, clasped or crossed arms, face-palm | back | IfyuiH 30-38 and 117, J0t0 797.8-798.2, eTnj 831, 8neT |
| holding a phone, cup, fan | back, fingers behind, thumb in front | several |
| hand beside the cheek | three-quarter | Pd2N 57.4 |
| hanging | thumb edge, loose fist, back outward | K4x8 60.6-61.8, OABb 2.2 |
| hand on hip | own drawing: fingers in front, thumb behind | vRGM 537-540, Sie36 457-461 |

One drawing used for all sides reads as a board (DiKC 422-424).
In the MiraZ code: palm list and back list in `app/acts.js` (FLATP, FLATB), `fistSide()` picks the finger-side fist. Its height and side thresholds are judgement, not measured. A new hand name must also go into the finger table FING and, for a fist, the wrist taper HTAP (both `rig.js`), the hand names inside `armFree()` (`items.js`), seat poses and the lists in `biocheck.py`. The camera path still returns the plain fist.

## Hand shape
- Length .64 of the head without hair, about 1.0 to 1.25 of chin to brow, .85 to 1.08 of the face width (V1, V6, V10 of the hand study). A fist is .55 of the open hand's height.
- Hands looked oddly big or changed size when they turned or opened. Every new hand picture is measured against the hanging hand of the same outfit before it is used; one general scale went from .93 to .84 [M].
- Fingers turn at the knuckle inside the palm, not at the web. The thumb web is a triangle that changes when the thumb opens.
- Rest: first two finger joints bend a little, gaps uneven, little finger partly over the ring finger. Group two fingers together.
- Curling fingers shrink onto the palm; they do not tilt as whole sticks. Remove the line at the finger root when bent.
- Fist: little, ring, middle, index about .07 s apart; closing .2 (quick) to .5 s; opening .13 to .25 s; thumb last.
- A resting wrist tips outward 10 to 20 degrees (WQ35). 45 to 60 is a doll pose (oL6K); 80 to 90 only as a joke.
- Give a hand over cloth or skin its own line or a contact shadow, or it sinks into the colour behind.
- The posed hand's ink must be as heavy as the outfit's ink, and its wrist as wide as the outfit's arm.

## Shoulder rise (skeleton model, in MiraZ units)
| arm raised | up | toward the neck |
|---|---|---|
| 40 | 40 | 4 |
| 60 | 64 | 16 |
| 100 | 116 | 52 |
| 140 | 171 | 108 |
| 160 | 203 | 144 |
| 180 | 231 | 188 |
The engine gives about 86 at 100 and 175 at 160, inward .42 of that. To try [G]: 116 and 205, inward share .1 / .45 / .7 at 40 / 100 / 160.

Wide sleeves: turn about a point on the armhole seam, one seam line, sleeve root growing with the angle. Start values, not tested (H = half shoulder width, A = sleeve width):
| angle | root up | root in | root width |
|---|---|---|---|
| 30 | .01 H | 0 | 1.05 A |
| 60 | .04 | .02 | 1.25 |
| 75 | .06 | .03 | 1.4 |
| 90 | .09 | .04 | 1.6 |
| 115 | .12 | .06 | 1.8 |
| 150 | .16 | .08 | 1.8-2.0 |

One drawing carries this range [G]: bare arm 0-155, tight sleeve 115, blazer 70-80, puff 45-60, wide 60-75, cape 60. Beyond it, use a second drawing or let the arm come out of the sleeve.

## Elbow
1. Both halves: round end, diameter = arm width, pivot in the centre, one shared circle.
2. From about 90 degrees: a bony corner outside (30 to 44 units), a crease inside half an arm wide.
3. Forearm drawing for the bent state: bring the new one in solid at 40-49 degrees, then remove the old one at 46-54, stiff by 64. A long cross-fade shows two sleeves or a hole.
4. Bare elbow width = mean of the four half widths, never the widest side (this caused a swollen elbow seen in review).
5. Elbow line in the ink colour of the outfit, a little thicker; the arm behind one step darker (#efbcaf in YEkA 4.7).
6. Cap size per sleeve in half-width units: 430 general, 205 modern dress, 225 noir. Per-outfit fudge numbers often mean the pivot is wrong; check that first.
7. Look at 0, 30, 45, 60, 80, 90, 110, 125, 135, 140, 150 degrees in every outfit, zoom 7 for the elbow alone.
8. Layer order: when the upper arm is behind the torso and the forearm in front, fade the upper arm in over the torso at 40-60 % of its length, above the joint.

## Sleeves
- Three layers for long frills. One draw order at a time with a little hysteresis. Both at once give a dark double.
- Leave the frill out of the shadow map of its own arm. Never redraw the upper sleeve over the hair.
- Raised forearm: a puffy sleeve sinks toward the elbow (navy dress 95 units; 150 was too much); tier corners fold inward.
- The cuff follows the forearm, hides the wrist, and has a dark inner ellipse. Contact shadow on the hand .03 to .05 fw.
- Per-outfit seam of the frill, share of the forearm: red .02-.10, blue .20-.26.

## Armpit
- Measure the pit point of each outfit first and make a table. Guessing took about six rounds of two large sheets.
- Piece between arm and body: depth default 0, set per outfit, ramp from 48 to 135 degrees.
- An arm does not cast shade on its own shoulder. An arm behind the back does not cast shade on the front.

## Hair and layers
- Loose hair lies over the upper arm and under the lifted forearm. Return the forearm behind the front lock as soon as the hand is below the lock.
- Test pictures must run the deform step after every simulation step, or held things look detached only in the picture.
