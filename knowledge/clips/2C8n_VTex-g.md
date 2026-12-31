> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Why live2D rig is so expensive? #live2d #vtuber #shorts

https://www.youtube.com/watch?v=2C8n_VTex-g  | length 18.06 s | 1072x1920, 30 fps

**Frames looked at: 540 (0.00-17.97 s, every frame).** Frames were cached with the timestamp of the video frame itself, then laid out in sheets. The very last frame (18.0 s) was not seen. The blink (0-3.83 s) was seen at 1/30 s steps.
An earlier pass by seeking gave stale pictures with wrong times; it was thrown away and none of it is in this folder.

## What the clip is
One LEFT eye only, blonde hair in front of it, purple-pink iris.
- 0.00-3.83 s: close-up, three blinks with physics running.
- 3.87-18 s: the rigger drags 11 sliders one at a time, by hand, to both ends. Slider list on screen: lash ph, lash ph2, eye y 2, iris size, pup size, blink, iris delay, hl ph, hl ph 2, hl ph 3, hl ph 4 (all "l" = left eye).
There is no mouth, tongue, teeth, ear, tail, body, arm, leg, or whole face in the clip.

Units: "px" = px of the 1072-wide frame. Parameter section: iris 303 px wide at rest, eye opening about 470 px (iris = about 64 % of it). Close-up section: iris 526 px at rest. Read by eye off a 100 px ruler, so +-5 px (small parts +-10 %). No share of face width possible: the face is never whole in frame.
Slider values were read from the red dot on the slider, +-0.05. In that section the speed is the rigger's hand, NOT physics timing.

## The blink (0-3.83 s) - the most useful part
| | start closing | closed | starts opening | fully up |
|---|---|---|---|---|
| 1 | 0.07 | 0.43 | 0.70 | 1.07-1.10 |
| 2 | 1.17 | 1.43 | 1.73 | 2.07-2.13 |
| 3 | 2.20 | 2.47 | 2.73 | 3.10-3.17 |

- Closing 0.27-0.36 s, held shut about 0.25 s, opening 0.34-0.40 s. These are slow show blinks.
- Lid travel (small shine on the lash as marker): about 540 px = about 1.0x iris width.
- **Iris gets wider while closing**: 569 px at 0.17 s = 1.08x rest.
- **Iris is small when the lid opens and grows back**: 358 px at 0.97 s = 0.68x; 446 px at 1.10 s = 0.85x; third blink 0.68x at 2.97 s, about 0.92-0.94x at 3.1-3.8 s. So full size is reached about 0.15-0.2 s after the lid.
- **Pupil answers later than the iris**: 108 px at rest and at 0.97 s, 139 px (+28 %) at 3.43 s, back to about 100 px by 3.83 s. That is a soft swell about 0.3 s after the eye is open.
- **Highlights answer last**: bunny highlight 1.2x and tilted about 20-30 deg at 0.97 / 2.97 s, 0.7x at 3.43 s, about 1.1x at 3.83 s: one overshoot each way, still moving 0.7 s after the lid stopped. A red dot flies outside the iris over the white (0.83-1.10, 2.80-3.13 s). The big white top light is absent right after opening, slides in from under the lid at 3.20-3.27 s and drifts right then left until 3.83 s.
- **Lash spikes lag the lid**: when the lid lands (0.43 s) the spikes still trail; they fold down over the next 0.10-0.17 s (0.50-0.60 s). On opening they lie flat (0.83-1.00 s) and stand up only at 1.07-1.13 s.
- Closed eye is a thick downward bow, lash band about 110-130 px at the middle, with 3-4 spikes hanging at the outer end and the double-lid line turning from an arch into a shallow S about 130-150 px above it.
- Forehead hair tips and the eye sink about 40-60 px together over blinks 1-3 and rise again by 3.4 s: looks like a small head nod with the blink. The outer side lock hardly moves. (Head motion is my reading; the head is not in view.)

