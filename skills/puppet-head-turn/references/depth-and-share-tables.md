# Depth and share tables

Short forms are the first letters of folder names in `<PROJECT>/ref-library/`. S02, S08, S11, S20 are clips of an earlier study in `<PROJECT>/study/notes/youtube.md`.

## 1. Where the main table comes from
Ten showcase clips of ONE model (so agreement between them is not independent proof) and two Live2D sample models gave the first ranges. The clips below widened them.

| Part, share of nose | rYtf 463-470 (nose .37 FW) | S02 34.5, shift in FW (nose .39) | Hiyori / Akari samples |
|---|---|---|---|
| near eye | 1.0 | shift .32 | .78-.87 |
| mouth | .9 | .30 | .61-.80 |
| chin | .9 | .22 | .52-.80 |
| far eye | .65 | .19 | |
| near ear | .52 | about as chin | |
| near / far horn | .7 / -.1 | | |
| back hair | | .01 | |
| choker | 0 | | |

S02 values are shifts in face widths. As shares of its nose: near eye .82, mouth .77, chin .56, far eye .49.

Widths: far iris .53, near .97-1.0, horn span .83 (rYtf). Far eye white .49, near .92, iris spacing .77 (S02). Eye span 76 %, back ornament .1, headband near .92 and far .66 of nose (za21 24.3-25.0). Fringe near 1.15, far .6 (yeUO). Far ear width .75-.8 (UkPB). Rear loops low on the head -.2 to -.4 (H45 51.2). Bilibili lesson: far to near eye width ratio .86 at a small turn, .54-.56 at full; skull 6 % wider when turned; rim shadow .06 W on the back side only.

## 2. MiraZ in the last study round
`scripts/turn-table.cjs MiraZ.html 34 21 19`, face width measured by the script 830 units (its band runs from the irises down to y 1200, so it takes the widest row). By row in the last study round: 844 above the eyes, 830 at the irises, 747 at y 1200, 692 at 1250. Other skills use 755 just below the eyes (mouth) and 718 at the cheek; name the row when you quote a share:

| Part | Shift FW | Of nose | Width | Up 21 | Down 19 |
|---|---|---|---|---|---|
| nose | .346 | 1.00 | .88 | .140 | -.157 |
| near / far iris | .223 / .177 | .64 / .51 | 1.25 / .71 | .094 | -.114 |
| near / far white | .225 / .169 | .65 / .49 | 1.08 / .60 | .095 | -.113 |
| near / far brow | .253 / .182 | .73 / .52 | 1.09 / .53 | .108 | -.148 |
| mouth | .230 | .66 | .86 | .149 | -.124 |
| chin | .188 | .54 | 1.05 | .046 | -.068 |
| near / far cat ear (they move by themselves, runs differ) | .233 / .06 | .67 / .17 | 1.03-1.09 / .65-.69 | -.066 | -.066 |
| crown | .070 | .20 | 1.05 | -.023 | -.042 |
| bun | -.066 | -.19 | .90 | -.245 | .107 |
| back hair | -.029 | -.08 | .96 | -.167 | .055 |
| neck top | .049 | .14 | 1.08 | -.078 | .064 |

Read with care: up and down are screen heights relative to the collar. Collar slide on screen was .017 FW with a still body.
Points to look at, not proven faults: near iris 1.25 wide (clips .97-1.18), far ear .65-.69 (clip .75-.8), near eye .65 of nose (clips .75-1.0), chin at the low end.

## 3. Body share by move

| Move | Values | Source |
|---|---|---|
| turn | chest 17-30 % of nose, 2-6 frames late | an earlier round clips |
| sway, lean | collar .55-.74, chest .44-.74, waist .24-.46 | IPcb, IRdx, ImIH, J0t0, yK2u, QSe, swQn |
| whole-body sway | collar .9-1.1, lag at most .05 s | VVpz 94.83-96.70 |
| sideways, late chest | .40 with .13 s delay | Rsyt 48.1-61.9 |
| up and down together | trunk .93, lag below .03 s | YEk 59.0-61.1 |
| up and down | chest .65, no delay | Rsyt |
| pure tilt | chest 0 (1pFJ), .2 (swQn 1108.3) | |
| tilt, exception | .67 | H0x4 |
| head roll to chest roll | 10-25 % | an earlier round clips |

MiraZ [code]: body yaw = .36 x head yaw - .03 x speed; dip up to 44 units with speed.

## 4. Nod
Body takes about half: Krwh 47-57 %, OABb .5, -Ify 58 %, vRGM .45. Visible neck shrinks to a third, eye-to-chin x .89, irises counter-move, eye row bows 4 %, blush turns 5-8 degrees (tts 372). S02 looking down: crown +22 %, lower face 58 %; looking up: crown 81 %. A patch under the jaw is 0 at pitch 0 and grows upward (O-zt 542). The crown shell moves opposite to the fringe (-Ify). Ears move opposite in pitch to the face.
Deep bow: crown grows, fringe falls over the face (693i 35.9-38.5).

## 5. Tilt and lean-in
Ear travels 1.4 x the lip. Pivot low on the neck (O-zt 553.9); with a chin pivot the neck takes .6 (M6v2). Lean-in: scale 1.00-1.08 in .5 s about the neck, chest 1.02-1.03 (wzFS 957).

## 6. Keys and grids
Three keys per axis plus corners are enough in the samples. Grids: contour 2x3, eyes 3x3, nose 2x2 or 2x3, mouth 3x2, brows and ears 2x2.
Order used by one lesson: chin first, then far halves shrink, then shear. The brow bone sits further forward than the inner eye corner.

## 7. Tracking ranges
vRGM 209-449: yaw in ±20 to out ±30, smoothing 15; pitch -10..15 to ±30, 15; roll ±20 to ±30, 30. MiraZ tracking [code]: springs 30/.95, limits yaw ±26, pitch ±16, roll ±14. Limits for acts: yaw ±36, pitch -20..21.
A talking tracked head (S20, 425 s): .53 of the iris distance sideways, .37 up and down, half swing .8 s with stills of .9 s.
