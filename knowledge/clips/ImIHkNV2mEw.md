> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# ImIHkNV2mEw: 【10】Idle animation + toggles + model export

https://www.youtube.com/watch?v=ImIHkNV2mEw  Length 359.6 s (6:00), 1920x1080, 30 fps. Watched 2026-12-29.
A lesson, screen recording of Live2D Cubism with voice-over (auto captions read in full). Chapters: 0:00 Idle animation, 2:48 Toggles, 4:02 Texture + export. The model is a male character with round mouse/bear-like ears, not cat ears.

## How it was watched
- Whole clip: 286 frames over 0-358 s. That pass had holes of 3-4 s, so a second 1 fps pass was made and the holes were viewed from it (overview_fill_*.jpg). After that no stretch longer than about 2 s is unseen.
- Dense parts at up to 30 fps: ears 99-136 s, physics preview 36-47.5 s, idle preview 157-168.5 s, blush 186.5-222 s, hair up 229-243.5 s, timeline 76-98 and 137.5-144 s.
- About 800 picture cells looked at in contact sheets (repeats included). About 1,560 frames were also measured by script, without being looked at one by one.
- Frames were taken while the video played, using each frame's own time stamp, because seeking stalled with many tabs open.
- Percentages are of FACE WIDTH (cheek to cheek at eye level). Face width was read by eye, so allow about 5 % error. In the idle preview it was scaled from the distance between the ears, so allow a little more.

## Ears (the best part of this clip)
- Size at rest (101.5 s): height about 50 % of face width, visible width about 34 %. Pink inside, brown back edge with a dark line, white fluff tuft at the inner base overlapping the pink. Left ear: two studs and a hanging earring. Right ear: two black cuffs.
- Trigger idea: a separate parameter per ear (`ear trigger l`, `ear trigger r`), range looks like -30..30, feeds the ear physics. The author replaces the eye-open input with it, in three physics groups per ear (ear, ear down, ear in/out) plus the earring. So one number starts the flick and physics does the rest.
- Keys of the left flick, 30 fps timeline (88-91 s): 0 at start, about +18 at frame 7, -21 at frame 16-18, then small +4 near frame 23. In the finished scene: frames 8, 14, 23, 30, so a whole flick is keyed in about 0.73 s.
- Right ear gets 6 keys instead of 4, spaced 5-7 frames, so it flutters longer (about 1.1 s). The two ears are not copies.
- Finished loop is 6.0 s (180 frames). Left flick starts at about 0.3 s. Right was first at about 2 s, then moved to about 3.1-4.1 s (142-143 s). The rest is still.
- Measured on screen in the idle preview (left ear, 162.53-163.4 s), centre of the pink area:
  - start 162.53
  - out and down at 162.70 (0.17 s): 3.3 % sideways, 3.6 % down
  - in and up at 162.97 (0.44 s): 4.8 % sideways, 2.5 % up
  - out and down again at 163.22 (0.69 s): 3.8 % sideways, 4.2 % down
  - back near rest at 163.4. The view then zoomed, so the last settling was not seen.
  - half swing about 0.25-0.27 s
- The first move is the small opposite one, then the big swing, then a rebound: anticipation, action, overshoot.
- In the animation window (132.1-133.6 s) the same flick takes about 0.35 s plus 0.1 s of tiny settling, with left then right 0.57 s apart. The timeline puts them 1.8 s apart, so that footage must be sped up about 3x. Use the shapes from it, not its speed.
- Largest right ear pose (132.83 s): tip moves about 17 % of face width, ear turns about 18 degrees outward and flattens. 0.07 s later (sped-up footage) it is about 7 degrees inward of rest. The root stays fixed on the hair. The inner shade and fluff bend with it, and the cuffs ride along.
- Chain order in the baked keys (138.5 s): `ear 1`, `ear 2`, `ear 3` peak one after another, and the last ones keep swinging longest. That is why the tip looks soft.
- Physics input (34.5 s, group ear l inout): ear trigger l Position X 6, BrowL Y 0, then rows with weights 47 (Angle), 22 (Angle), 7 (Position X), 31 (Angle). At 17 s, before the open menu covered the names, these rows were BrowR Y 47, Angle X 22, Angle Y 7, Angle Z 31. Normalisation: Angle -20..20, Position X -10..10. In group ear l the trigger weight is 26. So brow and head movement also move the ears.
- Rule stated in the captions: parameters that are physics outputs cannot be keyed for export. Key a trigger that is a physics input, then bake physics.

## Body and breathing
- In the idle preview (158-163 s) the head rises and falls as a clean slow wave: 5.3 px of a 174 px face = 3 % of face width, period 3.0 s (low 158.43, high 159.97, low 161.47, high 162.95). There is almost no sideways movement.
- Both ears show the same wave, so the whole head moves. Chest and shoulder movement was not measured.

## Head swing and hair movement (mouse-dragged physics preview, 42.2-47 s)
- Face travel about 24 % of face width to each side, fastest side to side in about 0.3 s (43.97 to 44.27 s).
- The long side locks swing to the opposite side while the head travels, and spread wide and flat over the shoulders at the extremes (43.87, 44.20, 44.57 s).
- After the head stops (about 45.07 s) the locks go on swinging for about 1.1 s. Lock position from rest, in px of a 174 px face: -28 (45.2), +28 (45.63), -11 (45.83), +5 (46.12). Half swing about 0.3-0.4 s. The size drops to about 40 % on each later swing.
  (This comes from a colour mask of the brown lock areas in the lower part of the picture. It is a good guide to timing, only a rough guide to distance.)
