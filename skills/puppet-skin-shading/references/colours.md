# Colour tables

Sources: `<PROJECT>/qa/research/skin.md` (clip samples and mock), `tools/skin.py` and `tools/skinlib.py`, `<PROJECT>/study/notes/light-upgrade.md`. Samples from compressed video are good to about 8 levels, from B-06 to about 4.

## Tones
| Tone | Limb | Face, neck |
|---|---|---|
| base | `#fee7dd` | `#fee4d8` |
| light plane | `#fef0e9` | `#feede4` |
| half | `#fcdbcf` | `#fcd8ca` |
| first shade | `#f6cec2` | `#f6cbbd` |
| red band | `#f4c2b4` | - |
| cast | `#e6b1a2` | neck `#e6ab9a` |
| crease | `#c68573` | - |
| blood | `#fdccc0` | half strength or less |

Neckline skin shared by all outfits: RGB 252, 224, 212. Cheek of B-06: 253, 223, 208; the page had 255, 236, 231 (too light and pink). Proposal about 253, 227, 215 (G, not approved).

## Parts
| Part | Colour |
|---|---|
| knee / under the kneecap | `#fdcfc3` / `#f3bfb1` |
| shin, lit to far | `#fdeee5` to `#fbd3c5` |
| forearm, lit to far | `#fde8e0` to `#f6cec2` |
| back of hand / knuckle | `#feefe6` / `#fdd2c4` |
| finger tip, posed / resting | `#fdcfc1` / `#fbc4b6` |
| thumb pad | `#f7c5b8` |
| neck centre / light side / far side | `#feebe1` / `#fcddd0` / `#f6cabc` |
| neck shade: approved neck-a / B-06 | `#e1a69a` / `#e6ab97` |

## Recipe: leg
1. Lit edge 5 % of the width, then the light plane, 30 % wide.
2. Half tone from 60 %, first shade 73-83 %, red band 73-82 % at 60 % opacity.
3. Outer 10 %: back to half tone at 45 % (bounce).
4. Knee: blood ellipse 45 % of the width at .80; arc under the kneecap .75; side creases .55.
5. Shin: blood on the far side .45. Leg behind the other: x .98, .95, .94.
6. Toward knee and elbow ends: gradient x .98, .94, .92.

## Recipe: hand (strength of blood)
Tips .90-.95, knuckle base .7, middle joints .5, wrist .35. Palm: tips 1.0, joints .6, thumb pad .55, heel .45. Fist: knuckles .80-.85, tendons .5. Fingers use hard planes, no gradient.

## Recipe: neck
Light plane 16 % wide, centred 39 % from the left; half tone from 55 %; first shade 74-90 %. Cast shadow of the head on top, two values.

## Shade divided by lit, neck or face
| Source | R | G | B |
|---|---|---|---|
| B-06 neck (target) | .91 | .78 | .74 |
| B-06 cloth fold / inside of frill | .94 / .86 | .86 / .74 | .84 / .71 |
| B-06 hair | .85 | .73 | .69 |
| Rsyt8t_0VSQ core / half | .94 / .97 | .78 / .90 | .76 / .87 |
| VVpzrZh-UAg | .89 | .79 | .80 |
| YEkAT0TA9mE | .95 | .82 | .79 |
| -Pd2NhcEj4w | .82 | .74 | .73 |
| 693iLdVs3DY (mauve) | .83 | .73 | .78 |
| K4x8-4TtywE | .75 | .61 | .56 |
| 0h5CuCnDprs | .77 | .66 | .65 |
| bhFj7gU2gX4 (darkest style) | .65 | .58 | .56 |

A ratio is good to about .03 (B-06) or .06 (video). It is a target zone.

## Blush
| Item | Value |
|---|---|
| centre colour | target x 1.00, .88, .88 |
| place | .31-.33 fw from the middle, .16 fw below the eye centre; half strength at .16 fw radius |
| lower end / upper edge | .10 fw above the mouth / at least .05 fw below the lid unless faint |
| lines | 5-12, constant low opacity, same slant |
| nose band | above .6: 70 % of cheek strength; below: 40 % |
| link to a smile | blush = .45 + .4 x smile lids, smoothed .15 s |
| nose spot | faint, .05 fw |

fw = face width at the cheek, 718 units.

## Face shade 0 to 1
Hairline .60, .53, .58 (cold) or .84, .75, .71 (warm) to 1.0 at the nose bridge. Texture 1.4 fw wide, clipped to the face, plus 3-4 thin lines. Lean toward the viewer: veil 225, 205, 205, rising from head scale 1.05 to 1.30.
