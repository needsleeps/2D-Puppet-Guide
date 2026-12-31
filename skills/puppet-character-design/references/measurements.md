# MiraZ measured, and ten improvements

Source: `<PROJECT>/qa/retro/web/design.md` (the last round). Its comparison pictures are not included.

## Hair over the torso (navy, chest to hip)
| Style | Share | Shape |
|---|---|---|
| wave | .51 | bell, no waist |
| default | .47 | bell, no waist |
| twin | .44 | waist visible between the tails |
| hime | .38 | shoulders half hidden |
| braid | .31 | shoulders and waist clear |
| bob | .13 | clear |
| updo | .02 | clearest |

Until the default hair is opened, show pale outfits with braid or updo. Side effect of fewer front locks: fewer wrong layers when an arm rises.

## Eye
| | B-06 | Page |
|---|---|---|
| darkest lash | L 56 | L 8 |
| head pixels under L 60 | .12 % | 1.62 % |
| lash thickness / eye width | .10 | .17 |
| outer wing / eye width | .24 | .40 |
| iris / eye width | .45 | .61 |
| lights per eye | 1 soft | 4-6 hard white |

B-06 is a three-quarter view and the page a front view, so the ratios are rough; colours are not affected. First pass goal: no lash pixel under L 25, share under L 60 at most .6 %.

## Accent of bow and flower
| Outfit | Colour |
|---|---|
| mint | deep green, cream flower |
| azure | dusty blue, silver |
| navy, school | navy |
| grey, modern, hunter | black or wine |
| knit | brown like the chest bows |
| noel | green |
| body, rofan, noir | red stays (red covers 14-29 % in body, rofan, noel) |

A shader colour or a second texture is enough; motion does not change.

## Edge strength (detail)
| Outfit | Head | Chest | Hip | Below |
|---|---|---|---|---|
| body | 30.6 | 22.8 | 16.3 | 10.8 |
| azure | 30.4 | 21.7 | 12.1 | 8.8 |
| mint | 30.3 | 22.1 | 9.7 | 5.8 |
| rofan | 30.9 | 31.2 | 17.4 | 16.6 |
| noir | 30.4 | 30.6 | 19.5 | 24.0 |
| navy | 30.6 | 25.6 | 16.5 | 25.3 |
| hunter | 30.9 | 25.4 | 16.6 | 19.4 |

Cures proposed: rofan without lace on every second sleeve layer; navy hem flowers with 30-40 % less contrast; noir and hunter with a third fewer buckles and trims below the hip.

## Other
- Cheek: B-06 253, 223, 208; page 255, 236, 231. Fringe almost equal.
- Body, azure, mint, knit: 72-88 % of the figure lighter than L 170, almost nothing dark.
- Hair ornament: about 3 flowers, leaves, filigree, pearls and a drop in the width of one eye. At 320 px it is a red dot. Proposal: one flower, one ring pair, one hanging drop as its own swinging part.
- Showcase oEXSSHzlnt0: hair L 210-216, cheek 245, outer ear 135, tail 123, skirt 137, shoe 57. Clear steps from light hair to dark shoes.

## Order to try, most gain for least risk
1 accent colour. 2 lash, iris, mouth colours. 3 one front lock behind the shoulder. 4 tail and ear tips. 5 resting stance. 6 motif and detail clean-up, rofan and navy first. Each on its own test page at 320 px, 900 px and face size, yaw -30, 0, 30, beside the old page.
