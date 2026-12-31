> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Drawing for Live2D: Handling Special Conditions (OhooAvJbQbQ)

- https://www.youtube.com/watch?v=OhooAvJbQbQ , 568.3 s, watched at 1280x720, by Enma (last part of the series "Drawing for Live2D: Advanced Components")
- Lesson on three problem layers: half transparent cloth, shadow layers, soft edge cuts. Plus two finished models in the intro and outro; the outro one has animal ears.

## How it was watched

- Whole clip at 1 frame per 2 s: 285 frames. Burned-in captions read on every sheet. Sound was not listened to.
- Detail sheets: 309 more frame views (30 fps, 10 fps, 4 fps, about 3 fps and enlarged stills). Total about 594 views; some moments are counted twice.
- Numbers are read by eye from the sheets, error about one step (0.03 s on the 30 fps sheets) and about 5 % in size. Colours are 5x5 px samples from compressed video.
- 000s_sheet_000-058 has wrong labels on its first 10 frames (they show 340-358, really 0-18). 000s_sheet_000-022_labels-ok is right.

## Timeline

| s | What |
|---|---|
| 2-13 | Witch model waves |
| 26-66 | Opaque sleeve in pieces, elbow and wrist bend |
| 68-186 | TRANSPARENT LAYERS |
| 188-256 | SHADOW LAYERS, size of the shadow (cuff on hand) |
| 258-288 | Shadow of the fringe, head turns |
| 290-358 | SEPARATED hair shadows, for and against |
| 360-392 | MERGED hair shadow |
| 394-426 | One-piece against individual pieces, same head |
| 428-538 | SOFT EDGE CUTTING |
| 540-568 | End card, model with animal ears |

## Shade: fringe shadow on the face (most useful part)

- The shadow is its own layer, the full width of the hair. Merged version (264 s): starts about 30 % down from the crown with a straight cut, runs to the side locks, lower edge repeats every fringe tip. Mesh is coarse on top and dense along the tips.
- Separate version (290-302 s): one shadow for each lock, each a complete shape up to the crown, moving with its own lock. Lesson: even with very large sway the shadow follows naturally.
- Fault of separate + multiply (308-320 s): where two shadows overlap it goes darker, in long stripes. Sampled: one layer about rgb(245,170,140), overlapped about (229,115,80), lit skin (252,243,236).
- Cure shown: use Normal blend with one flat colour, put all shadows in one group, and place it BEHIND lashes and facial features, else the opaque shadow hides them (334-358 s).
- Merged: no double darkening, but less freedom of movement; one piece must serve all head turns and hair physics (360-392 s).
- Side by side (396-426 s): in both, a warm orange rim shows just outside the lock edges. When the fringe parts (402 and 424 s) skin opens between locks; with individual pieces each gap edge keeps its own thin rim (clear at 424 s). With one piece the shadow is less tied to the lock.
- Shadow hue is warm orange, not grey. In multiply over pale skin it reads as peach. The hair ends are also partly see-through and tinted toward skin, so fringe and face join softly; brows show through.

## Shade: size of a cast shadow

- Rule in the lesson: a shadow piece should be as large as the thing that casts it, even when it falls on something thinner.
- Cuff shadow on a hand (204 s): brown piece covers the cuff width and runs far up inside the sleeve. By eye only about a quarter is visible at rest; the rest is spare and is clipped to the hand. A piece that is too small leaves a gap in swing.
- Swing 240-243 s (10 fps): sleeve goes end to end in about 0.7 s (240.2-240.9), waits about 1 s, returns in about 0.4 s (242.0-242.4). The shadow band widens and narrows as cuff and hand turn at different angles; at 243.0-243.1 the hand tips up while the sleeve is still swinging.

## Texture and cloth: transparent layers

- A see-through sleeve cut in two pieces looks fine at rest, but a paler band appears at the overlap as soon as it bends (96.8-101.6 s).
- Cure 1: keep the see-through cloth as one piece and bend it as one (106-132 s). Also erase the inner cuff part that would show through.
- Not always possible; then artist and rigger agree on another way (146-186 s). Shown: a holographic white skirt hem with pink and cyan streaks, and a black dress with a sheer over-layer of ragged panels above an opaque skirt.
- Good look to borrow: sheer dark panels of uneven length over a solid skirt, two depths of black.

