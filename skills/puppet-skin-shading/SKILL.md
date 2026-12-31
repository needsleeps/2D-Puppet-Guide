---
name: puppet-skin-shading
description: Colour, shade and light the skin of an anime 2D puppet (face, cheeks, neck, arms, hands, legs) and the soft volume and cast shadows of the clothed body, with tested colour values and a check order. Use when skin looks chalky, flat, dry, grey or dirty in the shade, when limbs, hands, neck and face have different tones, when a blush, neck shadow or fringe shadow looks wrong, or when a new light preset changes the skin.
---

# Anime skin

Labels: M = measured from pixels, S = seen in a clip, C = in the code, G = guess to tune by eye. Full tables: `references/colours.md`. Clip findings with times: `references/clips.md`. Shader, tools and traps: `references/shader-and-tools.md`.

## 0. Name the fault first (saves the most rounds)
Put a clip crop beside ours at the same size and answer four questions before touching a colour:
1. Is there a sharp highlight? 2. A soft highlight? 3. A shade that follows the form? 4. A warm edge between light and shade?

| Complaint | Usual cause | Do |
|---|---|---|
| chalky | limb less saturated than the face (legs 9 %, hands 13 %, face 15 % before the repair, M) | rule 1 |
| grey, dirty | shade multiplied by grey | rule 2 |
| flat, dry, "not juicy" | no form light | height field, section 4. Seven versions that only moved the hue were rejected |
| sticker, floating | no cast shadow, no darker layer behind | section 5 |
| orange line in the shade | red band too strong | rule 5 |

If two colour changes in a row do not help, the fault is form or light, not colour. Stop changing hue.

## 1. Rules
1. **One base for all parts.** Limbs `#fee7dd` beside a face of `#fee4d8`. Measure the lit tone of face, neck, arms, hands and legs; do not judge by eye. Clip skin is not darker than ours, it changes colour inside one limb (S).
2. **Light = less saturation, shade = more red.** The base is already 99.6 % bright, so light can only come from paler colour. Multipliers on the limb base: light 1, 1.04, 1.055; half .992, .948, .936; first shade .968, .892, .876; red band .962, .838, .815; cast .905, .765, .735; crease .78, .575, .52. In all ten sources measured red falls least.
3. **One lamp:** high, a little to the viewer's left, in front. Shade falls right and down. A head turn moves the shift, never the lamp.
4. **Three or four steps, not one blur.** Light plane 30 % of the width near the lit side, half tone from 55-60 %, first shade 73-83 %, outer 10 % returns to half tone (bounced light).
5. **Red band where shade begins:** within about 13 units (0.3 cm), multiply 1.012, .945, .930. The stronger 1.05, .955, .945 turned neon orange (tried). Leave its light side crisp, blur only toward the shade.
6. **Edges differ by place** (% of part width, S): cast shadow 0-1, arm 10-20, thigh 5-35, knee up to 40, fingers hard planes. Same softness everywhere looks like plastic.
7. **Blood** at finger tips, knuckles, palm heel, elbow, knee: about `#fdcfc3`; under half strength on the face. Blur 30-40 % of the patch size and fix it to the mesh.
8. **No white gloss dots on arms and legs.** White points only on nose, lower lip and eyes (S, 0 of the clips had them on limbs).
9. **Outline on skin** is wine brown, thinner on the lit side. Skin against skin gets a red-brown line.
10. **Copy differences, not colours.** Clip hex values belong to another character and to compressed video. Take shade divided by lit, then apply it to our base.

## 2. Neck, fringe, blush
- **Neck shadow has two values and a crisp slanted edge** (4-8 units). It starts at the jaw, is about 0.6 neck widths deep on one side and near 0 on the other, slides with yaw and keeps its slant when looking up. One flat rectangle is wrong. Inner part to 34 units below the chin, pale part to 58; look up 24/44, look down 48/80 (G).
- Neck colour target: shade / lit = .91, .78, .74 inner, .97, .90, .88 outer (B-06, M). The code uses `NECK=[.895,.715,.695]` (C), which is darker; go lighter, not darker.
- Draw the chin line above the neck shadow. In a turn the near side of the neck gets twice as long; it stays believable because the shadow fills that side.
- **Fringe shadow:** a crisp rose sliver 0.8-1 % of face width beside each lock (M). Overlapping multiply shadows go dark twice: use one flat colour in one group, behind lashes and brows.
- **Blush adds saturation, red stays.** Centre x 1.00, .88, .88; centres .31-.33 face widths from the middle and .16 below the eye centre. Three layers: wide wash, core, 5-12 thin lines. Above strength .6 add a band across the nose at 70 %. Smooth it over .15 s.
- Dark face (menace): multiply .60, .53, .58 at the hairline to 1.0 at the nose bridge, under eyes and hair, fade .25 s.

