# Generating a missing piece and fitting it

Consent first: artwork leaves the computer only when the owner agreed.

## Prompt rules that worked
1. **Edit the picture in place** on a flat key colour the garment does not contain: green for navy, azure, knit, school, grey; blue for the others. Asking for "transparent" moved and rescaled the hair (.59-.99).
2. Lock the outline and collar height in the first prompt: say at which pixel line it meets the picture edge.
3. Ask for one straight part alone (a tail, a sleeve) on `#00FF00`. That worked the first time.
4. Keep the same prompt frame and attach the old sheet when a set grows (hands).
5. Make two variants, choose one, 32-69 s per picture.
6. Change one property per round. Edits of edits drift: after two, go back to the original.
7. Do not ask for "halfway between A and B"; a generator does not understand it. Paint or warp.

## Fitting
1. Measure the mean colour against the master first. Typical offset: skin -10, -6, 0; hair 23, -6, -4.
2. Whole-picture edits sat within 2 px. Single pieces need a search: masked template match over scale and shift, no rotation. Feature matching (SIFT) failed with 2-9 matches.
3. If the best value lies at the edge of the search range, widen the range.
4. If the best fit removes less than 25 % of the error, or the scale is far from 1, redraw in one piece. Do not force it.
5. Take new pixels only where they differ: difference over 16 after a 5 px blur, regions over 20,000 px, grow 5 px, feather 2.2 px.
6. Bend the new outline onto the old one over several hundred rows (rows 1490-2500 for the bodice).
7. Print counts, key colours and box sizes before writing files.

## Repair by hand (S, 9CgL79fUOvk 9:13-11:19)
1. Guide shape in a loud colour on a new layer. 2. Flat base colour, clipped by it. 3. Pick colours at several places on the real edge and continue the gradient. 4. Lines on their own layer. 5. Trim and compare with the original at rest.

## Automatic layer tools
| Tool | Good for | Limit found |
|---|---|---|
| See-through | draft of 19-23 groups with hidden parts filled | left and right arm and joints not split |
| LayerMason on top of it | hand and forearm | upper arm stays on the clothes, stepped edge |
| Fill tools of the LaMa kind | small holes in plain cloth | lines get blurred |

## Build
`tools/all.sh` runs every repair in order. A script that is not in it is lost at the next full build. `parts` such as `back_x.png` are built by `tools/tails.py` from `back.png`: repair the source, not the product.
Python: `python`.

## Views
| Script in `qa/dev` | Shows |
|---|---|
| `pit.cjs PAGE OUT outfits angles` | armpit while the arm rises |
| `raise.cjs PAGE OUT "outfits" "s,e;s,e" zoom vx vy` | both arms at set shoulder and elbow angles |
| `cuff.cjs PAGE OUT zoom act@side@t,...` | all outfits at the wrist |
| `hairlay.cjs PAGE OUT hair` | each hair layer alone, seated view |
| `cheekiso.cjs PAGE OUT outfit hair side dx dy zoom vy` | pulled cheek with each hair mesh hidden in turn |
| `turns.cjs PAGE OUT hair zoom vy "yaw,pitch ..." cols nohair` | head turns without hair |
| `look.cjs PAGE OUT w h cols outfit@hair@zoom@x@y@act@t` | any mix |
