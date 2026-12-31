> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Light, colour and shadow: study and upgrade plan

Date: 2026-12-28. Reader: whoever changes `work/light/app/light.js` and `rig.js` (render, draw, main fragment shader). No code was changed for this note. Page text was treated as data.

Labels: MEASURED = read from pixels. SEEN = looked at, not measured. SHOWN = a lesson demonstrates or writes it. GUESS = my inference; tune by eye.

## 0. Short answer

1. The biggest loss is occlusion. In "none" the hair lies on the clothes like a sticker, raised hands leave no shade on face or chest, and the feet stand on nothing.
2. Build one low-resolution **caster map** per frame (four channels) and let every receiving part sample it in the main shader. This clips by itself to the pixels of the receiver, so nothing can fall on the page background.
3. Shadow strength must stay near B-06: multiply by about (.91,.78,.74) on skin, (.94,.86,.84) then (.86,.74,.71) on cloth. The present neck shade is already darker and more mauve than B-06, so it goes lighter, not darker.
4. The seven lights are mostly weaker than "none": they wash out black lines, and the leaf light puts grey patches on the face.
5. Drawing takes only 2 to 3 ms and moving the meshes about 19 ms per frame on the test machine, so there is room.

## 1. What was watched

Chrome, own tab, paused and seeked by script, contact sheets on a canvas over the page, larger crops of chosen moments. Nothing downloaded. Sound was not listened to; lesson content comes from pictures and burnt-in captions. Sheet of 20 = 20 stills spread over the whole clip, **not** continuous viewing.

### Finished models
| Id | What | Looked at |
|---|---|---|
| bhFj7gU2gX4 | gothic witch, black hair, gold roses, leather (Chinese showcase) | sheet 20; crops 31.7, 32.0, 38.5, 84.6 s; colours |
| 09UC_NanEks | Mimisha 2.0, metal, leather, fur, painted ground | sheet 20; crops 14.9, 66.5, 78, 94.8 s; colours |
| hqy15SKgJG0 | Akane Lize, long straight hair | sheet 20; crop 23.6 s; colours |
| a5aD5xyIlZA | white-haired rabbit girl (Chinese showcase) | sheet 20; crops 19.7, 22.4 s; colours |
| sPFmSPTvwTI | girl in clear raincoat, dark and light scenes (Chinese showcase) | sheet 20 |
| 78OeU90KI9o | Claire, a model that can jump | sheet 20 |
| Om__xqm6h6Q | full body, fur, leather, braid | sheet 10 |

EUu-0USLnTs (flat cartoon style) was opened and not used.

### Lessons
| Id | Topic | Looked at |
|---|---|---|
| EJBKJwx8RU8 | Live2D hair shadow, 1:44 | sheet 20; crops 60, 88-102 s; colours |
| Vo5jSBqK0fY | Live2D hair gloss with angle Y and physics (Japanese) | sheet 20; crops 5.7, 46-56 s; brightness profiles |
| 4rtNFJ8tCYk | Live2D contour shadow for a turned face (Japanese) | sheet 20 |
| w8Kq3YtFfsY | animator: simple rules for neck shadow (Japanese) | sheet 20 |
| GuBgJAjWynk | how to paint shadow, colour choice (Japanese) | sheet 20 |
| RYaWu2zgEBI | professional: good and bad shadow (Japanese) | sheet 20; crops 237-298 s |
| BUQKJxOsGwY | where to blur and where never to blur (Japanese) | sheet 20 |
| S_83F7_dTFo | six ways to make hair shine (Japanese) | sheet 20 and 6 larger |
| 9cuMiOJf9NE | painting an eye (Japanese) | sheet 20 |
| Oav3eEdj608 | metal and gems (Japanese) | sheet 20 |
| HeRQSykf7Ow | three light mistakes (Chinese) | sheet 20, only "one main light" used |

Not found: a lesson on velvet, silk, lace or knit. Values for those are GUESS.

## 2. What was measured

Colour values are medians of 5x5 pixels, about +/-4 per channel in B-06 and +/-8 in compressed video. A ratio is good to about +/-.03 (B-06) or +/-.06 (video). One point per place. The two places also differ a little in local colour, so a ratio is a target zone, not a law.

