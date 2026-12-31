# Visemes and sizes

## 1. Input values per sound (MiraZ `app/mouth.js`; made in `qa/research/mouth.md`)

| Sound | open / wide | Extra |
|---|---|---|
| A อา | .70 / .55 | form .10 |
| แอ | .55 / .64 | |
| E เอ | .40 / .24 | |
| I อี | .21 / .16 | teeth .85 |
| อือ | .16 / -.08 | teeth .55 |
| O โอ | .65 / -.44 | round |
| ออ | .67 / -.20 | round .55 |
| U อู | .30 / -.86 | |
| W ว | .15 / -.96 | |
| M B P ม บ ป พ | 0 / -.06 | press 1 |
| F ฟ | .09 / -.08 | bite 1 |
| S ส ซ | .15 / .08 | teeth 1 |
| CH ช จ | .21 / -.55 | teeth .9 |
| L N T D | vowel, at least .30 | tongue up 1 |
| TH | at least .20 | tongue out .17, up .42 |
| R | at least .30 | up .5, curl 1 |
| K NG | at least .24 | back 1 |

Resulting size in D (W / H): A .43/.28, แอ .45/.22, E .37/.16, I .36/.08, O .22/.24, ออ .27/.26, U .14/.11, W .12/.06, F .29/.04, S .33/.06, CH .20/.08. All inside the clip ranges or close. Picture: `stills/miraz-viseme-chart.jpg`.

## 2. Blend rules
- Start before the sound: .12; round sounds .15; press and bite .10; others .11.
- Hold 75 % of the sound. Release .09-.15.
- Round sounds weigh x1.6, so U and O colour their neighbours.
- Wide leads by .04, form by .02.
- Tongue sounds weigh x6, but only on tongue values.
- M B P and F are applied last and override vowels.
- Loudness: .6 quiet, 1 normal, 1.15 shout.
- Background: JALI paper, https://dgp.toronto.edu/~elf/JALISIG16.pdf

## 3. Thai text
Leading vowels (เ แ โ ไ ใ) sound after the next consonant. A consonant with no written vowel gets a short A. เ-า is O then A. Final stops (ก ด บ) close or lift briefly without a release [guess].

## 4. Sizes read from clips (W / H in D)

| Shape | Clip, time | Size |
|---|---|---|
| closed | 1bns | .26-.28 |
| closed | F1Jf / -Ify | .27/.03, .30/.04 |
| A | 1bns 5.03 | .435/.357 |
| A | F1Jf 24.88 | .36/.275 |
| A | za21 1.31 | .435/.29 |
| A soft | -Ify 63.59 | .29/.166 |
| I | 1bns 17.46; za21 2.32 | .26-.36/.06-.09 |
| U | 1bns 16.19; F1Jf 5.48 | .10-.18/.08-.12 |
| E | 1bns 14.92; za21 4.67 | .26-.37/.14-.17 |
| O | 1bns 4.51 | .28/.31 |
| O | OABb 22.94 | .22/.23 |
| toothy | 1bns 5.38; zAWm 7.19 | .38-.47/.10-.17 |
| laugh | zAWm 5.53; OABb 42.09 | .43-.51/.27-.34 |
| laugh, extreme | 0B0W 1.47 | .53/.49 |
| cat mouth | several | .40-.47/.05-.09 |
| pout | F1Jf; 1YkJ 33.47 | .15/.05 |
| tongue tip out | 1bns 36.4 | .26/.12 |
| tongue full out | zAWm 26.14, 26.51 | .29/.16-.24 |

Other units: K4x8 talk width is constant .29 FW with height 0-.22 FW; 0h5C cute smile .18 x .08 FW.
Read by hand from frames; expect about ±.02 D.

## 5. Inside the mouth

| | Value | Source |
|---|---|---|
| cavity | #813027, #8b3528, #97493a, #85231f; pale styles #bb979a, #e96671 | q_2, YEk, K4x8, Rsyt; VVpz, cfDU |
| upper teeth in talk | at most .12 H | K4x8 |
| upper teeth in a laugh | .20-.25 H, a cap following the lip peak | cfDU |
| tongue height, width | 45-60 % H, .58-.72 W | NEW9 clips |
| tongue out | .11 x .14 FW, tip at least 80 % of root width | 0h5C 140.90-144.6 |
| "bleh" | H/W .69, tongue .67 W | -Pd2 36.27 |
| small soft mouth | 16 x 10 % of the cheek width, filled by tongue | q_2 30.03-31.00 |

MiraZ colours [code]: cavity top .40,.14,.16, bottom .60,.26,.26; tongue .965,.645,.63.
Tongue draw order in one Live2D lesson: 500 root, 670 middle, 700 tip (ZN3iKM5AYbU). Small mouths need a narrower and higher tongue.
