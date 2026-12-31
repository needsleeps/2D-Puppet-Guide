> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# H0x4tFA6Sno - Live2D Cubism Tutorial, How to Make a Full-body 2D VTuber Model, For Beginners (7/10)

- https://www.youtube.com/watch?v=H0x4tFA6Sno , 464 s, 1080p, watched muted with the full automatic captions read.
- Frames looked at: 246 for the whole clip (one per 1.8-1.9 s) + about 640 in detail sheets (steps 1/30 to 0.33 s, plus enlarged stills) = about 890.
- Kind of clip: lesson on the ANIMATOR (timeline, keyframes, curves, export). Nothing here teaches cutting or deformers. The useful movement is the host avatar talking, one short "cute sway" clip, and the hand-drawn wink loop in the credits.
- Sizes were read off saved sheets by eye or by a pixel count, so allow about +-10 %. "Face width" = visible skin width at cheek height.

## What the lesson says (time stamps)

| time | point |
|---|---|
| 0:31 | switch from modelling to animation mode; each new animation is its own file |
| 0:52-1:35 | target types: Unity, SDK, video, After Effects; can be changed later |
| 1:38-2:25 | scene size = model canvas size (1000 x 2000 here) |
| 2:26-3:05 | frame rate: she names 16-24 as usual for animation, 60 for games, and picks 60 |
| 3:19-4:25 | drop the model in; use your own parameters, not the basic scale / opacity / rotate. Shown at 253 s: a hat added later as an extra item with its own parameters |
| 4:25-5:10 | keyframes: eyes closed -> open, then mouth closed -> open smile |
| 5:13-6:12 | curve types: straight (called rigid), smooth (called much smoother), two step types (called jarring, only for a puppet-like mouth), bezier with handles (most control) |
| 6:26 | the finished cute sway clip |
| 6:38-7:15 | export as motion file, gif, stills or video |

## Movement 1: cute sway with blush (388-396 s, loop shown as a gif at 427-434 s)

Files: 388s_390s_sway_extremes_large, 389s/390s_sway_1-30s_a/b/c, 389s_sway_timecode_1-30s, 427s/430s_gif_playback_1-15s, 008s_394s_timeline_curves_large.

WARNING: at 389-391 s she drags the playhead by hand (the pointer travels with it), so video seconds there are not animation time. I used the frame number shown in the timeline. The ruler goes 0:24 -> 1:00 in steps of 6, so that clip is 30 fps.

- Keys visible on the two curves shown at 8.2 s: about frame 0, 15 and 23. One goes -3 -> 10 -> 3 (goes past, then settles), the other -8 -> 0 -> 4 (still rising). Which parameters these are could not be read.
- Head centre, share of head-with-hair width (63 px): frame 0 = 0, frame 15-18 = +22 %, frame 24 = +14 %. So it goes past and comes back by about one third of its travel.
- Order: frames 0-5 almost still, head tilted, eyes shut; frames 5-14 fast rise and eyes open; frames 15-24 settle.
- Back hair, left edge near the bottom: 79 px at frame 0 -> 71 at 15 -> 58 at 24. The head has peaked at frame 15 while the hair keeps swinging until about 24: delay about 9 frames = 0.3 s. Tip travel 21 px = 33 % of head width, larger than the head travel.
- The long back lock swings out past the arm to a gap of about a third of the head width, then ends up behind the body on the other side. It is one long smooth S-curve, never a stiff plank.
- Blush is animated with the pose: red pixel count about 15-20 at frames 0-7, 96 at frame 12, 130+ from frame 14. It appears WITH the eyes opening. It is a strong soft band across both cheeks AND the nose bridge, right under the eyes, about 70 % of face width and 20 % high, clearly redder than the skin.
- In the gif (real playback): tilt to upright about 0.4 s (430.15 -> 430.55), slow drift and hold about 1.1 s, about 1.5 s in all.
- The chest and sleeves shift a little with the body; arms stay in the same pose. The gif viewer goes blank between loops, so the loop join could not be judged.

## Movement 2: host avatar talking (0-4.5, 11-19, 28-31, 446-454 s)

Files: 016s_blink_mouth_1-30s, 452s_mouth_1-15s, 446s_head_brow_1-15s, 453s_goodbye_tilt_1-20s, 002s_mouth_shapes_large, 002s_452s_face_large. Looks like live tracking, so timing is irregular in a natural way.