### 2.1 Shadow colour, shadow divided by lit
| Source | Place | R | G | B |
|---|---|---|---|---|
| **B-06** | deep neck shade / lit neck | .91 | .78 | .74 |
| **B-06** | fold wedge / lit cloth | .94 | .86 | .84 |
| **B-06** | inside of frill / lit cloth | .86 | .74 | .71 |
| **B-06** | hair deep / hair lit | .85 | .73 | .69 |
| a5aD 19.7 s | neck / face | .95 | .80 | .81 |
| Lize 23.6 s | neck / face | .88 | .64 | .65 |
| Mimisha 78 s | neck / face | .83 | .71 | .74 |
| bhFj 31.7 s | neck / face (darkest style) | .65 | .58 | .56 |
| **MiraZ now** | neck shade / face | .82 | .69 | .71 |

- In every source red falls least, so skin shade is warmer, not greyer.
- B-06 cloth and neck shade have **two values and firm edges**. It is not one soft blur.

### 2.2 Size of hair shadow on the face
- EJBK, 94 s: the visible sliver beside a lock is about 3.5 px on a face about 430 px wide = **0.8 % of face width** (+/-.3). At 101.7 s under the large front lock about 1 %. Edge crisp, tint rose.
- MiraZ now: shift 20 units down = 2.6 % of face width (784 units), up to 30 sideways when turned. Its place is right, its tint is a little cold.
- Method SHOWN: a copy of the face in multiply colour, clipped by copies of the hair meshes. MiraZ already does the same with a stencil.

### 2.3 Hair gloss
- Vo5, chart at 8 s, brightness down one column of the fringe: the **upper side is a slow ramp** of about 56 px, plateau about 42 px, **lower side drops within 7-14 px**, on a head about 360 px wide. So ramp .16, plateau .12, lower edge .02-.04 of head width (+/-.02). Red channel 244 against 197 below the band.
- Lower edge of the band as a share of crown to fringe end: .71 on the head that looks up, .66 on the other. Only +/-.04 accurate, so the difference is **not proven by the measurement**. The direction is taken from the lesson's drawing: the lamp stays still, the head turns under it, so the band stays with the lamp and does not stick to the hair.
- The lesson then says angle Y alone feels stiff and adds physics: the gloss overshoots and settles.
- **B-06** gloss: small jagged flecks, brightest 253,230,211 on hair 252,211,182. That fills about 42 % of the distance to white in G and B. Total height about .13 of face width (+/-.03).
- S_83 SHOWN: faint wide shine first, small bright pieces inside it; a strong highlight everywhere makes the picture greasy; darker base and lighter outer edge help.

### 2.4 Eyes
- **B-06** iris: upper part / lower part = .50,.48,.50. White near the lashes 242,200,182, clearly shaded.
- EJBK 101.7 s: upper iris 12,15,10 (pupil or lid zone), lower 216,138,164. White under the lid 210,203,221.
- MiraZ now: iris 208,81,97 in the middle and 237,118,126 low, ratio .88,.69,.77. White 246,238,243 and 185,164,173 beside the lash. So the step from dark to light is about half as strong as in B-06.
- 9cuM SHOWN order: dark upper half, bright lower crescent, fine rays, coloured reflection, small hard white light last.

### 2.5 Floor
- RYaW 237-298 s: a stone above the ground gets a flat ellipse: width .91 of the object, height .10 of its own width (+/-.02), separated from the object. That gap alone tells the height.
- Mimisha 14.9 s: painted ground 185,199,191, near the boot 101,115,121 = .55-.63. Darkest at the sole, fades over about two boot widths.
- 78Oe jumps with no ground shadow at all. Model showcases often have no floor, so this is a chance to look better than usual, not a rule copied from them.

### 2.6 Where edges are soft or firm (BUQK, RYaW, w8Kq) SHOWN
- Firm: between two objects, at a contact, in narrow places. Soft: inside one rounded form.
- Big shadow shapes first, small ones later. Tie all shadows together with one colour idea.
- Neck shadow is a sign, not a simulation: a clean shape that follows the jaw.
- Metal: high contrast, highlight gathered at corners and tips, a reflected light even on the dark side.

