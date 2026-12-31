# Shader values, tools and traps

Project: `<PROJECT>`. Code values read in the last study round; read them again before use.

## In `app/rig.js`
| Name | Value | Use |
|---|---|---|
| `SKIN` | .912, .77, .757 | cast shade on skin |
| `NECK` | .895, .715, .695 | head on neck; B-06 is lighter (.91, .78, .74) |
| `WARM` / `COOL` | .84, .71, .66 / .70, .68, .78 | hair shade; cool dyes get the cool one |
| `LEGHEM` | school 335, knit 190, body 150 | skirt shade per outfit |
| `volume()` | bust row y 2270, half distance 178, radius 235, waist row 2900, start y 2060 | soft body volume; knit .7, body .8, school .85 |

Blend of the volume: shade `DST_COLOR, ONE_MINUS_SRC_ALPHA`, light `DST_COLOR, ONE`.

## Shadow map (one small picture per frame, one channel per caster)
The receiver looks up the caster at its own pixel minus a shift. So the shade can never fall outside the figure.

| Receiver | Caster | Shift inner / outer, units | Opacity |
|---|---|---|---|
| bodice | hair | 14 / 30 | .70 / .55 |
| upper sleeve | hair | 12 / 26 | .60 / .45 |
| bodice, skirt | raised hand | 24 / 52 | .75 / .55 |
| bodice, skirt | hanging arm | 12 / 26 | .55 / .40 |
| face | hand | 12 / 26, contact 8 | .60 / .40, .25 in the eyes |
| neck, collar | head | 34 / 58 | .85 / .60 |
| legs | skirt | 26 / 60 | .70 / .50 |
| back hair | head and body | 10 / 70, outer only | .75 |

Direction .45, .90. Limit 70 units. All shifts and opacities are starting values (G).

| Receiver | Inner | Outer |
|---|---|---|
| skin | .91, .78, .74 | .97, .90, .88 |
| coloured cloth | .86, .74, .71 | .94, .86, .84 |
| white cloth (G) | .85, .80, .84 | .93, .90, .92 |
| black cloth (G) | .70, .62, .64 | .84, .80, .81 |
| hair | .85, .73, .69 | .93, .87, .84 |

Traps: a layer must not receive its own channel; draw the map before the main frame; remove the old single shadow when the map takes over, or two lines show.

## Tools, in order
Python: `python` (the plain one has no cv2, PIL or numpy).
1. `tools/skin.py`, `tools/pink.py`, `tools/seatpink.py` set tones; `tools/wristfade.py`, `tools/armline.py` after them.
2. `tools/dew.py` builds the wet highlight from a height field (4 min 42 s).
3. `qa/research/skin/skin_measure.py` prints tones; `qa/dev/skinlook.sh` draws close-ups.
4. `qa/dev/lights.cjs` all lights; `qa/dev/look.cjs PAGE OUT w h cols outfit@hair@zoom@x@y@act@t@dye@face`.

Skin mask that worked: r > b+7, g > b-26, g > .52 r, r > 168, alpha > 120, then near the bone line only.
Skin test in the light shader: 20 samples in a 34-unit disc, smoothstep .34 to .80.

## Traps met
- Raw pictures and done-list (`layers/raw10`, `done.json`): the script must refuse a layer it has already toned, or the colour is applied twice.
- Picture size is not layout size. Scale by layout width / picture width.
- Two copies of the script at once damage layers. Make sure the first is dead.
- Extra face pictures (puffed cheek, bulge) need the same tone change as the face, or the cheek changes colour when it swells.
- Unknown act names silently give idle, so a "hand on cheek" test can show an empty pose.
- Saturation gain 2.3 in the light pass was too strong, 1.95 was kept.

## Not proven
Red band under sunset and moon light; the wet highlight on all outfits; hair gloss speed (+5 units per degree of pitch, -4.5 per degree of yaw); the proposal for the cheek colour. The present skin is not final.
