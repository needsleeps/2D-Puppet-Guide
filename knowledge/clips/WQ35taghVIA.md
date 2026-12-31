> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# How to Make a Full-body 2D VTuber Model | For Beginners (9/10) (Syafire)

- URL: https://www.youtube.com/watch?v=WQ35taghVIA  Length 1011.8 s. This is the PHYSICS lesson of the series (hair, necklace, chest), with the finished cat-ear model as presenter.
- How it was watched: it is longer than 15 minutes, so it was sampled, not played in full. All captions (auto-generated) and chapters were read. The whole clip was seen at one frame per 2 s (506 frames, 360p source), then key parts from the 1080p stream at 0.1-0.5 s, and four moments at 1/15 or 1/30 s. About 1,250 different frames seen on sheets.
- FW = face width at eye level. Sizes are read by eye from enlarged sheets: about +-15 %. Times +-0.04 s in the 1/30 s part, +-0.1 s elsewhere.

## Chapters
0:00 intro | 0:48 parameters for bangs | 6:17 hair physics | 9:17 necklace | 11:39 chest | 14:06 bake physics into animation | 14:28 export | 15:19 test in VTube Studio | 16:45 outro loop.

## Hair movement (best part: 11.37-12.8 s, 1/30 s steps)
- Fast sway of the finished model. Side lock with the curled end, tip position relative to the nose: rest +0.6 FW, right extreme +1.4 FW (11.70), left extreme -0.1 FW (12.00), right again +1.5 FW (12.43).
- So the tip travels about 1.5-1.6 FW in 0.30 s, comes back in 0.43 s, full swing about 0.73 s. The head itself moves only about 0.2 FW.
- On the inward swing the curl also rises about 0.4 FW and crosses in front of cheek, neck and bow. The path is an arc, not a sideways slide, and the lock keeps its length and curl.
- Three depths move differently: front curled lock most, thin wavy lock behind it less and later, wide back hair about 0.6 FW at its ends.
- When the hair opens, a dark indigo INNER layer with small white stars shows (11.7, 12.0, 12.43 s). The opening becomes a reward, not a hole.
- Decay after the sway could not be measured: the clip cuts at 12.8 s.

## Hair rigging as taught
- Two parameters per group: Swing X and Bounce Y. Three keys each. Bangs are split in about 6-7 pieces, each with its own deform path (points along the curve) for the swing, and its own warp for the bounce.
- Bangs keys (177-238 s): big bang tip about 0.4 FW sideways and 0.2 FW up at the extreme. Bounce keys (310-336 s): fringe edge roughly 0.1 FW up or down; down = longer. Up uncovers a blue forehead gem.
- Teacher's rule: exaggerate the keys, physics rarely reaches them.
- At 3:22 she says the swung bang passes in front of the eye and must be fixed: check that on every swing.
- Range: captions say "-5 and 15", but the sliders rest exactly in the middle and output scale is 15, so -15..15 is more likely (my inference).
- Settings read on screen:

| Group | Input | Preset | Length | Shaking | Reaction | Acceleration | Output scale |
|---|---|---|---|---|---|---|---|
| Bangs | head: Angle X 60, Angle Z 60, Body X 40, Body Z 40 | Hair (Long) | 15 (tried 5 and 10) | 0.95 | 0.8 | 1.5 (tried 0.5?, 2, 10) | 15 |
| Necklace | body | Hair (Long) | 15 | 0.95 | 0.8 | 1.5 | 15 |
| Chest | bust, short, then lengthened | none shown | 10 | 0.95 | 0.9 (0.8?) | 1.5 | 15 |

- Longer pendulum = slower. She sets the length from the real hair length. A second pendulum is advised for long or curled hair (said, not shown working).
- Bangs under physics (434.4-437.4 s, 1/15 s): the fringe sweeps the other way after each head change, small compared with the finished model.

## VTube Studio sliders (955-976 s)
Physics strength 36 -> 94 -> 69, wind 0 -> 54 -> 38, dragging 16 -> 42. With strength 94 (968.8-970.3 s) the side locks visibly swing across the chest. Wind keeps hair moving while the head is still.