### 2.7 Honest warning from the finished models
SEEN: many good models draw **very little** hair shadow on clothes (Mimisha 94.8 s: braids over a dark top have almost none; bhFj: a thin line on the shoulder). They look deep because the hair behind the neck is much darker than the hair in front. Do both: a restrained cast shadow, and a darker back layer.

## 3. MiraZ today

Pictures in `<PROJECT>/work/light/qa/`: now_full, now_bust, now_hands, now_eye, now_gloss, now_feet, now_feet2, now_lights, now_lights_face, b06_zoom. All 12 outfits, 6 of 7 hairstyles (s_braid not viewed), no dyes, all 8 lights on the `body` outfit only.

Tool traps, please know them:
- `look.cjs` keeps `expr.yaw` from the picture before. now_gloss picture 2 is turned although yaw 0 was wanted. Give small `yaw` such as .01 in every item, or one front view first.
- Unknown act names silently give idle: "think", "heart" and "cross" do not exist. Pictures 2, 3 and 4 of now_hands are therefore idle poses.
- `prof.cjs` always opens the main page.

What is seen in "none":
- Good already: lock shadow on the forehead, chin shadow on the neck, small arm shadow on the skirt when the arm hangs, painted folds in every outfit.
- Long hair on white blouse, velvet, jacket, knit: no shadow at all. Worst on white (navy, grey, body).
- Hands: school laugh, noir crossed arms, grey hand on cheek: no shadow on face, hair, chest or the other arm. The code draws an arm shadow only for `frontNow` 0 and only on the skirt and torso.
- Back hair has the same lightness as front hair, so head, neck and shoulders do not separate.
- Gloss is painted and fixed. It is hardly brighter than the hair.
- No floor. She floats at full body, also in the jump.
- Velvet, silk, leather, wool all answer light alike. Gold does not glint.
- Neck shade is one flat rectangle with a mauve tint. The B-06 one has two shapes.

What is seen in the lights (2nd / 50th / 98th percentile of face brightness):
| Light | Face | Judgement |
|---|---|---|
| none | 50/224/235 | clearest lines |
| soft | 91/208/217 | a milk film; dull, no light direction |
| window | 85/205/218 | lilac and yellow patches, skin looks sick |
| leaf | 58/173/212 | hard grey camouflage over an eye and the nose; worst face |
| sunset | 75/186/201 | left arm and hair melt into the sky; straight vertical split on the face |
| ball | 92/196/207 | one tan film, no sparkle |
| moon | 55/174/231 | best one; edge on the face is a straight band |
| drama | 60/186/203 | pink film, not dramatic; red edge light almost invisible |

Causes in `light.js`: `haze` is mixed into the figure (`ha*(.35+.65*...)`), `soft` lifts black by .012 and screens, and the light normal comes from the blurred **outer** alpha only, so the inside of the figure gets a flat left to right ramp.

Speed, page alone, readPixels after each frame, median of 60, other jobs were running, p90 up to twice the median:
| Size | Light | render | step + deform | draw calls |
|---|---|---|---|---|
| 900x900 bust | none / window | 2.2 / 2.9 ms | 19.8 / 19.2 ms | 83 |
| 1920x1080 bust | none / window | 1.8 / 3.1 ms | 19.4 / 18.4 ms | 83 |

The +25 % limit is therefore about 5 ms for the whole frame. Aim for **at most +2 ms**, because the deform time may become smaller later. Measure the old and new page in turns in one browser session.

## 4. Rules chosen

1. One main lamp in "none": high, a little to the viewer's left, in front. Shadows go right and down. Direction (.45,.90). The head turn changes the shift, never the lamp.
2. Shift grows with the gap between the layers: touching 8-14 units, hair on chest 22-34, raised hand in front of the chest 40-60. Never above 70 units (1.6 cm).
3. Two values: an inner firm shape and a wider pale one. No single large blur.
4. Always multiply, never mix toward a fixed grey. Red falls least on skin and warm cloth.
5. Eyes, brows and mouth never get a cast shadow darker than .92.
6. A shadow is a property of the receiver, computed inside the receiver's own pixels.
7. All of it works in "none" at full strength. Lights only turn the lamp and tint it.

