# What failed on MiraZ, commands and clip moments

## Failures and what fixed them
| Fault | Cause | Fix |
|---|---|---|
| new lashes rejected in an earlier round | drawn before looking at clips | clip eyes beside ours first |
| eyes "not grand" after a sharper redraw | more detail, same shapes | change lash mass and iris first |
| expressions switched like pictures | all targets changed in one frame | staged queue, still not applied against the arms |
| mixed eyes in a wink, ten faces | painted lid with a drawn symbol eye | openL/openR 1 with smL/smR 0..1 for both |
| haughty looked angry | strong brows and stare | calm thin brows, half lids, chin slightly up |
| haughty looked like another person | round cartoon eyes used | her own eyes, narrowed |
| double brow, ring round the mouth | old art still painted on the base | continuous skin under every movable part |
| lid stuttered at 62-70 % open | extra key at .65 | one smooth curve |
| "0 errors", yet bad pictures | the test only runs the code | look at the frames |

The queue, stage blink (.15 s), turn blink (above 26 degrees, 2.2 s cooldown) and lid-driven eye springs are in the code. Gaze-driven eye springs, triangle weight, lash sink, clip gaze limits and B-06 lash colours are not.

## Commands
Run from `<PROJECT>`. PAGE is a path below that folder: `MiraZ.html` or a build in `qa/dev`. Write pictures to a temporary folder.

| Command | Shows |
|---|---|
| `node qa/dev/lidsheet.cjs PAGE OUT.jpg` | lids by step |
| `node qa/dev/blink.cjs OUT` | one blink and a fast turn; the page is fixed inside the script (`qa/dev/n2.html`, an earlier round): change that line in a copy to test another build |
| `node qa/dev/eyes.cjs OLD NEW OUT` | two builds side by side |
| `node qa/dev/change.cjs PAGE OUT from>to,from>to` | strips of face changes |
| `node qa/dev/trace.cjs PAGE act outfit t0 t1 "expr"` | a value over time |
| `node qa/dev/look.cjs PAGE OUT w h cols outfit@hair@zoom@x@y@act@t@dye@face` | any mix in one sheet |
| `node tools/lib.cjs faces FILE.json OUT.jpg 8 only=a,b` | named faces on `MiraZ.html`; another build: `PAGE=../qa/dev/x.html` in front |
| `node qa/dev/allrun.cjs PAGE` | code errors only |

The commands were found by reading the scripts; not all were run while this file was written. A new parameter needs a unique name, start value, spring, and a place in the checker.

## Clip moments to open
| Clip id | Time | Look at |
|---|---|---|
| mAj3vd9p9Uk | 57 s | wide iris right after opening, back by .5 s |
| O9D5is1aA0U | - | lash tips pass their rest angle |
| jtCauy1zYTo | 23 s | iris at the corners, lid following down |
| KrrH8hJ93iU | 273 s | small gaze travel, clean shut line |
| pNKJZ6GbqkY | 839 s | lids .6, .2 and shut with moving gaze |
| fhq8Puvo1Ek | 215 s | lid shut in one step, head lean |
| NVsi4BVDXhI | 122 s | mouth changes just before the lids open |
| NVsi4BVDXhI | 117 s | eyes and mouth together |
| 3dzX8yKuT-Y | 32 s | mouth first, eyes later |
| 7RObp896zak | 826 s | flat brow between calm and angry |
| YEkAT0TA9mE | 41 s | bright irises under a soft shadow |

No pictures are included: open the clip at that time on YouTube and study it there.