## Hairstyle and hair colour
- One style only: long loose hair, full fringe with one big swept bang, thin hooked locks over the cheeks, curled front locks, large bow behind the head.
- Violet crown fading to sky blue; a broken mint highlight band on the fringe (about 0.5 FW wide); teal rim on the outer back hair.
- RGB (single 3x3 px samples, 833.2 s): highlight 177/234/251, light 147/209/232, mid 145/202/223, shaded 115/153/197, inner layer 82/88/148. Line art is dark blue, not black.

## Ears and tail
- Ears: about 0.8 FW high, 0.4 FW wide, tips about 1.8 FW apart. Teal outside, plum inside, ragged pale lilac fur edge, fur strokes over the dark inside. Large fur edge is what makes them rich.
- No own ear twitch seen; they follow the head. She says ears can get physics too.
- Tail: a blue strand at the right hip is seen in the presenter shots; I could not tell tail from back hair.

## Skin, shade, texture
- Warm chest 231/182/168, cheek low 232/184/172, chin light 249/220/214, nose light 249/215/206, under nose 191/125/116, neck shadow 184/91/78. Shadow is red-brown and saturated, never grey. Skin lines are red-brown.
- Soft painted shading: nose has bridge, ball and nostril tone; neck shadow is one strong band under the jaw; collarbones are drawn.

## Cheeks
- Blush 241/152/156 spans both cheeks and the nose bridge, with white star dots and thin CONSTELLATION lines drawn on it (833 s). There is a BlushToggle parameter; the presenter version shows much weaker blush.
- No cheek lift or squash seen.

## Mouth, corners, teeth, tongue (8.0-11.3 s, 0.1 s steps)
- Lips about 0.30 FW wide, with corner lines 0.37 FW. Height 0.16 FW nearly closed, 0.23 FW open.
- Each corner is a thin dark line about 0.04 FW beyond the lip, slightly up: a constant faint smirk.
- White upper teeth with two small fangs (about 0.03 FW) in almost every open shape. Dusky pink tongue fills the lower half of the opening; the tongue does not move by itself.
- Width hardly changes, only the lower lip drops. Shapes change every 0.1-0.2 s. Upper lip darker (207/75/84) than lower (219/99/105).
- Not shown: no wide, round or pouting shapes, corners stay fixed.

## Eyes and expressions
- Blink (12.57 -> 12.60 s): open to fully closed in one 1/30 s step, closed at least 0.17 s. Closed eye = one thick lash crescent. Tracking gives about 5 blinks between 8.3 and 10.8 s, so it is not used as blink timing.
- Neutral, slightly haughty face throughout. No smile, anger, wink or shy face on this model.

## Body, arms, legs
- Upper body leans and shifts with the head. Chest is a small follow motion with its own two parameters; the teacher warns that the knitted ribbing limits it, and ribbing pieces must move together.
- Arms hang; legs are seen only as small stills. No poses, no hand gestures on the rigged model.

## Decorations
- Pendant travels about 0.5 FW against the chest and turns at the same times as the front locks (11.70 right, 12.00 left, 12.43 right). The small bell on the choker only about 0.1 FW: heavy/short parts swing little.
- Rule from the lesson: the gem and its cord are separate warps and must be lined up at every key, otherwise they part (10:42-11:07).
- Pearl gems under both eyes and between the brows (about 0.045 FW), forehead gem, bow with bell (bow 0.47 FW), lace straps.

## Outro loop (1004.6-1011.5 s), a DRAWN animation, not the rig
- Repeats about every 1.75 s: 0.35 s turn to the other side as wind-up (1007.10-1007.43), then a snap within one 1/15 s step into head tilt + wink + two peace signs (1007.50).
- Hair keeps swinging about 0.2 s after the snap. White flash and petal burst leave the winking eye, spread outward and are gone after about 0.45 s. Pose held about 0.55 s, return within 0.07 s.

## Not judged
- Sound. Physics tests at 456-486 s and 519-546 s were seen at 2 s steps plus single stills only, so the effect of length and acceleration on the motion was not timed.
- Sped-up parts (2:39, 3:39-4:15, 5:31-5:58, 12:45-13:08) at 2 s steps only.
- Lag between head and hair in frames: the head turn was too small to time cleanly.
- Two grabbed frames (814, 968.67 s) were an ad and 968.73 s was a wrong frame; not used.
