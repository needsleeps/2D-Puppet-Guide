---
name: puppet-character-design
description: Design or improve the look of a full-body anime puppet character (outfits, hair shape, ears and tail, eyes, colours, motif, ornaments, resting pose) so she is beautiful, readable and dignified, does not look AI-made, and can still move freely with right anatomy. Holds measured faults of MiraZ, targets, tests, prompts that worked and studied lessons. Use before drawing or generating a new outfit, hairstyle or accessory, when a design looks flat, cheap, busy, generic or AI-made, or when a pretty part cannot move.
---

# Character design that can move

Labels: M = measured, S = source or clip, E = seen by eye, P = proposal. **Everything marked P is a proposal; the owner decides.** Details: `references/measurements.md` (MiraZ numbers and ten improvements), `references/moving-outfits.md` (construction rules, eye build, AI marks), `references/clips.md` (lessons with times). Measuring tool: `scripts/figcheck.py`.

## 0. What stays
- The face is B-06: `<PROJECT>/reference/face.png`. Long narrow wine-red eyes, thin brows, champagne-gold hair with a loose middle lock, dark red bow, one pair of cat ears, no human ear, thin light lines. Everything else may follow the reference pictures in `<PROJECT>/reference/style/`.
- Character: villainess and heroine in one. Sharp cold eyes, haughty, dignified. Haughty = calm face, half-lowered long eyes, slightly raised chin. Not a frown.
- Body may be stylised, never incomplete. Head count is not settled: the study of the last round read about 7.7 on the page (M, rough), the drawings of an earlier round measured 6.5-7.0 against a plan of 7.5. Showcase models 6.5-7.1 (M, rough). Say how the head was measured (with or without hair and ears); the owner has yet to choose. Arms 85-95 % of human length, hands 75-90 %, shins 100-110 %.
- Outfits vary: romance fantasy, modern, hunter. The tail is wanted. The headset sits at the inner side of the head, partly under hair.

## 1. Order of work
1. Put the liked original beside the present picture. Every sheet contains the original first.
2. Run `scripts/figcheck.py` and the three tests (section 4). Write down at most three faults, each with a number.
3. Decide the outfit in words: main shape, 60/30/10 colours, one motif, one accent, the one large swinging part, where the joints are plain.
4. Black shapes first, 3-4 variants on one board labelled A-D. Choose the shape before any detail.
5. One look finished first, not nine. One approved still before anything is cut.
6. Review after the face and again after the body, in two passes (S, automaton-media interview).
7. Test the still in five poses on paper: arms up, elbow folded, seated, one leg lifted, yaw 30. Mark each place where hidden art is needed, then use `puppet-part-cutting`.

## 2. Rules that change the picture most
1. **Open the torso.** Default hair covers 47 % of the chest-to-hip band in navy, wave 51, twin 44, hime 38, braid 31, bob 13, updo 2 (M). The black shape becomes a bell. Between shoulder and elbow the 12 outfits show 38-52 % (M); target there 30 % or less (P): one front lock behind the shoulder, the other ends at the lower edge of the chest, a gap of 20 px or more beside the waist at 900 px height, back hair in 2-3 large S groups (P).
2. **Lashes, iris and mouth back to B-06.** Darkest lash L 8 now against 56; pixels under L 60 fill 1.62 % of the head against .12 % (M). Lash base about 90, 45, 42, darkest 58, 28, 28; thickness .11-.12 of the eye width, wing .26-.30; flat wine iris, one catch light; mouth line brown-red with tapered ends (P). Judge at 300, 100 and 40 px face width.
3. **One accent colour per outfit, repeated on the head.** The red bow covers only .6-1.3 % on six outfits and belongs to nothing there (M). The closest showcase repeats its purple in five places. Table per outfit in `references/measurements.md`.
4. **Ears and tail are one set.** Same tip marking, tail 15-25 L darker than the back hair, one clean outline, 5-7 fur steps, at most 10 inner lines (P).
5. **Break the symmetry in the pose, not in the art.** Hip 2-3 % of the height to one side, shoulders 2-3 degrees the other way, free foot out, one hand at the waist; change legs every 12-25 s. Keep the symmetrical stance for calibration (P).
6. **One motif at three sizes, 3-5 places:** the two linked gold rings of B-06. One large, one or two medium, two small. Plain cloth twice the ornament's width around the large one (P).
7. **Detail budget.** Edge strength at the chest at most .8 of the head, below the hip at most .55. Too busy now: rofan chest 31.2, noir 30.6 and 24.0 below, navy hem 25.3 against head about 30.6 (M). Number is only for comparing outfits.
8. **One recipe for all materials.** Lines not darker than L 45 except on black cloth, outer line 1.5-2 x the inner, two shade steps and one gradient. A 10-15 % screen layer of the darkest colour ties a new outfit together (S).
9. **Weight low.** Lowest 15 % of a pale skirt 10-15 L darker, darker lining, mid-tone shoes (P).
10. **One element that breaks sideways:** sloped sash, one-sided brooch or ribbon. Level borders like ladder rungs look dull (S).

