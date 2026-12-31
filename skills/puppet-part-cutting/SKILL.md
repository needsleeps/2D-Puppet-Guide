---
name: puppet-part-cutting
description: Split a character illustration into clean movable layers (hair, face, eyes, neck, arms, sleeves, skirts, whole outfits), decide what to cut and how much hidden art to paint, order the layers, generate or redraw missing pieces and fit them, for Live2D or mesh puppets. Use when cutting or generating layers, adding swappable outfits or hair, or when seams, double lines, grey fringes, green or blue lace, white specks, holes, needles or stray strands show in motion.
---

# Clean part cutting

Python with cv2: `python`. Project: `<PROJECT>` (paths `tools/`, `qa/`, `app/` below are in it).

Labels: M = measured, S = seen in a clip or lesson, G = guess. Details: `references/faults.md` (what you see, its cause, its cure), `references/overlap-and-order.md` (amounts, layer order), `references/generate-and-fit.md` (making new pieces), `references/clips.md` (lessons with times and stills). Layer checker, from the Reborn folder: `python <SKILLS>/puppet-part-cutting/scripts/layercheck.py layers/NAME.png --sheet OUT.png`. `joining.md` and `cutting.md` are in `qa/research/`.

## 0. Before any repair
1. Hide one layer at a time until the fault goes. Now you know the layer. Never repair from the composed picture.
2. View that layer alone on bright green.
3. Look the fault up in `references/faults.md`.
4. If the second repair of the same place fails, stop patching. The cut or the pivot is wrong. The shoulder took about 27 edits; 20 minutes of measuring then named the cause: the pivot lay 185-194 units off the seam and nothing was hidden under the bodice (M).

## 1. What to cut
- **Cut where something moves alone.** Count moving parts, not files: 638 files on one mesh still looked like one stretched picture.
- Guide: official samples have 30-262 meshes; hair in good clips reads as about 8-25 visible groups. For our outfits 24-34 pictures each (G).
- Always two parts, front and back, with the inside painted: sleeve end, shoe, collar, umbrella, skirt (S).
- Cut off: metal on cloth, studs, buckles, epaulettes, armour, big chain links, moving shine.
- Do not cut: tights and straps from the leg (unless they switch on and off), thin chains, small braids, a patterned or puffed sleeve across the elbow. See-through cloth stays one piece, or a pale band appears at the overlap (S, OhooAvJbQbQ 97 s).
- Eye: white (whole almond), iris (full height, hidden top too), pupil, lights, upper lash, side lash, crease, lower line, lid shadow. Mouth: upper lip with skin, lower lip with skin, inside, teeth, tongue.
- Hair: each lock runs to the root and ends in a point. Lock lines placed by hand (8-23 locks) beat the automatic split.

## 2. Order of work
1. Freeze one approved front picture as master. Same canvas, pose and head position for all layers. 1 pixel = 1 unit; an arm at .43 px beside a bodice at 1.0 px shows as soft line beside sharp line (M).
2. Write the draw order for arm down, level, raised and seated before painting. Frilled sleeves took about 10 builds because this was skipped.
3. Place pivots: shoulder on the armhole seam, within .05 of the sleeve width. Then draw a circle as wide as the limb on each pivot.
4. Make complete parts: bald head with full skin, back of the hair as a closed shape, front hair, each outfit without head and without sleeves in the bodice.
5. Paint first what a turn or a raised arm reveals: neck behind the jaw, cheek under side locks, ear roots, back hair behind arms and waist, armpit, waist strip of the skirt.
6. Overlap amounts (table below), then edge clean-up, then `scripts/layercheck.py`, then motion check.

## 3. Hidden paint (share of the part's width)
| Place | Amount | Source |
|---|---|---|
| elbow, knee, wrist | round end, 50 % past the pivot; both halves share one circle | S |
| sleeve head, arm rises high | circle radius .50 centred on the pivot, plus 5-10 % | G from the circle rule, tried |
| sleeve head, small movement | about 37 % inside the seam | S, 56imn6f2CrM 8:02 |
| under the armpit | at least 40 %, running down the body | G |
| neck | up to between mouth and nose, down 50 % into the collar | S |
| leg under a skirt | full swing length plus 25 % | G |
| patterns, shadows, lace | 15-25 % past the edge, then clipped | S, amount G |
| lower frill under an upper one | about 30 units, inside its outline | tried |
| hair root under front hair | at least .10 of the face width | G |

