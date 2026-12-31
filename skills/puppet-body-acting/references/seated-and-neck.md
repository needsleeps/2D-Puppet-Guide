# Seated poses, desk, neck

## Measure first
Print six numbers from the page: shoulder, elbow, wrist, desk top, seat, hip. Then compute.
- Upper arm hangs or leans forward up to 20 degrees; elbow 90 to 120 degrees; wrist straight; desk top at elbow height.
- Typing: trunk leaning back up to 14 degrees, hip about 113, knee 90, elbow about 101; ears over the shoulders.
- Gaming: trunk 22 degrees back (relaxed) or forward (tense).
- MiraZ once had the desk 156 units (3.5 cm) too high. More than ten nudges of coordinates did not cure it. The second report about the same place means: stop and measure the whole chain.

## Foreshortening in the seated view
At 55 degrees of body turn: thigh .82, forearm .94, shoulder width .58 of the true length. `armcheck.py` and `palm.py` take only two lengths, upper arm and forearm (read the upper arm from the page, it is not in this list), with TURN 35 for the MiraZ chair view.

## Hands on things
- Paint hand and object as one picture (hand on mouse, hand on keys), then fit it by numbers to under 10 units and 1 degree. One case went from 163 units off to 7.7.
- Elbows on the table: fixed within 1 pixel while the hands rise 26 (H45S 373.6).

- Finger on the right key, key travel, mouse slide and click: `puppet-scene-light/references/desk-and-props.md`, test `node qa/dev/keytest.cjs PAGE`.

## Trunk
- The pelvis stays; the trunk bends +-3 degrees above it (za21 84.8-88.1).
- Turning from the screen to the viewer: eyes first, head for .5 s, trunk .6 s after the start, then hands, then the tilt.
- Sitting down: head falls to -40 %H and comes back to -26.5 %; .65 s down and .5 s straightening. It is a forward fold, not a lift moving down.

## Neck
- Ratio of neck (chin to collarbone) to eye-to-chin, seated MiraZ: .47 at pitch 0, .69 at pitch 24. In units at pitch -20 / -12 / 0 / 6 / 18 / 24: 148 / 166 / 210 / 235 / 309 / 356. Too long when looking up. **Those are the values before the repair.** Standing, the last round, `neckm.cjs MiraZ.html`: .51 to .50 at yaw 24 and .53 to .50 at yaw 34 from level to pitch 24 (aim .42-.55, see puppet-head-turn). Seated was not measured again.
- Seated art had a longer neck than standing art. Compare both at the same scale with the hair hidden. Tolerance about 5 % [G].
- Head lift that worked: `-6.8*4*log(1+exp((pitch-3)/4)) - 10` units. A factor 5.6 was too small.
- A lean with a kink at zero jerks the head. Use `a*log(1+exp(x/a))` in place of `max(0,x)`: the laugh act went from 12.5 to 7.1, the prank from 31.9 to 12.5.
- Both edges of the neck bend alike; width changes under 5 %; the head place is computed on top of the body. The collar then slides .087 fw in place of .187.
- A nod is half a drop of the whole upper body; the visible neck shortens to a third (Krwh).
- Sobbing: the collar moves .75 of the head (J0t0).
- Details of the head turn itself: puppet-head-turn.

## Shares of the head motion
| part | share | delay |
|---|---|---|
| chest lean from head tilt | .5 | |
| chest turn from head turn | .10-.20 | |
| chest sideways from head | .40-.45 | .13 s (Rsyt, QSeW) |
| trunk vertical | .9 | under .05 s |
| collar / pendant / lower chest | .71 / .67 / .46 | (yK2u) |

## Test gaps
- `anat.sh` does not cover the seated scene. The seated solver returns early, so confirm the wrist clamp there with `bio.cjs`, which samples seated acts.
- `SEAT.set()` resets the camera; set zoom and position after it.
- Some seated poses (slam, chin, fists up) still name the plain fist; check the side with `palm.py R 35 ...`.
- Commands: `node qa/dev/neck.cjs PAGE OUT outfit@yaw@lean` (head pitch -12, 0, 8, 14, 20), `node qa/dev/swin.cjs PAGE OUT outfit act zoom vx vy t1,t2`.
