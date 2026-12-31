# Pass or fail, by part

[M] used or measured on MiraZ, [C] from clips, [L] literature or skeleton data, [G] suggestion, change it when it proves wrong. One hit on "fails" makes a card; the picture decides the grade.

## Body

| Part | Fails when | Fine |
|---|---|---|
| Hand side | palm faces us where the forearm cannot turn it; a hand laid on the own body shows its palm; thumb on the wrong side [L][C] | skeleton margin under .1: judge by eye |
| Hand shape | another shape flashes for 1-6 frames on the way; fingers float beside the thing they hold [M] | change of shape during the fastest part of the way, or in its last third [C] |
| Hand turns over | more than 40 deg in one frame [G] | |
| Wrist | more than 20 deg to the thumb, 30 to the little finger, 60 fold, seen as a kink [L, `puppet-body-acting`]; `BRIEF.md` warns from 35 sideways, 65 fold [M] | near a limit for a moment in a throw |
| Elbow | bends the wrong way, sharp thorn, gap or doubled line in the sleeve, forearm shorter than .15 of its length [M: gmin] | short when it points to us |
| Shoulder | lump, hole, arm above 90 deg with a shoulder that stays down [L] | |
| Neck | chin in the collar, neck beside the head, skin gap, longer than in the rest pose by more than about 10 % [G] | |
| Feet | a planted foot slides more than 60 units [M] (seen from about 95 [L]) | small turn on the ball in a step |
| Weight | leg lifted while the trunk stays in the middle | light stylised hop |
| One plate | chest, waist and hem move by the same amount in the same frame | wide sway: neck and head together is right [C] |

## Movement

| Check | Fails when | Source |
|---|---|---|
| Jump | an arm point moves more than 60 units beyond its path in one frame; third difference above 8 | [M] |
| Stroke of an arm | under .3 s without a reason, or straight line instead of an arc | people .37-.85 s [L]; clips .30-.45 [C] |
| Order | everything starts and ends in the same frame | upper arm leads the elbow by about .05 s [L]; next action starts when the last is 50-60 % done [C] |
| Hold | meaning readable for less than .6 s (short gags .4) | [M] |
| Both arms | mirror images in the same frame | [M] |
| Letting go | hand drops in one frame, drifts, or crosses the body | [M] |
| Settle | none at all, or a third swing that anyone can see on trunk or chest | second dip about .4 of the first [C] |

## Face

| Part | Fails when |
|---|---|
| Blink | shuts slower than about .1 s or opens as fast as it shuts (clips .07 shut, .13-.20 open, up to .25; one clip, mAj3, opens in .05) [C] |
| Eyes | lash line crosses the iris, pupils aim at two points, white gap under the lid |
| Mouth | a bar, blob or smudge at normal size; lip line doubled; teeth outside the lips |
| Mood | reader without the name guesses another feeling |
| Order | face and body switch in the same frame in a big reaction (clips spread them over .1-.25 s) [C] |
| Person | no longer the face of B-06 |

## Around it

Hair, ears, tail, chain, bows, skirt, item: cut off by the frame of a layer, doubled, floating, in front of what it should be behind, missing for a frame, stands dead still while the body stops hard, or drags behind like rubber. Shadow leaves the foot. A see-through layer over the dress during a change of outfit longer than about .4 s [C].

## Not a fault

Large eyes, small mouth, long legs, strong poses, gag sizes in acts that are gags, a ring or cloud that is cut only by the crop of the sheet (reported once, refused), a fade of a few frames at the start of an effect (reported once, refused).

## Limits of the tools

- `allrun.cjs` "0 bad, 0 errors" means: it loads and holds no broken numbers. Nothing about looks. It does not play seated acts.
- `anat` samples 15 per second, `bio` 10: a fault of one frame has a chance of 25 % or less.
- MyoSim limits were too tight for 41 of 178 judged poses: a measured excess orders a look, not a repair.
- 405 acts x 12 outfits = 4,860 pairs. Say how many were seen.