## 3. Order of work
1. Fault table above, then one pair of pictures: ours and the clip.
2. Work on a mock page or copies in a scratch folder. Keep untouched originals; the script must give the same picture when run twice.
3. Mask the skin per layer near the bone line. A global colour rule tints cream lace and shoes.
4. Extend the limb past its cut end before measuring distance to the edge, or the cut counts as an outline. Smooth the shade along the length, or the far edge turns lumpy.
5. Base, then light plane, half, first shade, band, blood, crease. Recipe per part in `references/colours.md`.
6. Cast shadows come from the shader, never from paint: skirt on thigh, cuff on hand, hair on chest. They must move with the thing that casts them.
7. Print counts and mean colour before and after. A mask that hits far more pixels than usual has caught cloth (75,069 px against a normal 660-2,036 in one case).
8. Add the script to `tools/all.sh`, or the next full build loses it.

## 4. When it is flat: form light
A height field per bare part (Poisson height, then square root) gives a normal. From it take one soft wide highlight and one small sharp one, colour 255, 247, 243. This came closest to the clips; it is not confirmed yet. Solve coarse to fine (1/8, 1/4, 1/2, 1): under 5 minutes, the plain solver took over 10. A picture added to the face must also enter the head mesh list, or it stays behind when she turns.

## 5. Volume and shadows of the clothed body
- Two soft meshes over the clothes, clipped to their alpha: shade by multiply, light by a multiply-type gain. Plain white or grey looks like fog on dark cloth.
- Shade the outer side of each bust half and the far waist, wide and soft. No band under the bust: it reads as a stain on white cloth. Light the upper inner bust and the hip front, weak on skirts. Seated: .2 of the strength.
- Own shade colour per outfit: warm brown for cream, blue for blue, neutral for mint. One purple for all looks dirty. White cloth shades cool grey-blue, skin shades warm.
- Skirt shade on the thigh: 40-50 % of its width, hard edge, thin redder band.
- Cast shadows have an inner firm and an outer pale shape. Shift by gap: touching 8-14 units, hair on chest 14/30, raised hand 24/52, skirt on legs 26/60, never above 70 (table in `references/shader-and-tools.md`).
- A shadow piece is as large as the thing that casts it, with spare hidden above, or a gap opens in a swing (S).
- An arm behind the back casts nothing on the front. A fading arm fades its shadow too. Eyes never get a cast shadow darker than .92.
- Back hair 25-30 % darker than front hair separates head and neck more than any cast shadow.

## 6. Strong lights
- Read the light normal of slim limbs over a wide patch, or the arm changes tone in one step where hair begins behind it.
- To lift shade on skin only, classify by colour averaged over a round patch of about 34 units, never per pixel: highlights make grey spots. Cream cloth passes the same test, so allow it only near the hands (275 units) for outfits with sleeves.
- Face brightness in every light: darkest 2 % at most 60, brightest 2 % at least 225 (moon, drama 215).

## 7. Check before calling it done
- [ ] 12 outfits, both sides, knees, finger tips, hand against cheek, neck against face, at zoom 2 or more.
- [ ] All 8 lights, including `drama` (red) and `moon`.
- [ ] Yaw -26, 0, 26 with pitch +/-14; arm raised; hair swinging. A still at rest proves nothing about shadows.
- [ ] Look at everything around the checked spot too: outline, lace, hair edge.
- [ ] Shadow on and off differ by 0 outside the figure (the floor shadow excepted).
- [ ] The before picture came from the old page with its own acts (`look.cjs` once laid new acts over old pages).

Related: `puppet-part-cutting` for edges, `puppet-head-turn` for the neck shape, `puppet-scene-light` for lamps, `puppet-soft-physics` for bounce.