Shade colours at strength 1:
| Receiver | Inner | Outer |
|---|---|---|
| skin | .91,.78,.74 | .97,.90,.88 |
| warm or coloured cloth | .86,.74,.71 | .94,.86,.84 |
| white neutral cloth | .85,.80,.84 (GUESS, from the painted lavender folds) | .93,.90,.92 |
| very dark cloth, black, velvet | .70,.62,.64 (GUESS, otherwise invisible) | .84,.80,.81 |
| hair | .85,.73,.69 | .93,.87,.84 |

## 5. Upgrades in order of visible gain

### U1. Caster map, then shadows on everything
**How.** New block, say `SHD`, beside `FX`. At the start of `render()`, after `VW` is known, draw silhouettes into one RGBA8 target of half canvas size. Use the present `draw(n,{shadow:1,tint})` with mode 1, tint white, and `gl.colorMask` to choose one channel:
- R: hair in front of the body = `side` or `ST.side`, `ST.locks`, `ST.root`, `crown`
- G: arms and hands with `frontNow>=0`
- B: head = `face` and both `bulge*_f`
- A: torso and skirt, for shadow on legs and back hair

Alpha blend works per channel. No stencil and no antialias needed. Then `gl.generateMipmap`, or one small blur into a quarter-size copy.

Main shader gets `sampler2D sh; uniform vec4 shW (weight of each channel), shO (inner xy, outer xy in uv); uniform vec3 shIn, shOut; uniform float shOn`. Sample at `gl_FragCoord.xy/size - shift`. Inner: level 0, edge smoothstep .35-.65. Outer: level 2 to 3, smoothstep .10-.90. Multiply colour before `al`. `draw()` sets weights from a small table; everything not in the table has weight 0.

Two traps: a layer must not receive its own channel, and the map must be drawn **before** the main frame because the default framebuffer is multisampled. Bind the map to texture unit 1 and restore unit 0. In a light, `FX.begin()` must come after the map.

**Receivers and targets** (shift in units, inner / outer; opacity)
| Receiver | From | Shift | Opacity |
|---|---|---|---|
| bodice, blouse, shawl | hair R | 14 / 30 | .70 / .55 |
| upper sleeve, front 0 | hair R | 12 / 26 | .60 / .45 |
| bodice, skirt | arms G, front | 24 / 52 | .75 / .55 |
| bodice, skirt | arms G, hanging | 12 / 26 | .55 / .40 |
| face | hand G | 12 / 26 | .60 / .40, fade to .25 inside the eye discs |
| front hair, side hair | hand G | 14 / 30 | .60 / .40 |
| neck, collar, bare shoulder | head B | 34 / 58 | .85 / .60 |
| neck, bare shoulder, collar | hair R | 12 / 26 | .60 / .40 |
| legs, stockings | skirt A | 26 / 60 | .70 / .50 |
| back hair | A and B | 10 / 70 | outer only, .75 |

- Forehead: keep the present shift. Move it to the map only if it looks the same or better; do not run both (double line).
- Remove the old arm shadow in `drawClothes()` and the face-on-neck draw when the map takes over.
- Two crossed arms: the arm drawn last cannot shade the first through one channel. Put L in G, and R in A with the torso test left out, or accept it in the first round and say so.
- Channel A is also under the hem itself. Legs only show below the hem, so that is safe; back hair must use the outer value only.
- Shift scales with `S`, so it is the same drawing at every zoom. Limit the outer blur to 12 pixels at face zoom.

**Done when**: at bust zoom each front lock on the white blouse has a thin firm shade on the right and a pale wider one; a waving hand carries its shade along; swinging hair moves the shade with it; pixels outside the figure are bit-equal with the shadow on and off.
**Cost**: about 25-30 draws more, small target. GUESS +.5 to 1.2 ms.

### U2. Floor contact shadow
**How.** Analytic, no texture. First thing in "none": one quad on the canvas, premultiplied, colour (.27,.15,.17). In a light do **not** draw it into `F.S`, or it gets rim light and haze: give the same numbers to the `lit` program and multiply `far` before the figure is laid over it.
Feet: take x from `legW(ankle)` each frame, y fixed at 8110, plus lift from `P.qL/qR*300` and `P.jy`.
| Part | Half width | Half height | Opacity |
|---|---|---|---|
| under each sole | 145 | 15 | .42 |
| around both feet | hem or stance width x .46, at most 640 | 10 % of it | .17 |
| gown reaching the floor | hem x .46 | 55 | .26 |