The hidden part keeps line and shade. A rough flat fill shows as soon as it comes out (S, DiKCdwQrjig).

## 4. Lines at the join
- **One seam has one owner: the bodice.** Two parts that both carry the seam line give a double line.
- For high arms the outline runs on round the hidden half circle, because it becomes the real edge.
- Underfill: a solid shape in line colour under the cloth fill, 7-9 units wider, keeps the outline unbroken at every angle (S, WGpvSTThQUU 11:31).
- Sample the line colour per layer. One fixed brown bit into the bob rim.
- Soft cut (S, OhooAvJbQbQ 476 s): round the lower piece and fade its last 15-20 %, with the solid upper piece fully over the fade at rest. Never between two copies that move differently: that gives a grey smear.
- Where two copies of the same cloth meet, put the seam where both move alike. No fade is best on many outfits; the right place differs per outfit.

## 5. Edges
- Remove the background colour from half-transparent pixels, then extend the edge colour outward under the alpha. Correct the colour; do not smear.
- Canvas alpha mode must match the shader. Premultiplied output shown as straight alpha gives grey fringes on thin hair.
- Smooth stair-stepped alpha: small blur, then a steeper threshold. Smaller radius on lash tips.
- White specks: usually debris in one layer. Remove there with a local mask. A global near-white repair eats hair highlights.
- Search each layer for leftovers of parts that were cut out (ribbon, sleeve, leg in the lining). They appear at extreme angles.
- Stop when a pass makes the count worse. A third edge pass was worse than the second.

## 6. Arms, sleeves, hard things
- Upper arm stays behind the bodice; forearm with hand may go in front or behind. So split at the elbow.
- Cuffs and frills are their own picture over the posed hand. The wrist stump bends with the forearm, or a fin shows. A colour threshold did not separate them well; a drawn cut did.
- When a stiff sleeve copy covers a bending arm, cut that cloth out of the arm layer outside the arm. Doubled lace shows as needles.
- A hanging arm that passes from behind to in front changes in the air gap beside the waist, faded along the arm. A cut at the elbow triangle makes steps on the skirt.
- Epaulettes, cords and armour: own `shoulder_top` piece that turns 15-25 % with the arm (G). Paint the plain cloth under it first; the mirrored other side often has it.
- Folds near the shoulder: plain base, plus one fold layer for arm down and one for arm up. Painted folds spin when the arm turns.
- The armpit needs its own patch with its own ink; new weights alone fail.
- Coat with a lifted leg: lining behind the leg, coat front before it.
- A hand that holds something is painted together with it, then the object is removed.

## 7. Swappable sets
- Outfits share collar height, shoulder position, neck opening and skin at the neckline (RGB 252, 224, 212). One longer neck under all.
- A low collar makes the neck look long. Compare chin to collar across outfits with the hair up.
- Recolour hair by brightness, with a mask that keeps pink ear skin. Test hair edges with black dye.
- New layer names: search for duplicates first; two meshes with one name overwrite each other.
- When a layer is redrawn, reset pivot, tip angles and tuck in the same step.
- An outfit takes 50-81 MB of graphics memory; release the ones not worn.

## 8. Check before calling it done
- [ ] `scripts/layercheck.py` on every changed layer; counts before and after noted.
- [ ] Each changed layer alone on green, then the pair at the joint with hair up, zoom 2-2.6.
- [ ] Arm at 0, 30, 65, 95, 135 degrees, slowly and fast; elbow folded; seated. "0 px differ at rest" proves nothing.
- [ ] Hair hidden at full turn, look up and down.
- [ ] All sibling outfits that use the script, not only the one repaired.
- [ ] Old render deleted before the new one, so an old picture cannot pass as new.
- [ ] Originals backed up; the script is in `tools/all.sh`; running it twice changes nothing.

Uploading artwork to an image service needs the owner's consent. Related: `puppet-body-acting` (joint limits), `puppet-soft-physics` (swing), `puppet-character-design` (what to draw), `puppet-skin-shading`.
