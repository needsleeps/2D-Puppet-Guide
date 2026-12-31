> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Drawing for Live2D: Advanced Components: Standard Legs

- https://www.youtube.com/watch?v=4MSb2Naq0bY - player length 420.0 s (listed 421 s). No voice; the lesson is in burned-in English captions, all of which were read on the sheets.
- Looked at about 600 frames in contact sheets (repeats between sheets included): the whole clip at one frame per 2 s, then denser strips at 3 to 30 fps.
- Measured by eye on the sheets, not by tracking. FW = visible face width between the side hair at 27.1 s. Treat sizes as +-10 %, times as +-1 sheet step.
- Models shown: a white-haired cat-eared girl in a black and wine dress (finished rig), a red-haired girl in shorts (lesson model), a purple-haired girl (sock and shoe parts), a fish with human legs (leg test).

## What the lesson teaches (captions + picture)
| Time | Point |
|---|---|
| 26-45 | Lower body = pelvis, thighs, calves, feet. Face tracking (Feb 2022) does not drive it, but rigging it makes a model livelier |
| 56-68 | No standard leg parameters. Legs follow the upper body to balance; own parameters can be added |
| 74-86 | Four kinds of part: pelvis, thigh pair, calf pair, shoes. More cuts for accessories |
| 88-126 | Pelvis starts at the waistband and joins torso to legs. Paint the hidden waist, needed for body Z |
| 128-158 | A skirt can replace the pelvis part. If it can lift, everything under it must be painted |
| 160-222 | Knee belongs to the thigh layer. Hidden ends painted fully, clean and ROUND, so the part can rotate instead of being bent |
| 228-258 | Tight trousers: no separate skin. Loose ones: separate |
| 260-304 | Calf the same; the overlap covers the bend |
| 306-314 | Tight socks and bands stay on the leg layer |
| 316-348 | Shoe: front part before the calf, back part behind it. Split off the top edge if it touches the calf |
| 350-362 | Laces, ribbons, gems, chains: separate parts for physics |
| 364-386 | Rigging the legs with warp grids, driven by upper body range |
| 388-401 | Fish test: correct cuts allow very large leg angles |

## Arms and legs
- **Hidden overlap, 204 s:** painted thigh above the hem is about 0.8 x thigh width, top is a round cap, flat darker pink (shadow colour), outlined.
- **Knee, 302 s:** see-through view shows an oval overlap about 0.75-0.9 x knee width wide and 0.75 x tall. Thigh's lower end is soft with no closing outline (177 s); calf top is a round cap (274-278 s).
- **Other model, 317 s:** thigh ends in a tapered wedge, calf has a round cap; sock is painted on the calf, thigh band on the thigh.
- **Body drop, 65.37-65.43 and 66.10-66.23 s:** body sinks about 0.18 head heights, thighs look shorter, knees and calves move inward until the gap nearly closes. The shoes are outside the crop. This is a slider dragged by hand, so timing is not acting reference.
- **Same with trousers, 251-254 s:** hips sink, knees come together, dark knee seam hides the joint.
- **Knee warp, 369-374 s:** one warp grid around the calf; its top row is bent into an arch / V so the calf top follows the thigh end.
- **Finished rig, 351.3-352.1 s:** stance goes narrow - wide - narrow - wide - narrow in 0.2 s steps; foot distance about 1 to 3.5 boot widths. Driven by random test motion: range is useful, speed is not.
- **Fish run, 408.1-408.7 s:** full leg cycle 0.50 s. Body bobs twice per cycle (0.25 s), about 16 % of body length, with pitch. Lowest about 0.07-0.10 s after widest stride, highest when the rear foot kicks up. Rear knee folds near 90 deg. Tail has its own period of about 0.6 s, so the loop does not look mechanical.

## Body bounce and sway (white-haired model)
- 37.40-37.73 s: lean from upright to side in about 0.33 s, eyes closed at the start, open by about 37.6. Then it settles to about 38.1 s and holds.
- The head tilts against the body, waist shifts, one shoulder drops, hem tilts, legs barely move: weight stays on the feet.
- 41-45 s: a happy side-to-side sway, about 0.8-1.2 s per full swing, eyes closed or half closed.

