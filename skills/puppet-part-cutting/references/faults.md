# Fault table: what you see, why, what helped

From the project history (`qa/AUDIT.md`, not included), `qa/research/cutting.md` and `joining.md`. All were seen on our own layers.

## Edges and colour
| Seen | Cause | Cure |
|---|---|---|
| green or blue lace, tinted sleeve end | key colour left in holes. Test: G - max(R,B) over 12, on grey cloth over 1 | subtract the excess of that channel (`tools/spill.py`), never smear neighbours. Skip colours the garment owns: blue on azure, green on noel |
| grey fringe on thin hair | premultiplied alpha shown as straight | match canvas and shader |
| grey fringe at a wrist or sleeve | wrong colour hidden under low alpha | give those pixels the colour of the nearest solid one, leave alpha |
| white line on skin | sharpening halo | `tools/halo.py` |
| milky smear | wide area with alpha 18-225 | find it: still there after eroding by 7 px. Make it solid or remove it |
| white specks | debris in one layer | that layer on green, local mask |
| bitten rim of the bob | one fixed line colour | sample line colour per layer (`tools/bobedge.py`) |
| thin lines break into dots when small | shader read a fixed picture level | choose the level from the zoom; not a cutting fault |
| red paint in the hair behind the bow | bow colour left in the layer below | search for the accent colour in all neighbours |

## Shape
| Seen | Cause | Cure |
|---|---|---|
| double line at the shoulder | both layers carry the seam | seam on the bodice only |
| notch or bulge when the arm rises | pivot not in the centre of the sleeve head | move the pivot to the seam, redraw the head as a circle |
| step in the skirt side | layer touches the canvas side | larger canvas for that layer; `layercheck.py` reports it |
| brown band | a 49 x 44 px patch stretched to 132 x 296 px | never stretch small patches; draw at size |
| needles beside the sleeve | lace in both the arm and the stiff copy | cut it from the arm layer outside the arm |
| sleeves on the bodice when the arm rises | bodice cut from a dressed figure | redraw the bodice without sleeves (`tools/nosleeve.py`) |
| slit of skin between two frills | lower one ends at the upper hem | run it on 30 units |
| fin at the wrist | stump does not bend with the forearm | bend it, anchor the hand at the crease |
| spikes at a tiered frill, arm up | tier edges turn past each other | tuck the tier in with the angle (`tierIn` in `rig.js`) |
| fold looks broken | two guide strands meet at an angle | one guide per fold |
| ring round the mouth | flat colour disc under the mouth | paint continuous skin |
| double brow, eye halo, second chin | leftover of the first picture; cut too near the lash; chin in the body picture | clean the lower layer; leave .02 fw around lashes (G) |
| square gap on the crown | layer top cut straight | round the root, overlap .10 fw |

## Motion only
| Seen | Cause | Cure |
|---|---|---|
| grey smear at a join | cross-fade of two copies that move differently | hard seam where both move alike |
| pale band on sheer sleeve | overlap of two see-through pieces | one piece |
| hem passes through the leg | no lining, wrong order | lining behind the leg, front before it |
| layer flickers in front and behind | order changes at one angle | two limits with a gap, for example .42 and .58 |

## What cost rounds, what saved them
| Cost | Saved |
|---|---|
| shoulder: about 27 edits, 4-5 designs | measuring hidden width and pivot distance for all outfits in one table |
| sleeves: about 10 builds | writing the draw order for four arm states first |
| hunter coat: about 6 rounds | splitting lining and front |
| automatic fringe split | 8-23 hand-placed lock lines |
| cutting cuffs by colour | one drawn cut picture per cuff |
| automatic layer tool, 11 minutes without a result | stop after a fixed time; joints were not split by it anyway |
| repairing one outfit | testing every sibling at once |
