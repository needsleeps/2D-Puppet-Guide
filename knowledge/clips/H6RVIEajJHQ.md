> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# H6RVIEajJHQ: [Live2D Tutorial] Ep 4 - Standard Face I : Eyes

Length 670 s in the player (page says 11:11 = 671 s), 1920x1080. Lesson shorter than 15 minutes, so the whole clip was sampled. English captions read in full.

## What was looked at
- 336 frames, one every 2 s, over the whole clip. Then closer series: about 890 frame views in total, roughly 750 different times (estimate, some times were viewed twice).
- Close series: 8-19 s, 19.5-29 s, 49.5-63 s, 125-127 s, 564-574 s, 655.5-670 s, at 4 to 15 frames per second. No series at 30 fps.
- Checked against the browser's own presented-frame time: 15.0-15.87 s, 566.6-568.1 s, 661.4-663.0 s. The other sheets rely on the seek only. One seek after a far jump did draw an old frame (the right half of 632s_wolf_hair_ear_large.jpg says 52 but shows 632: ignore it). In 661s_laugh_blink_checked and 015s_slow_blink_checked the first cell, marked "?", is also an old frame. In 661s, the cell "?662.57" is unconfirmed.
- Sizes were read by eye from the screenshots, error about 2-4 %. W = face width at eye height.
- Teacher's slider drags (125-143, 420-426, 566-574 s) are not acting: their speeds must not be used as acting data.

## Eye parts (the subject of the lesson)
Order from top to bottom, 7:06 and 7:19: lash spike, upper lash, lower lash, side lash, eyelid, catchlights, iris with pupil, eye white. Eyeshadow / coloured skin separate when present (7:30, 454-462 s).

| Measure | Value | Time |
|---|---|---|
| Eye width, lash tip to inner corner | 32 % W | 134 s |
| Eye height, lash top to lower line | 17 % W | 134 s |
| Iris width | 15 % W | 134 s |
| Painted iris, height : width | 1.3 : 1, full oval | 318 s |
| Full iris height against eye white height | about 1.4 times: most of the top is hidden | 308, 318 s |
| Iris width against eye white width | about 59 % | 308, 318 s |
| Pupil width | 24 % of iris | 262 s |
| Main catchlight / small catchlight | 17 % / 11 % of iris width | 262 s |
| Upper lash thickness, middle | about 25 % of iris width | 262 s |
| Shadow band on eye white | upper 30-45 % of the white, slanted | 308 s |

- Side lash and upper lash overlap; the side lash is painted on under the upper lash so no hole opens (3:28, 338-342 s).
- Iris and catchlights are clipped to the eye white, so gaze movement stays inside (6:19).
- Teacher: draw the lash bigger than looks needed, so it always covers the white (9:59).
- Teacher: a separate catchlight can move on its own (10:23).

## Shade, colour and texture of the eye (262 s, enlarged)
- Iris: dark red-brown upper half with a curved hard edge, orange lower half, pale peach rim at the bottom, and one light oval about one third of the iris width low in the middle.
- Dark outline round the iris. Pupil has a dark outside and a lighter wine-red inside.
- Main catchlight has a thin red fringe at lower right; the small one has a cyan fringe. This is what makes it sparkle.
- Upper lash is not flat black: near-black brown, faint lighter streak in the middle, dark red at the inner end.
- Side lash fades from black-brown through red to skin pink. Lower lash is one thin line, red outside to dark in the middle.
- Eyelid: thin red-brown fold line with a soft pink fill below it that fades towards the nose.
- Eye white has a flat grey-violet cast shadow.

## Closing the eye (7:48-9:26)
- Closed is a key of the open parameter. Only upper lash and lid stay visible; everything else hides behind the lash (6:51).
- Lash is bent with a deform path: about 4-6 path points, over a dense mesh (8:07, 8:13). Few mesh points give corners.
- Eye white is squeezed with its own warp to the lash shape (8:38). Lash spike follows the lash and turns with it: it points down on the downward closed curve (530, 568 s).
- TWO closed shapes: normal closed curves DOWN like a bowl (568.1 s), smile closed curves UP like an arch (566.6, 568.8 s). The path between them passes a nearly flat line (568.34 s).
- Closed lash (smile, 125.8 s): 87 % of the open eye width, about 4.6 % W thick. It lies about two thirds of the way down the open eye, not at the bottom.
- Lid fold line sinks and flattens when closed (534, 568 s), it does not vanish.