- Ears turn with the swing too: at 43.77-43.93 and 44.13-44.23 s the ear on the trailing side lies down nearly flat.
- Head turn also tilts and lowers the head, it is never a pure slide.

## Hair: shape, colour, shade
- Hair mass about 2.0 x face width. One long centre forelock that crosses the nose bridge, thick brown side clumps, white streak clumps on both sides, curled ahoge, thin flyaway lines, long pale side locks that end in curls.
- Colour: tan-brown with darker, warmer brown at the tips, thin dark brown lines, white inner hair. The highlight is a broken band of 5-6 short mint-green and cream patches across the crown, not one white stripe.
- Skin-coloured see-through tint where the forelock crosses the face.

## Hair up toggle (229-243 s)
- Select the forelock pieces, make one warp deformer (about 5 x 8 points), attach it to a 0..1 toggle. At 1 the lower rows are pushed up into the crown, so the lock shortens and hides in the hair, and opacity goes to 0 (captions).
- With the forelock gone (241 s) the forehead, both brows and the inner eye corners are open. The face reads clearly older and sterner from this single change.
- A small jagged hair edge is left at the top of the forehead. It looks like a leftover, so MiraZ would need a real drawn hairline.
- The author says the same method is used for other hairstyles and outfits. No other hairstyle is shown.

## Cheeks and blush toggle (187-222 s)
- One texture layer, placed above the nose layer, inside the face XY deformer, standard auto mesh, opacity 0 at default and full at 1. It follows the head turn correctly (208.5 s).
- Look: two soft patches under the eyes, each about 33 % of face width and 20 % high, joined over the nose by a fainter tint. On top, about 8-12 thin slanted red strokes per cheek. The soft area fades before the jaw line.
- Colour measured on the compressed video: cheek 250/224/207 -> 234/161/151 on one side and 249/223/207 -> 229/152/140 on the other. Nose 251/236/222 -> 245/208/197. Low cheek 253/243/234 -> 245/217/205. Chin and neck unchanged.
- Shown as an instant switch in the editor. No fade time is shown.
- Even without the blush the cheeks have a faint warm tint and 2-3 pale whisker-like strokes.

## Skin and shade
- Light cream skin, warm pink-brown neck shadow (216/181/176 against chin 244/215/205). Face outline is red-brown at the jaw, not black.
- Nose: a soft white dot highlight with a tiny line under it.

## Eyes and blink
- Eye width about 32 % of face width. Dark navy upper lash with a small upward spike, red iris with a pale mint lower half, one small white highlight, short lower lashes.
- Blink at 161.83-162.13 s (30 fps): lids start down 161.83, lowest 161.97-162.00, open again about 162.13. About 0.13 s down and 0.13 s up. The one before it was near 159.3 s, so roughly 2.7 s between them.

## Mouth
- Closed small line all the time, about 16 % of face width, slightly down at the corners. A small shade below the lip. No mouth movement worth using. Tongue and teeth never appear.

## Expressions and effects
- The author's emote sheet is seen for a few seconds (187.8-193 s) before everything except the blush is deleted: a dark blue gloom shadow over eyes and forehead, two cream anger marks near the temples, two four-point sparkles beside the cheeks, small hearts under the eyes, a tear or drop, red scratch-like marks on one cheek, blush. All are separate layers on the same face position.
- Only the blush is made into a toggle. The others are not shown moving.
- The captions name waving, tears and a sleeping animation when tracking is lost as other uses of the same baked-animation method. They are not shown.

## Arms, legs, pose, decorations
- Full body seen small at 57-74 s: standing, one hand on the hip, other arm hanging. Arms and legs do not move in this clip.
- Decorations: white vest with red lapels and dark line trim, navy collar and sleeves, red tie with a gold pendant, chain, flower brooch, small animal pin, wrist cuffs, waist belt with a hanging strap, tattoos on neck and forearms, two hair clips, ear studs and cuffs.
- Tail: none.

## Export (242-359 s)
- Texture atlas about 8000 px, layout by user-set 100 % scale for quality. Stay at or under 4096 px for iPhone. A second texture was added for parts that did not fit, legs placed by hand. On-screen warning: overlapping pieces in the atlas give wrong texture on the model. Any new layer must be put in the atlas afterwards.
- Not directly useful for our WebGL puppet, except the overlap check.

## Not seen or not possible to judge
- Tail, tongue, teeth, open mouth, mouth corner movement, arm or leg movement, body bounce.
- Real-time speed of the right ear flick (only seen in sped-up footage and as keys).
- Real settling after the left flick, because the view zooms at 163.5 s.
- Fade time of the blush and hair toggles.
- Physics pendulum settings (length, delay) are cut off or covered on screen.
- Sound was muted. The voice-over was read from auto captions only.

## Ideas for the puppet
1. One flick trigger per ear feeding a 3-part ear chain: small out 0.17 s, big in 0.27 s, out again 0.25 s, then a short decay. Tip lags the root.
2. Never flick both ears together. Offset left and right by 1-3 s and give one ear 2-3 beats more.
3. Breath of the whole head: 3 % of face width, 3.0 s period, never stopped, under all other motion.
4. Blush as three parts: soft patch, fainter nose bridge tint, slanted strokes. Our own fade time must be chosen, this clip gives none.
5. Forelock-up toggle with a drawn hairline for a sterner villainess look.
6. Long locks keep swinging about 1.1 s after the head stops, half swing 0.3-0.4 s.
7. Broken coloured highlight patches in the hair instead of one stripe.
8. Overlay set sharing the face deformer: gloom shadow, anger marks, sparkles, drop.
