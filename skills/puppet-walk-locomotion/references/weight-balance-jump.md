# Weight, balance, jumps, foot lock

## 71 real foot lifts (CMU motion capture)
| moment | centre of mass to the standing foot, sideways |
|---|---|
| .57 s before lift-off (range .40-.84) | 20 cm, starts moving |
| lift-off | 8.0 cm; with its speed counted 3.5 cm |
| .3 s after | 4.9 cm |
| quiet on one leg | 2.8-3.3 cm, inner side |

"With speed" = X = x + v / 3.2 for an adult (Hof 2005): the body may leave the foot if it is moving toward it.
Standing people are off the middle by over .15 of the foot distance 44 % of the time and change side about once in 6 s. Hips and shoulders tilt opposite ways only 10 to 26 % of the time: it is a posed look, use it as one.

## Mass shares, percent, female
head 6.7, trunk 42.6, both arms 9.0, both thighs 29.6, both lower legs with feet 12.2. Add heavy props.
MiraZ `balance()` (`app/rig.js`) uses head 8.1, trunk 49.7, legs, arms 5 + 5. By reading, its factors add up to 111.9 while it divides by 100. Not run; it would show when a foot is set aside. Check before trusting its centimetres.

## Tools
```bash
cd <TOOLS>/bodytools; P=<TOOLS>/biomech/env/Scripts/python.exe
$P balance2d.py JOINTS.json      # margin in %H per frame; --selftest first
$P balance_cmu.py                # the 71 lifts again, about 35 s
$P stance_cmu.py                 # standing habits
cd <PROJECT>
node tools/body.cjs FILE.json [only=ids]   # balance, foot slide (alarm 60 units), speed, jump
PG=PAGE.html bash tools/bodyall.sh OUT.txt # acts of files a to f in batches of ten; file g (86 acts) is left out, run body.cjs on app/lib/acts-g.json too
node qa/dev/crouch.cjs PAGE.html           # jumps and marches of files a to f from the disk: sink before, air, landing
```
JOINTS.json: `{"H":7571,"fps":60,"frames":[{"head":[x,y],"neck":..,"hip":..,"Ls","Le","Lw","Lh","Lhip","Lk","La", same with R, "Lon":true,"Ron":true}]}`. Lon and Ron say which foot stands.
Read margins: positive is safe, -.5 to 0 %H look at the picture, below that wrong. It cannot see falling toward the viewer. A walk or run may be negative while the body moves toward the next foot.
In MiraZ the rule "pelvis over the standing foot, in the engine" took 42 failing acts to 9; the rest were walks, dances and falls. The rule needs a smooth start: a critically damped spring of 14 rad/s, or the hips jump.

## Weight shift seen in clips
- vRGM 537-539.7: hips 4-6 %H, knee half of it, soles still (under .3 %H), trunk 2-3 degrees.
- cfDU 56.73-57.07: free shoe out 4 %H and up 2, standing side down .6, in .33 s.
- 4MSb 37.27: in a real shift the hips move .85 of the neck; in a mere sway .35. Hips lead the neck by .1-.2 s.
- VVpz 32.4: toes spread 47 % in .7 s.
- One lively step (research clip B1): 1.54 s in all, dip 2.6 %H at .21-.25 s, 2.1 above at .45, 1 over at 1.0, rest at 1.5. For MiraZ start with a dip of 1 %.
- Filmed calm shift (KgeZMlDyIhc): 1.0 to 1.6 s, pelvis 7-10 %H, ankles within .2 %H for 19 s, knee 5-6.
- Foot change: every .4-.5 s in dance, 3-5 s in quiet talk (F1Jf 27.4-32.4). Idle standing leg: 12-25 s.
- Side step: foot in the air .27-.30 s, lift .4 of the shoe width, 5 % over the goal, chest starts .13-.15 s before.

Hip-sway dance, one side to the other in .93 s, sideways %H by height: chest -2.6, waist 5.9, hips 7.1, hem 9.4, knee 4.8, shin 2.1, feet 0. The chest goes against the hips.

## MiraZ numbers
`sassy` uses hip 124 units = 1.6 %H, 38 % of the way to the foot: reads as light rest. Try 230-300 for a proud stance, hip tilt 6-9 [G]. The knee follows 41 % in the code; raise it to 55-65 % for large shifts or the leg breaks at the knee.

## Jump
| part | real people | good puppet (SpodIHSNrew) | MiraZ in the last study |
|---|---|---|---|
| sink before | 17-31 cm (10-18 %H), .20-.32 s | 22 %H | 5.9 %H |
| push | | .15 s | |
| air | .37-.55 s | longer, slow on purpose | |
| landing sink | 15-26 cm, at .15-.23 s | 12 %H, back in .55 s | 5.6 %H |

- Air time = 2 sqrt(2h/9.81): 10 cm .29 s, 20 cm .40, 30 cm .49. Anime may hang up to 1.6 times longer.
- Small happy hop: eyes shut .13 s before, top held .10 s (A18t); head follows the body by .15-.20 s (o1bk 779).
- Skip: .75 s per hop, 20 %H. Kick: 1.1 s per side.
- Never fade a jump out. One that an act ends in mid-air plays to the landing. Feed balance back over .1 s after landing.
- Landing jolts of 31-45 in the jolt test are normal; in every other place over 8 is a fault.

## Foot lock for full-body tracking [G]
- Lock a foot: below 1 %H above the floor and slower than .12 H/s for .05 s. Unlock: above 1.8 %H or faster than .30 H/s. Hold at least .1 s, blend out in .22 s. The leg may stretch 3 %, then the hips give way.
- MediaPipe's origin is the middle of the hips. A crouch is therefore standing leg length minus (hip to lowest ankle).
- Never move the whole model sideways with its feet in view (HFRi 862). Shares: feet 0, knee .4, hip 1, chest .6.
- Tracked joints get no added wind-up or overshoot.