## Hair
- Very long back hair to below the skirt hem, lighter outer locks, grey-lilac inside. When it swings the darker INSIDE shows; this gives most of the depth.
- 37.4 s lean: hair hem widest at about 37.80 s, 0.4 s after the start and after the body has arrived; settled at about 38.1-38.2 s. One soft return, no long wobble seen.
- Fringe: one large lock crosses between the eyes to nose level, tip past the inner corner of one eye. Thin eyebrow stays visible over the hair.
- Shine: one wide broken white band across the crown, blue-grey shadow in thin tapered strokes, thin dark outline, a few loose hairs. Small braid behind the side lock.

## Ears
- About 0.44 FW wide and 0.5 FW high above the headband. Pink inner colour fading to white, jagged fur edge, soft white tuft over the inside, thin outline. Headband covers the base.
- No separate ear twitch could be confirmed.

## Tail
- Fox-like, thick, pointed; longer than half the skirt width. White with pale grey fur strokes, broken notched outline.
- Angle: near hanging (41.6 s) to near horizontal (42.0 s) in 0.4 s; again 43.0-43.4 s. Range about 80-90 deg.
- In the 37.4 s lean the tail peaks at about 37.67 s, 0.25-0.3 s after the start; hair hem follows at about 37.80 s. Root stays behind the hair.

## Skin, shade, texture
- White-haired model: very pale warm skin, peach blush, grey-lilac hair shade near the face.
- Red-haired model: pale peach legs, pink shadow band under the hem, soft pink at the knees and ankle side, almost no hard shade on the leg.
- Dress: large soft dark planes, wine bodice with vertical folds, sheer dark underskirt extending past the hem so the legs show through.
- Tights (357 s): near-black, slightly see-through brown at the centre, pink butterflies and stars, different on each leg.

## Mouth, tongue, teeth
- Closed: one short thin smile line, corners slightly up.
- Open (27.1 s): 0.21 FW wide, 0.15 FW high, rounded trapezoid with thin dark outline. Coral fill with a slightly darker top; tongue is not a clearly separate shape. Two faint light specks at the lower edge may be teeth; not certain.
- 26.87 to 26.90 s: closed to open in one frame, on the same frame the eyes reopen.

## Cheeks
- Soft peach blush under both eyes, reaching the side hair, no lines. No cheek squash was seen.

## Expressions
- **Blink, 26.63-26.90 s (30 fps):** open 26.63, half 26.67, closed 26.70-26.83 (5 frames), half 26.87, open 26.90. About 0.27 s. The two eyes are about one frame apart both ways. Closed lid is a thick, nearly flat dark line.
- **Wink, from about 9.2 s to past 9.7 s:** one eye held shut, the other open, head tilted, small smile.
- Head moves during the blink, so the pose change is hidden.
- Eyes about 0.36 FW wide each; iris 0.19 x 0.26 FW, dark top, bright yellow lower half, small highlight.

## Decorations
- Ruffled headband, two bows about 0.37 FW wide with a red gem, gold drop and long ribbon tails. Ribbon tails swing opposite to the head tilt (3-10 s).
- Choker, crossed laces, wine hip panels with line flowers, one lace glove-like hand decoration.
- Boots at 357-363 s, pulled apart: bow made of separate loops and tails, gold star frame, purple gem, chain on each side, laces. Gem, frame, chain and each bow piece are separate parts.

## Effects
- None on the characters. Only title graphics and moving lines.

## Could not judge
- Real physics values, deformer hierarchy and parameter ranges (panels too small to read).
- Overshoot in numbers: motion is live tracking or hand-dragged sliders, input unknown.
- Tongue movement, mouth corners in motion, ear physics, cheek deformation: not taught and not clearly shown.
- Dense strips cover 3-10, 26-45, 58-69, 249-258, 349-353, 368-387, 387-399 and 408-410 s. The drawing screens between them were seen at one frame per 2 s only.

## Files
- NNNs_sheet_*: whole clip, 2 s steps. *_Nfps: motion strips. *_big / *_stills: enlarged.
- 351s_boots-skirt_big.jpg: the printed time labels (27.34, 33.01) are WRONG; the player had stalled and the picture is from about 351 s. Both halves are the same frame.
- 027s_face_big.jpg: only the left half is useful.