Jump of height h: opacity divided by (1+h/160), size times (1+h/900), place unchanged. A lifted foot loses its own core only. Centre moves 30 units right of the feet (lamp from the left). `P.hx` moves only the wide part, by .5.
Soles differ by outfit and shoes are drawn at two heights in some outfits. Check all 12; use a per-outfit y if the gap is over 12 units.
**Done when**: no strip of light between sole and shade in idle, and a clear gap in `jump_fists`. The page itself may be darkened here and nowhere else.
**Cost**: one draw.

### U3. Separate front and back
- Back hair (`back`, `ST.back`): multiply (.93,.86,.83) in general and up to (.80,.68,.64) behind neck and shoulders, from U1 channel B and A. Fade to 1 toward the free lower ends and the outer edge.
- Hair behind the ears and under the front section: the same at half strength.
- Must also work with dyes: apply after the dye step. For silver use (.86,.86,.92).
**Cost**: none.

### U4. Neck shade like B-06
Target .91,.78,.74 against skin, now .82,.69,.71. Shape: jaw curve, inner firm part to about 34 units under the chin, pale part to 58. Looking up: 24 and 44. Looking down: 48 and 80. Fade out before the collar on tall necks. Bare-neck outfits (mint, knit, azure) must also get it on the collar bones at a third of the strength.

### U5. Moving hair gloss
**How.** In the main shader, for hair layers only. The rest position comes from `u` exactly as `capR` does it: `r = rect.xy + u*rect.zw`. For styles use the layer rectangle.
- Band centre for the front section: rest y = 700 + 60*((x-AX)/392)^2, moved by **+5 units per degree of pitch** (up = toward the fringe) and across by **-4.5 units per degree of yaw**. Limits +/-90 and +/-130. Physics: spring at 9 rad/s, damping .45, so it goes about 15-20 % too far and settles within about .5 s. These speeds are GUESS.
- Profile: soft upper ramp 110 units, plateau 60, firm lower edge 18. Narrower than Vo5 because B-06 uses flecks.
- Break it into strands: shift the edge by 90 x (luma - luma at mip level 4), and remove it where the painted line or shade is dark (luma under .60 of its surrounding).
- Strength: screen, `c += (1-c)*g*k` with k = .40 on flecks, .10 on the wide pale part. Cream (1,.96,.90) for blonde; the lightest dye colour mixed half with white for dyes; k .28 for black and wine.
- The painted gloss stays at rest under it. Reduce it by half in the same band first, otherwise two bands are seen when she turns.
- Lower waves: a weak second shine (.08) on the lit side of each large curl only if the first one looks right.
**Done when**: seven frames from yaw -26 to 26 show the band crossing the hair without jumps, also in rose, wine, black and silver.

### U6. Eyes with depth
- Iris: multiply top to middle from .55 to 1, ending at 55 % of iris height. Target ratio upper / lower about .55 (B-06 .49, now .69-.88).
- Lower crescent: screen (1,.62,.58) x .22, in the lower third, moved opposite to gaze by 20 %.
- White: upper third x (.82,.76,.82), soft lower edge. Bright only in the lower part, 246,238,240.
- The lash shadow follows the lid: 11 units at normal opening, 7 when nearly shut, 15 when wide.
- Main catchlight: hard, fixed to the lamp side in both eyes. A second small one low on the other side at 45 %. The lag from `fx.eye` exists; keep it.
- Do not touch lid shape, pupil or colour. The cold look comes from them.
- Symbol eyes and the special irises in `FACE.e` stay as they are; test star, heart, dull and wet.
**How**: rest y inside the iris rectangle, same trick as U5, chosen by a `mat` number in `draw()`.

### U7. Better lights
General: stop adding `haze` on the figure (at most .04), black lift 0, `soft` at most .15 on the figure and never on lines darker than luma .25. Take the light inside the figure from U1 occlusion and a blurred luminance normal (difference of mip 3 samples), not from the outer silhouette alone. Skin gets a warm thin edge between light and shade: at K .35-.6 multiply (1.02,.95,.92), about 10-14 units wide. Around the face disc keep K at least .55 and patch contrast at most 25 %.

