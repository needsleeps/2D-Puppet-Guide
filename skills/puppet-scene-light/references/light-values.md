# Light values

`lt` = colour of lit areas, `sh` = colour of shade (multiply), `rim` = edge light colour, `ra` = its strength, `ang` = lamp direction in degrees, `front` = share of front light. C = in `app/light.js`, read in the last round. G = guess, not seen on her skin yet.

| Preset | lt | sh | rim | ra | ang | front | |
|---|---|---|---|---|---|---|---|
| soft | 1.05,1.025,1.0 | .92,.85,.86 | - | .34 | 128 | .66 | C |
| window (morning) | 1.08,1.045,.985 | .80,.77,.90 | 1,.96,.84 | .80 | 38 | .50 | C |
| leaf | 1.12,1.075,.985 | .85,.825,.86 | 1,.97,.74 | .72 | 62 | .56 | C |
| sunset | 1.15,1.01,.88 | .82,.69,.75 | 1,.66,.28 | 1.30 | 158 | .36 | C |
| ball | 1.10,1.02,.90 | .80,.72,.79 | 1,.84,.50 | .85 | 112 | .54 | C |
| moon | 1.0,1.03,1.12 | .50,.48,.74 | .70,.82,1 | 1.05 | 146 | .46 | C |
| drama | 1.07,.95,.93 | .44,.27,.36 | 1,.24,.24 | 1.30 | -48 | .40 | C |
| noon | 1.06,1.05,1.02 | .82,.82,.90 | 1,1,.95 | - | 80 | .60 | G |
| late afternoon | 1.12,1.03,.93 | .82,.74,.80 | 1,.84,.55 | - | 125 | .46 | G |
| dusk | 1.00,.96,1.04 | .62,.55,.74 | 1,.62,.66 | - | 165 | .42 | G |

## Repairs proposed per preset (G)
| Preset | Change |
|---|---|
| soft | no film; bloom only on hair and white |
| window | bars only below the collar |
| leaf | small soft patches on hair, sleeves, skirt; at most one pale spot on the cheek |
| sunset | light from behind, rim 14-22 units, arm outline still readable against the sky |
| ball | warm key, cool fill .90,.86,.96; gold and gems glint most here |
| moon | keep; the edge follows cheek and nose; face shade not under .58 |
| drama | key from low right; body shade .52,.34,.42, face .72; red rim 16 units |

Stage: rims 1,.35,.65 and .3,.8,1 at .8 each, neutral key 1.03,1,.98, so skin stays skin. Night balcony: moon behind, room light 1,.78,.52 from the door at a quarter of the strength.

## Depth (Z = distance, figure = 1), shift = cam x (1/Z - 1)
| Layer | Z | Shift at cam 1.5 % W |
|---|---|---|
| front leaf, curtain edge, bokeh | .6 | +1.0 % |
| figure, floor at her feet | 1 | 0 |
| chair, balustrade | 1.5 | -.5 % |
| wall, window frame | 2.5 | -.9 % |
| trees, city | 6 | -1.25 % |
| sky, moon | far | -1.5 % |

Floor: 0 at the feet row, -cam at the horizon, linear between. Zoom of a layer = 1 + (zoom-1)/Z. Spare picture per side about 4 %.
Today: plate shift about .96 % W at yaw 30, front dust up to 6 % W, nothing between, and the room does not follow the view zoom.

## Materials under light (mostly G)
| Material | Answer |
|---|---|
| gold | contrast x 1.25, top +.18, one moving glint of 12-20 units per ornament, tied to yaw and chest |
| gem | outline fixed, pattern inside warps like a sphere, highlight stands still (S, yiIRGzTthII 38-41 s) |
| velvet | light on the edges of folds +.07, matt centre |
| silk, satin | long soft shine along the fold, +.08, slides 20 units |
| leather, boots | narrow highlight +.12 on the lamp side |
| knit | no shine, softer shade |
| lace | shadow of its edge on skin at 60 %, shift 10 units |

Look at the gold mask on all outfits first: skin, cream cloth and blonde trims pass the same colour test. If it is dirty, place boxes by hand.

## Desk scene
More in `desk-and-props.md`. Desk top at elbow height. Scale 44.6-45.07 units per cm. Things on the desk need the same contact shadow as shoes.
