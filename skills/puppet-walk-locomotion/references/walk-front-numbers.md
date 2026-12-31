# Walk from the front: all numbers

## Measured
| source | step s | up-down, total | sideways, total | hip roll | lowest when |
|---|---|---|---|---|---|
| K4x8 58.3-64.0, puppet, on the spot, tracked points | .45-.47 | .15-.20 fw | .35 fw, whole trunk | 11-12 degrees total, .10-.12 s late | furthest to a side |
| 88yT 25.6-32.9, puppet, on the spot | .87 | usual .3-.5 fw, up to .72 (6 %H) | waist .69, hip .31 of the chest | - | .15-.27 s after the foot is lowest |
| riQiDHGKpNo, drawn, 8 drawings | .50 | head .8 %H | head under .4 %H | - | - |
| XVfTMZXFI6w, drawn | .50 | 1.9 %H | head under .4 %H | - | passing |
| o80LY2umH00, drawn woman, 13 drawings | .54 | 1.8 %H | head under .4 %H | 10-11 degrees each way | contact |
| G8Veye-N0A4, filmed woman (slow motion, no real time) | - | head 2.5-3 %H | hips 2.2-2.5 %H, chest 1-1.5 | - | contact |
| Gait laboratory teaching page | - | 5 cm, twice per cycle | 6 cm, once per cycle | women 9.4 +-3.5 degrees | - |
| CMU motion capture | stride 1.0-1.6 | - | centre of mass 2.3-8.1 cm | - | - |
| Uf9jdC-l73g, Live2D curves | - | two bobs per cycle | hip curve flat on top | - | - |

fw values come from big-headed figures. MiraZ is 7.7 heads tall; keep the times, compare sizes in %H.

## K4x8 as formulas (ph runs once per two steps)
- trunk x = .175 fw * sin(ph)
- trunk y, down positive = .09 fw * -cos(2 ph)
- hem and pelvis roll +-6 degrees, .11 s after x
- hands: 1.1 times the trunk travel, .21-.23 s after it
- pocket, chin, head clip: .92-1.08 of the trunk with no delay, so the trunk is one block
- loose shirt tail 1.52 times, .075 s **before** the chest: the hips lead
- front boot 1.25-1.3 times the lifted boot
- boot falls in .13 s (58.80-58.94), stays .2 s, rises slowly in about .3 s, toe down while up

The playful preset of the script used fw = 600 units, not the measured 718 (see SKILL.md, start values).

## 88yT, the soft heavy walk
- Foot lowest first, chest lowest .23 s later. Down .67 s, up .50 s. No two dips alike.
- Trunk parts move up and down together (within .05 s). The head travels 1.2 to 1.6 times the trunk.
- Sideways, compared with the chest (.56 fw in all): waist .69 at +.04 s, hip .31 at +.125 s. Head and chest lean against each other.
- Hem 17 % wider at the bottom. Wrists go outward .07 to .27 s before the bottom.
- In the frame sheet the back boot stands about one boot height above the front boot, both close to the middle line.

## Curve shapes from Live2D lessons
- Hip sideways with a flat top: tanh(1.6 sin(ph)) / tanh(1.6). The weight rests on the leg, then changes over.
- Lift of one leg: a single hump in half a cycle, zero in the other half.
- Four key pictures: contact, down, pass, up. The free hip drops after contact. The hip draws a lying figure 8.

## Elegant walk, what the script prints
- u = place within a step, 0 at touch-down. Rise = .5 - .5 cos(2 pi w), w = u - .105 sin(pi u); this puts the top at 60 % of the step.
- pelvis x = 84 * flat-topped sine toward the standing foot, head x = a third of it
- hip roll 5.5 degrees, .11 s late; shoulders -.5 of it
- foot lift: up over 65 % of the step, then a falling parabola that lands at full speed
- hands: forward hand of the opposite side goes to the middle, .22 s late, about +-60 units [G]

## MiraZ march as it is now
`march` in `app/acts.js`: hip sideways +-84, hip tilt 2.6, chest against it 30, up-down about 122 units at one step, lowest at the change of legs, leg-lift value up to .85. The note in `qa/research/legs-weight.md` that march moves only 13 units up and down is out of date. Missing against the tables: hip roll of 5 to 6 degrees with its .11 s delay, foot size change, draw-order swap, back-leg tint, feet nearer the middle, quick landing. `march` lifts knees; a walk keeps them nearly straight, so make a new motion and do not stretch `march`.

## Marching, filmed (9wl_AiNhYP0, 3.60-6.36 s, from `<PROJECT>/study/notes/bones-upgrade.md`)
Up .60 s, down .48 s. Foot 26 %H, knee 31 %H. From the front the thigh nearly vanishes, the shin hangs at full length, the knee does not go sideways, the shoe looks longer with its toe down, the opposite arm bends.

## Not found
A slow or haughty walk, a turn while walking, a walk seen from the side, a long gown in a walk. Searching these is the next step before building one.
