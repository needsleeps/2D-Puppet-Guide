# Faults, commands, clip moments, lessons

## Faults found on MiraZ
| Fault | Cause or state |
|---|---|
| ring round the mouth | flat skin colour painted on the base; needs continuous skin |
| double lip line | old lips left on the base picture |
| mouth too low, mumbling | A was about .13 D before the size table |
| dark hole when nearly shut | tongue appeared late and the cavity was near black; colour is fixed [code] |
| NaN hidden by a clamp | a new parameter without a start value. Found in the last study round: `press teeth bite tOut tUp tSide` stand in `BASE` and `SPR` of `rig.js` but not in the start object `P`, so all six read NaN on `MiraZ.html` 5 s after loading, with no act played [M]. Tests that call `settle({...BASE})` hide it; `puppet-work-method/scripts/seatrun.cjs` reports it. Look whether it is repaired before judging lip press, bite or tongue |
| tongue up .70-.81 jumps | open; pass it in 2-3 frames |
| curled tongue has a notch at ±26 yaw | open |
| tongue out 1.0 touches the chin | limit .75 |
| form .4 closed is a stiff line | open |
| F hard to read | open; lengthen it by a frame [guess] |
| S to A: lower teeth fill for 1-2 frames | open |

"Open" comes from `qa/research/mouth.md`; another team repairs the page now, so check before fixing again.

The form x open chart was the most useful step: it made size faults visible at once. Judging single vowels at normal zoom did not.

## Commands (run from `<PROJECT>`; PAGE = `MiraZ.html`)
| Command | Shows |
|---|---|
| `node qa/dev/mouthchart.cjs PAGE OUT` | form x open chart |
| `node qa/dev/mouths.cjs PAGE OUT` | all mouths |
| `node qa/dev/lips.cjs PAGE OUT W H cols zoom vy cells` | cells: act, face, exp, say, turn |
| `node qa/research/mouth/test.cjs` | shapes and bad numbers of the study copy `mouth_try.js`, not of the live page; no output until it ends (95 s to over 100 s on a busy computer) |
| `node qa/dev/trace.cjs PAGE act outfit t0 t1 "expr"` | a value over time |

The commands were found by reading the scripts; not all were run while this file was written. Limits: test them by numbers as well, for example print the lowest tongue point against the chin.

## Clip moments to open
| Clip id | Time | Look at |
|---|---|---|
| -9Vj6efM9BU | 70 s | the 3 x 4 chart |
| F1Jf_8cRzak | 17 s | warm cavity, tongue mass, toothy smile |
| -Pd2NhcEj4w | 59 s | smile gets narrower as it opens, slow close |
| K4x8-4TtywE | 3 s | constant width, no dark first frame |
| YEkAT0TA9mE | 31 s | colours, lip line weight, tongue lobes |
| 693iLdVs3DY | 35 s | rounded triangle between O and grin |
| 0h5CuCnDprs | 140 s | tongue leaning to the low side |
| O-ztKGn6dtE | 466 s | far half shorter, jaw slant |
| Rsyt8t_0VSQ | 32 s | lids first, swelling mouth |

No pictures are included: open the clip at that time on YouTube and study it there.

## Lessons on YouTube
AW45Pmc5gqc, pmi8ZXXTnQw, h6p8wUtFWYY, xgFvwJ4TQsg, i6LzilWUkBQ, ElXuvUO-yTQ, g068Z713qC4 (mouth), ZN3iKM5AYbU (tongue).
