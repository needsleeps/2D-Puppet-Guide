> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 2H3xgBoypqA - easy mouth rigging + multiple forms (Live2D step-by-step lesson)

- Length 1634.8 s (27:15). A lesson, longer than 15 minutes, so NOT watched every 2 s.
- Read: all 218 lines of the automatic captions (with recognition errors) and the chapter list.
- Looked at: about 530 sheet cells. 0-32 s every 2 s; 42-1593 s at 8-10 s steps; dense parts: intro 0-3 s (15 fps), pop-up 24-26 s (10 fps), teeth/tongue keyforms 1364-1455 s (2-2.5 s), mouth scrub 1505-1519 s (0.4 s), moving test scene 1546-1567 s (0.4 s, part at 10 and 30 fps).
- fw = visible face width at cheek level, front view (285 px in `1550 s face neck large`). Sizes read by eye from stills: about +-0.01 fw on the mouth. Colours: 5x5 pixel averages from a compressed frame.
- Not in this clip: tongue out, cheek puff, mouth X. The speaker moves them to a later video. No head turn, tail or cat ears.

## 1. The mouth chart (most useful part)
Files: `050s_mouth-chart_open1.0-0.3_large.jpg`, `051s_mouth-chart_open0.1-0.0_large.jpg`
Two parameters, 4 x 4 = 16 hand-made shapes. Open keys sit at 0 / 0.1 / 0.3 / 1.0 (bunched near closed), form keys at -1 / -0.5 / 0 / +1. Speaker says 3 x 3 is enough for a simpler mouth.

Outer width x height in fw:
| open | form -1 (displeased) | -0.5 (narrow) | 0 (neutral) | +1 (smile) |
|---|---|---|---|---|
| 1.0 | .17 x .11, top edge dips in the middle | .13 x .15, tall oval | .155 x .12, dome | .18 x .13, flat top, V bottom |
| 0.3 | .18 x .065, crooked clenched teeth | .135 x .08, tongue fills it | .14 x .085 | .19 x .09, clenched grin |
| 0.1 | .13 x .035, teeth only | .13 x .045, teeth only | .115 x .055, teeth only | .155 x .07, grin |
| 0 | .195, wavy line | .15, wavy line | .205, nearly flat line | .22, curve |

What makes it look alive:
- Mouth gets NARROWER when it leaves closed: neutral .205 -> .115 -> .14 -> .155. Smile .22 -> .155 -> .19 -> .18.
- Opening goes mostly UP. Neutral, against the closed line: top edge up ~.08 fw, bottom edge down only ~.04 fw, corners up ~.01. The chin line does not visibly move in any cell (under ~.01 fw).
- Two shapes are crooked on purpose: form -1/open .3 (viewer-right side higher) and form +1/open .3 (viewer-right corner ~.02 fw above the left). They read as sneer and smirk.
- Order of what shows: teeth only at 0.1, teeth + tongue at 0.3 (or clenched teeth at both ends of form), dark cavity only near 1.0.

## 2. Mouth corners
- Closed line ends in round thick blobs, clearly thicker than the middle of the line. Corners above the middle: neutral ~.02 fw, smile ~.045 fw.
- Open mouth: the blob becomes a filled dark wedge pointing outward. The outline is thin at top and bottom, thick at the sides.
- Closed smile / neutral / frown side by side on the face: 675 / 686 / 694 s in `064-716 s skin-fangs closed-forms`. The change is small, yet it reads.

## 3. Teeth
Files: `1364-1396 s top-teeth keyforms`, `1398-1455 s teeth-tongue keyforms`
- Upper teeth are one white shape, no tooth lines. In open 1.0 neutral ~.03 fw tall, about 1/4 of the opening. Lower edge has a thin blue-grey line.
- The teeth's lower edge bends with the form: dips with the displeased lip, nearly flat for smile.
- Lower teeth show only as slivers at the lower corners or bottom when wide open, but meet the upper row at open 0.3 for the grin. A blue-grey line marks the bite.
- Speaker: real upper teeth stay fixed; moving them is a style choice, and this rig moves them.
- Skin fangs (64 s): two small fangs drawn over the closed lip line, near the outer thirds. Plan stated: visible when closed, gone when open, with inner fangs taking over. Hidden for the rest of the lesson, so the handover was NOT shown.