## Expressions
- Wide open (138.8 s): eye height +27 %; upper lash rises about 3 % W, lower edge drops about 2 % W. The top of the iris becomes visible.
- Small iris (142 s): iris shrinks to 57 % of its width, pupil and catchlights shrink along. Lids unchanged. Reads as shock.
- Brows did not move in either: those are bare sliders.
- 24.0-24.5 and 26.5 s: guest model lowers head with eyes closed or half closed and tilted brows; reads as calm and teasing. Too small on the sheet for exact brow values.

## Timed blinks (finished models, usable as acting)
| | Closing | Held | Opening |
|---|---|---|---|
| Wolf, slow haughty blink, 15.0-16.1 s | about 0.25 s | about 0.4-0.5 s | about 0.3 s, back to HALF open |
| End girl, laugh, 661.4-662.8 s | about 0.2 s | about 0.55 s | about 0.5 s, through a long half-open stage |

- Opening is not quicker than closing: in the laugh it takes about 2.5 times as long.
- Wolf: head keeps turning while the eyes are shut, and lids open on the new side. Good for a proud look away.
- After 662.4 s the girl keeps the lids half low while still smiling.

## Mouth, corners, tongue, teeth, cheeks
- The lesson does not teach these.
- End girl: mouth is already open at 661.37, before the lid falls (lid starts 661.5). Lead about 0.15 s or more.
- Open smile: wide flat top edge, round bottom, dark top band and large salmon tongue filling the lower half or more. No tooth row could be seen at this size.
- Mouth closes 663.8-664.1 s, about 0.3 s: height goes first, width stays, then a thin closed smile remains. Line is broken in the middle; corners are the strong part.
- Wolf 59.9-61.1 s: small mouth opening by slider.
- 618-626 s: guest girl has a small fang at one mouth end. Only a still.
- Cheeks: no cheek motion seen. Soft pink only round eye and nose.

## Hair
- Wolf (632 s large): grey-white hair with 4 clear levels: white, light grey, dark grey inside the strands, near-black tips. Light mint patches as reflected light, thin line of uneven weight. Long dark-edged locks lie over the eyes and shape the look.
- End girl (664-670 s): broad pink-white ring of light, cut into spikes, dark wine colour below. The ring stays with the crown while the head tilts.
- Outer tips swing out on the trailing side: clear at 662.4-663.1 s. Tip travel by eye about 5-8 % of head width. Exact delay and overshoot could not be measured.
- Mesh view at 52.7-55.1 s: hair is covered with very dense mesh, every lock has its own.

## Ears, tail
- Wolf ears: dark rim, pale inner fur painted as separate curved tufts, dark patch at the base, tufts overlapping the hair.
- 15.0-17.0 s: as the head turns to our right, the near ear and far ear change width and lean by different amounts; the far ear gets lower and flatter. No separate ear flick was seen.
- No tail in this clip.

## Body, decorations, effects
- End girl: side sway one full cycle in about 2.5 s, up and down in about 1.25 s, so two bounces for each sway (664.5-669.75 s, from 0.25 s steps, error about 0.25 s).
- Halo floats free of the head: tilts about 10-15 degrees each way, and more than the head. Gap to the hair changes a little. A cheap way to add life.
- Wolf enters by rising from below, 8.5-9.7 s, then settles by about 10 s; head turns while rising.
- Guest: dark dice-like earring hangs and swings with head turns, 18.2-28 s. Swing delay not measured.
- Wolf: hair ornament with gold tube and blue tassel. End girl: pale wing shapes behind.
- Arms and legs: no action to learn from.

## Eye styles shown (70-84, 576-612 s)
Four builds: big blue, narrow with eyeshadow, sharp yellow, round cartoon. The round one hides the eye by skin-coloured lid shapes, clipped, instead of a thick lash.

## Skin
- Hair shadow on the forehead is a flat pink shape with a sharp edge (96-142 s), a separate layer on the clean base face.
- Base face is painted fully without features, also under the hair (2:45-2:57).
- Guest, 454-462 s: eye socket shade is a soft brown patch, separate from lid line and lower wrinkle lines.

## Could not be judged
Tail, teeth, cheek puff, mouth corners as separate controls, arm and leg acting, exact hair and earring delay or overshoot, exact mesh counts.