## 3. Beauty that survives motion
- Joints stay plain: no net, check or lace at elbow, knee, armpit, waist fold (S). Cover a hard joint with something that moves by itself: ribbon, cuff, small cape, shoulder armour.
- One large part that draws an arc (sash, sleeve, overskirt), 25-40 % of the body height, 4-6 bones (P). Many small swinging parts look like noise.
- No strong painted light on face or skin; it bends in a turn. Shadows run past their edge.
- No stacked see-through layers. Chains are drawn straight.
- Soft springs on hair, ears, tail, chest, shirt edge, hem. Very little on lids, pupils and mouth: springy face parts suit round chibi faces, not a sharp adult face (S, 6_ENrRlMcVo 10:03).
- The waist stays readable when a hand rests with a gap of air beside it.

## 4. Three tests for every outfit and hairstyle
- [ ] **Black shape:** head, shoulder, waist, hem can each be named.
- [ ] **320 px high:** face first, one accent, no grey noise.
- [ ] **No colour:** ears, eyes, hair and motif still say MiraZ.
Then: joints plain, one light direction (upper left, warm), every lock has a root, every fold starts at a seam, belt or bent joint, buttons on one line, left and right differ only on purpose.

Command: full-body stills with `node qa/dev/look.cjs PAGE OUT 600 1000 2 "o_navy@master@.35@0@0@idle@.5" ...` (run in `<PROJECT>`; one picture per file afterwards), then `python <SKILLS>/puppet-character-design/scripts/figcheck.py a.png b.png --sheet out.png`. It uses its own bands, so its numbers differ from the tables here. Baseline the last round: navy with default hair: hair 34 %, chest .95 and below .62 of the head; rofan with updo: 13 %, .84, .51. Compare only runs of the same tool. Build n20 measured again: navy 33 %, .98, .58, so differences under .05 mean nothing. White sleeves on a pale page are partly read as background.

## 5. Generating pictures: what saved and what wasted rounds
- One property per round, two limits ("between A and B" in measurable words), colours sampled and written as RGB. V12 of the old face worked at once that way; 10 pictures without it cost 27 minutes and were all discarded.
- A style reference carries its face along. Say what comes from which picture.
- Edits of edits drift (B-02 to B-04). Go back to the liked original and give a named fault list; that gave B-05 and B-06.
- "Halfway" means nothing to a generator. Blend or paint.
- Repair known faults before showing. Do not leave them for the reviewer to find.
- Uploading artwork needs the owner's consent.

## 6. Say plainly
Present before and after at the same size, tell what is measured and what is taste, name what was not tested in motion. A mock on a still proves nothing about movement. Related: `puppet-work-method`, `puppet-part-cutting`, `puppet-skin-shading`, `puppet-soft-physics`, `puppet-body-acting`.