## Joints: soft edge cutting

- Default joints should be rounded, not straight cuts (434-442 s).
- When folds or shading make the cut place unclear (circled at 468-474 s): round the end of the lower piece and fade its last part to transparent (476-506 s). By eye the fade is about 15-20 % of the limb width.
- At rest no half transparency may be visible; the solid upper piece must lie fully under the fade. Not for see-through cloth.
- Gain: more room for error when pieces do not move perfectly together, and easier to match the pattern (508-532 s).

## Hair

- Fringe about 6-8 large pointed locks, each with thin dark line and colour change crown yellow-green, dark teal band, tips toward skin.
- Head turn (30 fps, 275.30-275.43): mouth travels about 37 px, about a quarter of the face width, in 0.10 s; about 60 % in the first 1/30 s, no overshoot seen. This is a mouse drag in the viewer, so take the shape from it, not the timing.
- In the turn the far eye narrows, the near side lock opens and shows neck and dark hair behind, the glasses shift over the face and the far lens passes the face edge.
- Nod (368-376 s): looking down shows more crown and the fringe covers the brows; looking up shortens the fringe and frees the chin. Shadow stays joined to the fringe.
- Delay of the long side locks could not be measured (drag too quick, tips out of the crop).

## Ears (outro model, 554-567 s)

- Large ears, height about half the hair width of the head, dark blue outside, pale mint inside, round pale tuft at the root.
- Both fold (555.77-556.27): from upright to flat outward and slightly down, about 100 degrees in about 0.5 s. No overshoot seen. The tips lead outward, the root tuft stays on the head.
- In the same 0.5 s: the head sinks about 0.4 of the head height, eyes close (556.10-556.20) and open again, hands come together at the chest. Ears start first, about 0.2 s before the lids fall.
- One ear alone rises (561.2-561.6): from flat to about 45 degrees up in about 0.4 s, then eases for 0.1-0.2 s. The other ear stays folded until the end. Reads as shy but listening. Very charming.
- Folded ear is not only turned: it gets shorter and shows more of the inner side.

## Expressions, body, arms

- Outro: blush always on, small mouth, head tilted, fingertips touching at the chest, look up from below, slow blinks. The hands stay in the pose about 10 s while head and ears act.
- Witch (2-13 s): open hand at shoulder height moves a little, head tilts, one or both eyes close at 4.05, 6.85 and 11.75 s. Whole body leans with the head, hat follows. Hat is wider than the shoulders, starry purple inside with small white stars, a bow and a crescent hairpin.

## Skin and cheeks

- Lit skin about (252,243,236), nearly white and warm. Neck is clearly pinker and darker than the face, with a hard edge under the chin.
- Red-pink tint at the lower lid and outer eye corner, a soft pink spot on the nose tip.
- Cheeks do not change shape in this clip.

## Decorations

- Red round glasses with small horn-like points at the outer top, coin earrings, red braided cord with gold bells at one side of the head.

## Not in the clip or not judged

- No tail movement, no tongue, no teeth, no mouth-corner acting. Mouths stay small.
- No legs in motion.
- Between the 2 s steps, small editor actions may be missed.
- Exact opacity, mesh counts and parameter values are not readable at 720p.

## Use for our model

1. Give each fringe lock its own full shadow in one flat warm colour. In WebGL draw all of them into one mask (max, not multiply twice), then tint the skin once, under lashes, brows and eyes. This keeps free movement and removes dark stripes. (The mask is our idea; the lesson only shows Normal blend plus a group.)
2. Make every cast shadow (cuff, chin, collar, fringe, ear) as large as its caster and clip it to the receiver.
3. Ear acting: fold both in 0.5 s starting before the blink; raise one ear alone in 0.4 s.
4. Fade the hidden end of a limb piece over 15-20 % of its width, only on opaque parts.
5. Sheer lace or veil: one mesh, or draw all pieces to one buffer first and then apply opacity once. (The buffer is our idea.)
