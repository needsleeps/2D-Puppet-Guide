# Desk, keyboard, mouse and things in her hands

From the reports p05, p08, p09, p10, p12, p13 in `<PROJECT>/qa/retro/out`. None of its states was approved. Labels: M = measured, C = in the code, T = tried once and kept, G = guess. How the arm and hand must stand: `puppet-body-acting/references/seated-and-neck.md`.

## Order of work
1. **Heights first.** Table in cm: seat, elbow, desk top, eye line, monitor. Desk top = elbow height. It was 156 units (3.5 cm) too high while the hands were nudged more than 10 times (M).
2. Ask in one line for a picture of the wanted object or mascot. A photo of the real object gave the shape in one generation; the plush and mouse made before reference pictures were redone.
3. Paint the object, then cut it. A keyboard drawn by code beside painted art looked like a placeholder and was refused.
4. Look at the object alone, large, on flat ground (`qa/dev/kbshot.cjs`) before it is shown in the scene.
5. Paint the hand together with this object, remove the object, keep the skin, store the fit as numbers (place, scale, angle). Aim under 10 units and 1 degree; reached 7.7, 7.2 and .4 (M).
6. When the desk moves, move with it: monitor, keyboard, key boxes, mouse, cup, hand targets, folded-arm targets. Then look for new overlaps: the monitor hid a hand and went 190 units aside.
7. Film at 30 fps with a slow part. Stills cannot show a key press.

## What was asked for
- Keyboard and mouse with their own identity; a channel mascot on plush, mat and mouse.
- Keys that really go down under the weight of a finger; a mouse that slides and clicks; many keys and drags, not one loop.
- Held things: microphone, spoon, chopsticks that pick something up, and many more; the seat turned so that the face still shows.

## Values of the MiraZ desk
| Item | Value |
|---|---|
| view | body turned 55 degrees to the screen, camera 8 degrees from above, 45.07 units = 1 cm (C) |
| seated head | +205 units sideways, minus 2.5 units per degree of yaw (T) |
| keyboard | 45 caps, each its own piece with a sink value, empty wells in the case; column 0 lies at her right hand, so letters run in reverse (C) |
| order | mouse, then forearm and hand; caps from far to near (C) |
| typing | stroke = finger and key planned ahead; median gap .167 s (M) |
| hit error, `s_type` | middle 0, 95 % under 40.5, worst 79.4 units (M, an earlier round) |
| hit error, `s_fast` | middle .3, 95 % under 88.3, worst 128.5 units (M, an earlier round): still open |

Limit proposed: 95 % of the strokes under half a key (G). Test: `node qa/dev/keytest.cjs PAGE`.

## Things in the hand
- Draw order: palm, thing, fingers. Grip pictures have an open hole where the thing goes through (C, `app/items.js`). Units: 45 = 1 cm, 0,0 = the point in the hand.
- The thing keeps its angle to the hand. A sword once flipped 120-140 degrees between two frames; an independent judge found 35 or 36 faults in a system its builder had called working.
- A cut of a sword needs about .30 s; .22 s gave the worst jolt of all acts, 182 units (M; the new value was not measured again).
- Tie the parts of one thing to one length: an umbrella shaft ended 438 units below its roof (M).
- A dropped thing falls with 44,000 units/s2, so 1 m is about 4,490 units.
- Turning page: 330 units high looks like a spike, 185 with a light edge looks like paper (T).
- The name of an act is a promise: `trophy_lift` was shown with empty hands.
- Second hand: it waits until the thing has arrived. Look at every hand-over and at the .3 s after letting go.

## Effects (aura, sparks, smoke)
The first aura looked like loose rags in a still. Choose the form from a reference before coding, and judge the effect at its strongest moment. Build-up of an aura: `puppet-expression-acting`, "Comic signs".

## Check
- [ ] Crop of both hands in every typing, mouse and cup act, in at least a sleeved and a bare-arm outfit.
- [ ] Neck, elbow and torso in the same pictures, with the hair hidden once, beside the standing figure at the same scale.
- [ ] Finger tip to key, palm to mouse, thing to grip: numbers, not only a picture.
- [ ] `seatrun.cjs` of `puppet-work-method`; the usual act checks do not contain the seat.