- Blink at 16.90 s in 1/30 steps: open, SHUT, shut, shut, half, open. Shuts within one frame, stays shut 3 frames (0.1 s), opens over 2 frames. Closed eye = one thick black curved lash line with a wing at the outer end, sagging lower than the open upper lid.
- Blinks seen at about 11.0, 13.25, 14.75, 15.5, 17.0, 18.0, 18.5 s: gaps of 0.5 to 2.25 s, never regular (0.25 s sampling, some could be missed).
- Goodbye tilt 453.65-454.25: eyes begin to close at 453.70, head starts moving 453.80, mouth opens to a smile 453.90, head arrives about 454.05, eyes open 454.10. Eyes shut about 0.35 s, so the big move happens behind closed eyes. Head tilts about 15 degrees by eye; the locks on the side it leaves are pulled out into long diagonals.
- Brows move separately from each other: at 446.85-447.1 one brow is clearly raised while the other is flat. Gives a confident look at once.

### Mouth, corners, teeth, tongue
- Closed mouth: 37 % of face width, 16 % high, painted full lips in coral red with a darker parting line.
- Thin dark corner lines run past the lips on both sides: total with lines about 45 % of face width. They curl UP even when the mouth is neutral, so the resting face has a faint smirk.
- Open talking mouth: width stays about 39 %, height grows 16 -> 24 %. She opens mostly downwards.
- Upper teeth: one white band with two small fangs, each about 4 % of face width, inside the mouth and overlapping the lower lip a little. Lower teeth not seen.
- Tongue: only a slightly lighter red shape under the teeth at 16.80 s. No own movement seen.
- Smile at 454.1 s: corners up and out, the upper lip line becomes a shallow V, the lower lip a deep U, teeth band follows the lip.
- Speech rhythm 17.10-17.57 s: open 17.23, closed 17.40, open again 17.53: about 0.3 s per open-close-open, with in-between shapes in each 1/30 frame.

## Movement 3: hand-drawn wink in the credits (455-464 s)

Files: 457s_outro_wink_1-30s, 454s_outro_wink_0.33s. Drawn animation, not Live2D, but the best acting in the clip.

- Loop about 1.8 s. In 1/30 steps from 457.10:
  - 457.13-457.43: anticipation, head turns AWAY and up, hair swings the other way (0.3 s)
  - 457.43-457.53: snap to the other side, head drops and tilts, one eye shuts, both hands come up in V signs (0.1 s, about 3 frames)
  - 457.50-457.70: white star burst out of the winking eye, flies outwards and fades (0.2-0.3 s, stars and thin rays)
  - 457.53-457.73: front hair still sweeps across the chest and swings back; it settles 0.2 s after the head has stopped
  - 457.73-458.10: hold (0.4 s)
  - 458.13: back to neutral in one frame
- Wink: closed eye is an upward curve with short lashes, its brow comes down, the smile gets wider.

## Look of the model

- Hair: teal blue with violet at the crown, dark navy line, at least four depths: fringe, side locks to the chest with a curled hook at the end, back mass, and long inner back hair carrying a STAR pattern (white dots on navy) that only shows in the gaps. Highlights are broken pale-cyan patches in one band across the fringe plus thin lines along single locks. A few thin strands cross the gaps.
- One large fringe piece sweeps over one brow and touches the eye; brows are drawn over the hair.
- Ears: about 88 % of face width high, wide apart, dark teal back, wine-red inside with streaked pale lilac fur tufts spilling over the edge. While talking they move with the head; no separate twitch seen.
- Tail: long, same colours as the hair, hangs behind the legs and curls around the ankles with a small pink bow (33.6 s). No tail movement shown.
- Skin: warm peach. Reddish brown lines instead of black, reddish shade under the chin, on the sides of the thighs and at hands and knees; nose has a painted bridge shade and a warm tip. Two pearl dots under each eye and one between the brows.
- Decoration: choker with a large pink bow, lace edge and bell; second necklace with a blue stone; bows behind the ears; ribbed cardigan edge, lace top, pleated skirt, diamond-lace stockings. Small textures (ribs, lace, diamonds) do much of the "rich" look.
- The red vertical lines on chin, shoulders and skirt in the EDITOR views are handles of the program, not part of the drawing (they are missing in the finished avatar).
- 12-13 s, a game (large bunny hood, hand puppet): only a small sway in about 1 s, with the puppet moving on its own against the girl. Good idea: a prop with its own timing.

## Not judged

- Tail, ears, legs and fingers in motion: not shown.
- Exact parameter values: text too small or blurred. Which curves belong to which parameter is unknown.
- Sound and voice were off, so lip sync against sound was not checked.
- The first 0-5 s and 5-9 s detail sheets stopped early (files ending in _part): 28.8-31 s and 9-10.5 s were only seen at 1.9 s steps.
- The editor smile at 303-305 s is blurred by video compression; only the end poses are clear.
- Menu, dialog and file parts were seen in the overview sheets only.