## 4. Tongue
- Flat rounded mound, no centre line, one tone. In open 1.0 neutral ~.05 fw tall, ~40 % of the opening. Grows to fill most of the opening at 0.3 for forms -0.5 and 0.
- Tongue and back teeth share one warp (1259-1267 s), so they move together. No tongue motion of its own in this clip.

## 5. Lower-lip tint and shine
- Under the mouth: peach soft patch about as wide as the mouth, a short pink line ~.045 fw below the lower lip, and two small white dots to the viewer's right.
- The patch follows the lower edge in every shape. It is clipped to the lower-lip skin and has its own warp (1140-1180 s).

## 6. Colours
skin #e5d0b9, cavity #a84b67, tongue #e68f8f, upper teeth #ece4e2, tint #f2ac89 fading to #f0c4a0. Lip outline sampled #9b4b4a but blurred by its thinness; by eye it is a darker wine brown. No pure black in the mouth.

## 7. How it is built
Files: `260-1068 s meshes lips-skin`, overviews
- Layers: top lip line, bottom lip line, top lip skin, bottom lip skin, 3 lipstick items, mouth interior, upper teeth, lower teeth, tongue + back teeth.
- Lip skins are face-coloured patches that hug the lines and HIDE the interior. All interior parts are clipped to the mouth shape.
- Line mesh: dense tight points along both edges plus a centre row, mirrored. Top and bottom line use the same art and mesh. Skin mesh: dense only at the lip edge, very sparse outside.
- Curve control in two levels: 3 points for the broad shape, 5 for detail.
- Order: lines open 0/1 -> forms -> in-betweens -> skins -> lipstick -> interior. Copy the nearest finished shape to a new key, then edit it.
- Checks: teeth poking out near corners (1210-1245 s, 1457-1490 s). Speaker scrubs both parameters together and fixes leaks between keys by tucking the nearest key.
- Zoom out to the whole face often; her first open shape sat too high (595-605 s).

## 8. Motion and timing (editor's random test scene, NOT speech or acting)
Files: `1549 s mouth-open-close 30fps`, `1548-1552 s mouth-eyes 10fps`
- One cycle: closed 1549.70-1549.77, opening from 1549.80, largest ~1549.97-1550.03, closed 1550.20. So ~0.2 s open, ~0.17 s close.
- No overshoot seen. Size eases near the peak over ~3 frames.
- Between open 0.1 and 0 the width jumps ~.105 -> .205 fw in one 1/30 s frame, a visible pop. For us: add a key near 0.04 or ease the last step.
- Corners, cheeks, chin and hair do not react to the mouth in this scene.
- Chibi pop-up 24.0-24.4 s: slides in from below in ~0.4 s, at most ~1 % overshoot, not certain.

## 9. Face around it
- Cheeks: large orange-peach blush under each eye plus a few short slanted hatch lines. They stay still while the mouth moves.
- Nose: tiny dot and a small white highlight.
- Neck, front and level only: width ~.33 fw, chin to collar at the centre ~.32 fw. It does not look long: a slanted darker shadow covers much of the upper half, collar and chain close it off, side hair frames it. No turned or chin-up angle, so it cannot answer the question for such angles.
- Hair: light grey with navy ends, braids at the sides, one dark curved strand over the crown. No hair motion in the test scene.
- Eyes: wide star highlight; lids and gaze run on random input, so no expression timing can be taken from them.

## Could not judge
- Exact in-between frames of keys that were edited in fast-forward (12:40-15:30, 17:20-18:40, 22:50-24:20): sampled every 2-10 s only.
- Bottom lip skin rigging is not in the recording.
- Tongue out, puffed cheeks, sideways mouth, real speech, head turn.
- Some cells were served at 360p, so fine line texture there is not reliable (`1549s_...`, `260-1068s_...`, `1550s_...`).
