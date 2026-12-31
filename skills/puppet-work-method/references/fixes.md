# Repairs that worked, repairs that went in circles

Source: project reports of several days of repair work (not included).
"Worked" means it passed its first check and was not reported again in that report. For moving parts it is NOT an approval by the owner.
Round counts are the counts of the report readers, some of them approximate.

## 1. Kinds of repair that worked at the first or second try

| Kind | Why it works | Cases |
|---|---|---|
| **Number or trace first, then one edit** | the cause is a value, not a taste | hair physics read `RLock` but stored `Lock`, value 0; strip beside the cheek was a 49 x 44 px piece stretched to 132 x 296; balance shift jumped -163 to 0 in one frame, spring cut 14 acts from 85-128 to 4-8 units per frame; arms were 76-81 % of human length in 12 outfits, one factor; umbrella shaft ended 438 units below the roof; outfit switch 2,504 to 276 ms after a timing table; hop ended in mid-air at 1.49 cycles |
| **Show the layer alone, or hide one part at a time** | the composite hides whose fault it is | mouth ring was a disc painted on the base; hair moved with the shirt because it was painted into the torso; crown loops, not the fringe, covered the far eye: one picture; hunter plate was painted on the sleeve; highlights that did not turn were missing in the `headMesh` list; `cheekiso.cjs`, 29 meshes hidden in turn, ended five blind rounds |
| **Approved picture as base, one property changed, limits on both sides** | the rest cannot drift | V12 between V10 and V11, only saturation; B-05 straight from the liked panel; Face-v1 from B-06 at the same angle; neck edit, two variants, accepted at the first try |
| **Same scale beside a thing that is already right** | the target is a distance, not a word | seated neck set to the chin-to-collarbone distance of the standing figure: 1 build; collar heights of all outfits in one table |
| **Whole range on one sheet** | the break point is visible at once | mouth chart 5 forms x 7 openings; fold sheet 0 to 180 degrees; `pit.cjs` 8 lifts x 8 outfits; 58 effects on one sheet |
| **Redraw the part in one piece at 1 px = 1 unit** | different drawings cannot be fitted to each other | torso of every outfit on the first import, within 3 units, after 5 failed fitting rounds; trousers and jacket as own garments |
| **One engine rule instead of many act edits** | a fault seen in many acts has one cause | `balance()` 42 acts to 9; wrist limit 121 to 42; stroke cap, landing rule; forearm not below .17: 6 bad arms to 0 |
| **Paint the hand together with the thing it holds** | contact is right by construction | mouse hand: 163 units off to about 8 after one measured correction |
| **A photo of the real object, or a cause named by the reviewer, tested at once** | saves the guess | mouse shape right in one generation; a headset kept on the ear and turned by angle stopped jumping; a wrong hand side confirmed by `palm.py` in about a minute |

## 2. Repairs that went in circles

| Subject | Rounds | Why it circled | What ended it, or state | First step it needed |
|---|---|---|---|---|
| Head turn of the old rig | 17 answers, 15 version folders, none approved | one angle corrected, another broke; far eye, jaw and forelock tuned by formula; crossfade built although double lines were predicted; judged on rendered clips while the live page played other motion; ears, bun and bow hardly turned (reader's observation) | restarted from zero | 9 angles, hair hidden, beside a drawing for each angle, with a table of how far every part moves |
| Line and paint of the first design | 10 pictures, 27 min 41 s | thickness, colour and shadow changed together; "halfway" asked of an image generator; the style picture also changed the face | V12 | measure line width, saturation and shadow edge; change one |
| Shoulders and armholes | about 27 edits, 4 to 5 designs, two publications undone, 5 more for navy | the pivot was up to 194 units off the seam and 0 to 32 % of the sleeve was hidden; tuned per outfit with fudge numbers | round cap on the seam, sleeve under the bodice | the 20-minute study that came after 13 edits; one table of pivot and hidden share for 12 outfits |
| Red coat folded elbow | about 12 | three faults on top of each other; swap angle set four times | each arm half viewed alone; new picture solid before the old one goes | raw layers, each half alone, 0 to 180 degrees sweep |
| Frilled sleeves | about 10 builds, 4 more for the seam | widths changed blind, two copies half visible together | layer order per arm state, seam value per outfit | write the layer order for hanging, level, raised, seated first |
| Hands at the desk | more than 10 nudges | the desk was 3.5 cm (156 units) too high for her elbows | desk moved once, hand painted with the mouse. Not approved in the log | table of seat, elbow, desk, eye height |
| Puffed cheek | 9 layer cuts | size chosen before looking at clips, bulge judged alone | levels per emotion, same turn key as the face | clips and a size in % of face width |
| Skin | at least 7 versions and 5 "dew" pictures | hue was changed, but the fault was a flat look without soft highlights | height field per part, sharp and soft highlights | clip crop beside our crop, list what is missing |
| Headset | about 3, about 7 | checked on one hairstyle, on its own and not with the hair around it | side lock cut as layer over the cup | 7 hairstyles x 7 yaw angles before the first edit |
| Chest physics | 2 published or built versions refused or unjudged | tuned before finished models were measured; damping .33 to .36 overshoots about 33 % | period .30/.32, damping .62, in n18, unjudged | chest minus trunk in 3 to 5 finished models |
| Neck in the first Reborn rig | 3 deliveries | held poses and thumbnails only (40 of 197 frames) | landmarks in every frame of a fast shake: head and body were computed separately | `swing.cjs` before the first report |
| Arm release | data edits (187 + 189 acts), then 4 engine versions | an engine fault was repaired in data; three agents edited the same functions, 2 of one agent's 6 repairs were used | one release state in the engine | group the cards by cause |
| Hem fitting | 5 | bust, skirt and legs were different drawings | redraw | stop when a fit removes under 25 % of the error |
| Test tab crash | over 2 h of probes | the crash was chased, the goal was the list | short lots, new browser each | lots at the second failure |

## 3. The common causes, in order of cost

1. **The wrong thing was measured.** "0 pixels differ" at rest, no background holes in 960 frames, "405 acts, 0 errors": all true, none about the fault.
2. **The study came after the building**: engine; shoulders; cheek; lashes; chest.
3. **The first instance was repaired, its siblings were not**: 1 outfit of 12, 1 hairstyle of 7, 1 side of 2, standing but not seated.
4. **A base that was already refused was widened**: 9 looks on refused hair, 12 figures before one was measured, 494 pieces with dead physics.
5. **Constants were tuned three and more times** where a pivot, a layer order or a reference was wrong.
6. **The tool lied**: `strip`, `look` and `loop` without `deform()`, `look` with new acts in old pages, old pictures opened after a crashed render.
