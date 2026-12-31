---
name: puppet-walk-locomotion
description: Make a 2D front-view puppet walk, march, side-step, shift its weight to one leg, sway, dance, skip, jump and land with believable balance and feet that do not slide. Holds measured walk curves for the front view (trunk, hips, arms, boots, hem), a script that prints one walk cycle as numbers, the balance rule with timing from real foot lifts, clip findings with time stamps, and foot-lock rules for full-body tracking. Use when adding or repairing a walk, step, march, standing-leg change, idle weight shift, hip sway, jump or landing, or when the puppet floats, tips over, slides its feet, bobs like a lift, or lifts a leg without moving its weight.
---

# Walk, weight and balance of a front-view puppet

Marks: [R] real people, [C] seen in a clip, [M] learned on the MiraZ rig, [G] guess, try it and look.
Units: 168 cm = 7571 units, 45 units = 1 cm. %H = share of body height, 1 %H = 76 units. fw = face width at the cheeks, 718 units on MiraZ (skin-shading; the face mesh gives 747 to 692 at that height, the last round). Floor y 8110. Feet stand at +-330 units.

- `references/walk-front-numbers.md` every measured walk, side by side, with the recipe tables.
- `references/weight-balance-jump.md` weight shift, balance tool, jump, skip, foot lock for tracking.
- `references/clips-and-stills.md` what was seen where, with clip ids and times.
- `scripts/walk_curves.py` prints one cycle of the two walks below as a table, CSV or JSON.
- Arms, hands and joint limits: puppet-body-acting. Hem and hair springs: puppet-soft-physics.

## Order of work
1. Choose the kind: on the spot, travelling, side step, weight shift. Choose the mood: elegant or playful.
2. Read the clip table, then watch one clip of that kind.
3. Print the curves: `python scripts/walk_curves.py elegant` (or `playful`).
4. Build from the ground up: feet, pelvis, legs between them, trunk, shoulders, head, arms, hem. Look at the bare legs first with the hem hidden.
5. Run the balance and foot-slide test, then look at 8 moments per cycle at zoom 1 for the body and 2 for the feet.

## Rules for the walk seen from the front
1. **A step is depth, not sideways.** The front foot is lower on the screen and larger, the back foot higher and smaller. The knee hardly moves sideways. The shin shortens and slides up behind the hem.
2. **Two bobs, one sway.** The body goes up and down once per step and sideways once per two steps. A single bob per cycle looks like a limp.
3. **Lowest point.** Elegant and real: lowest when the front foot touches down, highest about 60 % into the step [R, C]. Playful puppet: lowest at the far left and right (K4x8) [C]. Do not mix the two.
4. **Head.** Elegant: the head stays within 30 units (.4 %H) sideways; the hips sway below it [C]. Playful: the whole trunk swings as one block, 210 units side to side [C].
5. **Hips roll.** The hip on the standing side is high, the free side drops. Start with 5 to 6 degrees each way, at most 10. The roll follows the sideways move by .10 to .12 s. Shoulders tilt the other way at half the size.
6. **Feet close to the middle line.** In real and drawn walks they land almost in front of each other and the knees nearly touch. MiraZ stands with feet 14.6 cm apart; bring each foot in to about 100 to 160 units for a walk [G].
7. **Foot path.** Slow up (about .3 s), short toe-down hang, quick down (.13 s). The foot must not slow down before it lands. The heel leaves the ground first.
8. **Draw order.** The front leg lies over the back leg. Swap when both feet have the same size, never in a frame where they differ.
9. **Back leg colour.** Multiply its skin by about (.98,.95,.94): slightly pinker and darker.
10. **Arms.** They follow the trunk by .21 to .23 s, elbow nearly straight, hand seen from the thumb edge. The arm goes forward with the opposite leg: in front view the forward hand moves toward the middle and lower.
11. **Hem.** One closed line that rolls with the hips, about 17 % wider at the lowest moment. Tail and coat swing opposite or .15 to .40 s late.
12. **Not the same twice.** Vary the depth of each dip by 10 to 20 % (88yT never repeats one).
13. **Travelling:** ground and background move exactly by the travel of the planted foot. If that is not possible, walk on the spot.

## Start values
| | elegant | playful |
|---|---|---|
| cycle (two steps) | 1.05 s | .93 s |
| up and down, total | 130 units | 108 units |
| pelvis sideways | +-84 | +-105 |
| head sideways | +-28 | +-105 |
| hip roll | +-5.5 degrees | +-6 |
| front foot larger than lifted foot | 1.10 [G] | 1.27 |
| lift of the foot on screen | 4 %H [G] | 6 %H [G] |
Elegant mixes three drawn walks with a filmed one; playful is K4x8. Its sizes were worked out with a face width of 600; with 718 the clip gives 129 units up and down and +-126 sideways, so the table is about a sixth calmer than the clip. That is fine as a start because K4x8 has a large head. Neither has been tried on MiraZ. No slow, haughty walk was found in the clips; for one, try 1.25 to 1.4 s with the same sizes [G].

## Weight and balance
- **Before a foot leaves the ground the body must already be on the way.** In 71 real foot lifts the centre of mass started .57 s before (.40 to .84). It was 20 cm from the standing foot then, 8 cm at lift-off, 5 cm at .3 s after [R].
- Lifting: hips first, then the foot. Putting down: foot first, then the weight.
- On one leg and at rest the centre of mass is 3 cm (130 units) to the inner side of the standing foot.
- A pose needs three keys: A even, B weight over the foot while both feet are still down, C foot up. Without B the lift looks pulled by a string.
- Full weight on one leg: pelvis 7 to 10 %H sideways in film. Try 230 to 300 units for a proud stance; light rest 80 to 100. The knee follows 60 to 70 %. Both legs lean the same way; the loaded one is straight from ankle to hip, the free knee turns in.
- On the way over, the pelvis dips and comes up again (dip about 1 %H for MiraZ), 1.0 to 1.6 s for a calm shift.
- **Small leans never lift a foot.** Start lifting above about 45 % of the way to the foot, full at 70 % [G].
- Planted feet stay within .2 %H in film. Test alarm at 60 units.
- The engine's `balance()` corrects only after the foot is up. It prevents falling; it does not replace key B.

## Jump in short
Wind-up .20 to .32 s (sink 17 to 31 cm in real people); push; in the air follow gravity, height = 1.23 t^2 metres for t seconds of air; landing sink 15 to 26 cm, deepest .15 to .23 s after contact. Release the crouch while pushing off. Only the rest of the contact frame may compress the knees: rem = 1 - height/(speed*dt). Knee spring 21 rad/s, damping .9. The hem comes down later than the pelvis.

## Size limit
In idle, talking and bouncing keep the body sink at about .6 to .7 %H; 313 units broke the proportions. Walk, crouch and jump may be larger, because the knees bend. If the head drops and the legs do not bend, it is wrong at any size.

## Checks
- [ ] feet: planted foot moves less than 60 units, soles on the floor line, no slide while travelling
- [ ] at the touch-down frame the foot is still moving fast; nothing eases to a stop above the floor
- [ ] draw order swaps at equal foot size, no flash
- [ ] knees never point backwards or far sideways; shin shortens, no rubber leg
- [ ] first and last frame of the cycle agree in place and in speed
- [ ] every lifted foot has the weight moved before it
- [ ] hem above the floor, legs not cut off at the hem while rolling
- [ ] looked at in all skirts and trousers, whole figure in the picture, 8 moments per cycle, once at real speed
- [ ] start and stop of the walk looked at, not only the loop