## Sliders (3.87-17.3 s)
| slider | time | low end | high end |
|---|---|---|---|
| lash ph | 4.40-5.23 | whole lash band bends: inner tip down about 150 px, middle down 33 px, outer spike down 73 and out 38 px | outer spike up 40, in 24 px; lid line lifts |
| lash ph2 | 5.83-6.83 | only the spikes: lie flat, pointing out | spikes stand up. Lower lashes fan as well |
| eye y 2 | 7.17-7.90 | upper lid down about 130 px, lower lid +14 | upper lid up about 120 px, lower lid up 30 px. Iris does not move |
| iris size | 8.37-9.17 | 192 px = 0.63x | 426 px = 1.41x, edge goes soft. Pupil and highlights keep size and place |
| pup size | 9.57-10.20 | about 20 px = 0.3x (a dot) | 178x244 px = 2.6x, soft edge |
| blink (physics) | 10.60-11.20 | upper lid down as eye y 2 | upper lid up about 120 AND lower lid up about 125 px: the whole opening shifts up |
| iris delay | 11.57-12.27 | outer ring and dark top slide down about 75 px, white shows above | slides up about 97 px, white shows below. Pupil and highlights stay: reads as depth |
| hl ph | 12.73-13.50 | tiny dots round the pupil move and fade | same, other way. Very subtle |
| hl ph 2 | 14.10-15.03 | big white lights and dots travel round the iris rim, some over the white of the eye | same, other way |
| hl ph 3 | 15.27-16.13 | bunny moves out 30, up 55 px and tilts; faint lower bunny goes 70 left, 130 up | bunny moves in 50 px; lower bunny 80 right, 115 up; the pink light and lower white light swell about 2x |
| hl ph 4 | 16.40-17.23 | lights shrink: bunny 50 -> 24 px = 0.5x | bunny 104 px = 2.1x, with ears skewed in a wave |

So one eye uses at least 11 inputs, 4 of them only for highlights.

## Hair
Front lock is about 60 % see-through where it crosses the lash: lash colour turns from #2c1726 to #ab857f, so the eye stays readable. Thin dark-pink outline, flat light fill #efd6c2 / #f9e4c9, faint second tone inside. Motion: see blink; no free hair swing shown.

## Skin and shade
Skin near-white #fef5f0 to cheek pink #fcdad1 / #ffe0db, a wide soft fade with no edge. Lid fold and inner corner have a soft pink glow around the line. White of the eye is not white in shade: lilac #c0b4ca with a sharp lower edge and a thin peach line under it; this shade follows the lid in every blink.

## Texture (eye)
Iris from outside in: rim that goes dark violet at the top to pink #de8bb1 at the bottom, dark navy top shade, wine-violet upper half #5e3452 with crossed thin strokes, a curved step across the middle, mid #a86f9c, glowing pink bottom (about #fed0dd, near a highlight), a thin inner ring, brown pupil #65444f with darker edge. At least 10 separate lights. Lash is not black: #2c1726 in the middle, brown strands to red #5f3038 at the inner end, red #753938 at the outer end.

## Cheeks
Only the blush under the eye is in frame. I saw no cheek deformation in the blinks.

## Decorations and effects
Two bunny lights (one solid with dark outline, one see-through at the bottom) used as the character's own mark. No particles, no screen effects apart from the title text.

## Expressions
None. Blinks only.

## Could not judge
- Mouth corners, tongue, teeth, ears, tail, body, arms, legs, poses, hairstyle: not in the clip.
- Physics settings (length, damping, input weights): not shown. Only the result is measured.
- Whether the right eye mirrors this, and how it links to head turn.
- Sound was muted; captions say little ("This is why live2d rig costs so much").

## Ideas for our eye
1. Chain the delays: lid -> lash band -> spikes (+0.1-0.17 s) -> iris size (+0.15-0.2 s) -> pupil (+0.3 s) -> lights (up to +0.7 s, one overshoot).
2. Iris 1.08x on closing, 0.68x at opening, then back.
3. Separate lights into 3-4 groups: orbit, slide+tilt, scale 0.5-2.1x, twinkle.
4. Slide the iris ring against pupil and lights for depth.
5. Lash as three parts: band, spikes, lower lashes; wine-brown ends.
