---
name: puppet-frame-compare
description: Compare a 2D puppet with a reference clip, or an old build with a new one, frame by frame, at equal face width, same event, crop and page state, with measured gain, lag, overshoot and changed tiles. Holds tested scripts for comparison sheets, follow-through numbers and contact sheets, plus the picture sizes at which faults can be seen. Use to learn from reference videos, to prove a before/after fix, to check a rig under a real mouse drag, or when a test says "fine" and the owner still sees the fault.
---

# Frame-by-frame comparison

Finding and measuring a clip in the browser: `puppet-study-first`. Judging many acts with several agents: `puppet-review-team`. Publishing gate: `puppet-work-method`.

- `references/sheets-and-tools.md` sheet layouts, sizes in px per 100 units, chance table, MiraZ render tools and their limits. **Read before making a sheet of MiraZ.**
- `scripts/rows.py` clip / before / after under each other, scaled to the same face width.
- `scripts/gainlag.py` gain, lag, fit, overshoot, rise and settle time from tracked points.
- `scripts/sheet.py` plain contact sheet of files.
- `puppet-work-method/scripts/tilediff.py` changed places between two pictures of one moment.
- Python with pillow and numpy.

## A. Puppet against clip

1. Take the real frame rate of the clip. Find cuts, zooms, freezes, flashes first; camera movement of the edit is not movement of the rig.
2. Overview at 1 picture per second -> 0.067-0.1 s over the move -> every source frame at start, turning point, landing.
3. Track nose, collar, near ear, far ear, one hair tip, one hand, one shoe. Subtract the collar for the head, the shoe for the camera. Divide by face width. Look at the track drawn on 5 frames before using it. Hair texture and parts that change shape cannot be tracked: read them by hand.
4. Film the puppet doing the same kind of move at the clip's frame rate. Track the same points.
5. Run `gainlag.py` on both and put the two print-outs side by side. Do not quote a gain or lag with fit under .9.
6. Align by **event** (lids shut, nose crosses the middle, hand lands), never by frame number.
7. `rows.py`: row 1 clip, row 2 before, row 3 after, equal face width, 4-5 columns. Then a second sheet, enlarged, of the one part in question.
8. Judge head and neck with the hair hidden first, then with hair at the same angle.

## B. Before against after

1. **The before picture must show the known fault.** If both rows look alike, stop: the tool may load new data into the old page, or the crop misses the place. This happened once.
2. Same page state: seed and clock fixed BEFORE the page loads (code in `puppet-work-method/references/checks.md`, section 3). Then 15 of 15 pictures repeat within 2 of 255. Seeding after the load leaves .8-3.4 % of the pixels different by itself.
3. Same act order in both pages, or a new page per act: springs remember what came before.
4. Compare by tile, not by the whole picture: a hole of 80 units is .0097 % of the picture, 15 % of its worst 20 px tile. A tile above 5 % is a question ("was this meant?"), not a fault.
5. Delete the old output first and join the steps with `&&`. After a crashed render the old picture was judged as new.
6. Show the crop, then the whole figure, then the same place on the other side, other outfits, other hairstyles, seated.
7. Watch it once as film at full speed. Films looked at with 3 and 6 pictures per second hid jolts of one frame.

## C. Real drag

Scripted poses do not replace a real pointer drag: slow and fast through the middle, all corners, release in the middle of a move, two figures at once on a touch page. Write down page errors, broken numbers, frame time. Blinks fall at other times in every run: align by event.

## Numbers that decide what to look at

| Check | Look at it when | Status |
|---|---|---|
| Sideways or vertical jump of a part between two frames, third difference | above 8 units | used on MiraZ; read the caution about divisors in the tool list |
| Arm jump in one frame | above 60 units | used |
| Foot slide while planted | above 60 units; people see it from about 21 mm = 95 units | tool limit; second value from literature |
| Wrist | sideways past 20 deg to the thumb or 30 to the little finger; fold past 60 | limits of `puppet-body-acting`. `anatrep.py` counts later: its text says 25/40 and 70/80, its code uses 42 both ways for flat hands and 75 for side-view hands |
| Hand turns over | more than 40 deg in one frame | suggestion, no tool yet |
| Trunk parts all move as one plate (chest, waist, hem gain 1.0 to each other, lag 0) | gains nearer than 5 % | suggestion; clips show .5-.85 of the head for the chest in turns, about 1.0 in wide sways |

Numbers pick the frames. Pictures give the verdict. A number that passes does not prove that it looks good.

## What to write under the result

MEASURED, SEEN or GUESS on every line. Which seconds and outfits were looked at, at which size (px per 100 units). What was not looked at. "Waits for the owner" for everything that is taste.

Reference clips stay on the machine. Learn movement from them, never copy the drawing.