Contrast target for all: face p2 at most 60, p98 at least 225 (moon and drama 215).
| Light | Change |
|---|---|
| soft | lamp upper left, lt 1.04,1.02,1.0, sh .90,.82,.83, no film; pale bloom only on hair and white |
| window | sh .84,.80,.92; bars only below the collar; warm edge on hair and shoulder |
| leaf | sh .82,.80,.80; patches soft-edged, smaller, on hair, sleeves and skirt; at most one pale spot on the cheek |
| sunset | light from behind: orange rim 14-22 units, front only .92,.80,.82; arm contour must stay readable against the sky; no straight split |
| ball | warm key and cool fill .90,.86,.96; gold and gems glint here most |
| moon | keep; the edge follows cheek and nose, not a band; shade not below .58 on the face |
| drama | key from below right, sh .52,.34,.42 on the body, .72 on the face; red rim .9 wide 16 units; dark edges of the figure melt a little |

Rim: only where the outer edge faces the lamp, never a line around the whole figure. The present `wrap` puts background colour round the full outline; reduce it by half at bust zoom.

### U8. Materials
From layer, outfit and colour. Only body, arm and bow meshes, never hair or skin.
| Material | How to find it | Answer |
|---|---|---|
| gold, brass | hue 28-50 deg, saturation over .38, luma .35-.9, small local area, not outfit knit or body cloth | contrast x1.25 round mid, top +.18, one moving glint per ornament, width 12-20 units, tied to yaw and chest turn |
| gems | brooch places listed by hand: rofan, noir, azure, grey, mint | bright spot low right, dark upper left, small star only in ball |
| velvet (rofan, noir) | outfit table and dark red | light on the **edges** of folds +.07, matt centre, no white spot |
| silk, satin (azure, mint, ribbons) | table | long soft shine along painted light folds +.08, slides 20 units with chest turn |
| leather, boots (hunter, noir, modern shoes) | table, dark, low saturation | narrow highlight +.12 on the lamp side |
| knit, wool (knit, school vest, noel fur) | table | no shine; softer, lighter shade x1.05 |
| lace | alpha and dark brown in rofan | shadow of the edge on skin at 60 %, shift 10 |

The colour test for gold must be viewed as a mask first, on all 12 outfits: blonde-coloured trims, skin and cream cloth lie close to it. If the mask is dirty, use boxes by hand.

### U9. Cuffs, fingers and warm light back
- Sleeve on hand: hands are drawn before the sleeve. Shade by distance from the cuff line: inner 26, outer 60 units, skin colours, from the wrist point and forearm direction already computed in `deformBody()`.
- Hand touching face or cloth: inner shift falls to 8 units at contact.
- Bounce: underside of chin and jaw +.03 warm on light clothes, lower skirt +.02 of the floor colour. Very small.

## 6. Order of work and checks

1. U1 with U2, U3, U4 together. This gives most of the visible gain. Look before going on.
2. U5 and U6. 3. U7. 4. U8 and U9.

Check pictures: 12 outfits x bust and full; 7 hairstyles on white (`o_navy`) and dark (`o_rofan`); yaw -26, 0, 26 with pitch +/-14; acts wave, laugh, cross_arms_tap, cheek_heart, jump_fists, hop_side, spin_skirt, curtsy; dyes silver, black, rose, wine. Each beside the present page at the same moment.
- Outside test: difference of shadow on and off must be 0 where the old figure alpha is 0, except the floor ellipse.
- Alpha of the canvas must not change inside the figure.
- Motion test: film hair swing and fast head turns; look for crawling edges at half-size map.
- Speed: old and new page alternately, five rounds, 900x900 and 1920x1080, none and one light; report medians.
- Stop signs: grey dirt on white cloth, black outline doubled, shade over the iris, skin going violet, plastic hair.

## 7. Not known

- Nothing here was tried in the engine. Costs, opacities, gloss speeds and material numbers are starting values.
- No measurement of gloss travel against head angle: the clip shows no angle value and my two positions differ less than their error.
- No measurement of catchlight lag; only its use is known from earlier notes.
- B-06 shows one angle and one light. All other lights are interpretation, and their look has to be judged by eye.
