> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# 【 Live2D Cubism Tutorial 】How to Make a Full-body 2D VTuber Model | For Beginners (2/10)
URL: https://www.youtube.com/watch?v=w7gDio_k5UM | page length 961 s, player 960.08 s, 60 fps

## How it was watched
- Lesson longer than 15 min (16:00). Full automatic captions read. Whole clip put on contact sheets at 1-2 s steps, at 480p-720p; key parts again at 1080p.
- About 950 frames looked at on sheets (estimate). About 5,000 more were stored in page memory with true frame times for measuring; those were not all looked at one by one.
- Labels on files named "overview" can be off by up to about 0.3 s (frames taken while playing). Close-up files (host, wink, lips, ear, bow, sleeve, wing) carry the real frame time.
- Short jumps in the sheets: 21.6-24 and 42.4-43.5 s were seen only from captions or neighbours.
- Numbers: template matching, 1280x720, error about 1 px, more when the head rotates. FW = outer lash to outer lash on the host, about 185 px, read by eye. Sizes are read by eye from enlarged stills.
- 90% is still Photoshop: art preparation, no rigging. Only the host avatar (0-82, 914-950 s) and the end card (950-960 s) move.

## Time map
0 host intro | 80 canvas size | 134 resolution | 190 how complex | 294 lips and hair pulled apart | 335 layers | 374 two ways to draw | 427 left/right names | 497 front-middle-back | 571 wing | 608 draw the unseen | 676 outfit toggle | 720 second model | 739 emotes | 755 stray pixels | 800 blend modes | 914 host | 950 end card

## Neck
Files 927.60s_neck_pose_A, 928.83s_neck_pose_B, 927-929s_head_lean_neck.
- Big lean, 927.6-928.8 s. Travel from start, x / y px: nose 79 / -20, choker 62 / -19, collarbone 58 / -17, pendant 64 / -18, screen-left (trailing) shoulder 54 / -34, cardigan button 47 / -20.
- As share of FW sideways: nose 43%, choker 34%, collarbone 31%, shoulder 29%, button 25%. A smooth chain, no step at the neck.
- Up-down the nose, choker and collarbone differ by 3 px at most (under 2% FW). So the neck does not get longer when the head goes up; chest and shoulders rise with it.
- Chin to collarbone, by eye: about 0.57-0.60 FW in both poses. The choker covers the middle, so little bare neck shows.
- Lag nose to choker or collarbone: 0-33 ms.
- The same in a small sway at 39.35-42.4 s: nose Y -4..8, choker Y -4..9.
- Suggestion (inference): at the bad angle, measure chin-to-collarbone / face width and compare with the front view. Over about 5% change = fault. Cure: pass 70-80% of the head's shift to the neck top and about 70% to collarbone and shoulders.

## Hair
- Fringe highlight moves about 1.3 x the nose (44 px range against 34), no lag: fringe is nearer than the face.
- Long front locks (39.35-42.4 s): x range 30 px / 28 px (16% FW), y 15-17 px. They start about 0.05-0.1 s late and then hold: at 40.55 s the nose is back at 0 while the curls are still at +10 and +14 px. Best overall match with 17-33 ms delay, but only r 0.82.
- The curls end below the bust and sway in front of the cardigan; back hair goes behind the shoulders. Clear depth.
- Construction (302, 310, 664-669 s): fringe = several big pieces; the lock is ONE full piece from root to curl, shown turned out by hand to about 45 deg (by eye). Skin and forehead are painted whole under it.
- Shades, RGB sampled at 39.35 s: crown 99/107/169 (violet), mid 115/160/202, highlight 147/216/230 (mint), back hair 103/125/168. So the hue shifts from violet root to cyan, not only lighter/darker. Highlight is a broken band with soft ends, plus thin light rim lines beside dark navy lines.

## Ears
- Height about 0.8 FW, width about 0.55 FW. Outer 52/90/133, darker than the hair; inside lilac fur over deep wine 103/44/75, painted as jagged tufts, ragged lower edge.
- Ear tips move with the fringe (x range 48 and 47 px, no lag). No own twitch seen in the measured part.
- 613-624 s: whole ear turned about its base from upright to nearly flat outwards (about 60 deg by eye). The author looks for what is missing: the head behind it is finished, and the ear root is drawn longer than visible.
- The second model (740 s) has long pale hairs that stick out past the outline of the ear.

## Tail
- Second model, 533-565 s: long dark tail with a big bow near the tip, behind the legs. Still picture only; no tail motion in this clip.

## Skin, shade, texture
- Sampled: chin 249/217/210, nose tip 249/204/189, cheek 219-228/175-179/171, shadow under nose 194/129/121, neck under chin 184/101/88, chest 224/172/158, shoulder 244/221/213.
- So the shadow is warm red-brown, not grey, and the cheek is redder than nose and chin. The chin-to-neck step is strong.
- Soft blended shading: separate light on nose tip, nose bridge, chin, shoulders. Red-brown outline on skin, navy outline on hair, wine outline on the pink clothes.
- Author's scale (190-333 s): flat anime with hard edges -> her half-painted style -> fully painted. More painted = many more layers.

## Mouth, corners, teeth, tongue
- Layers shown at 295-300 s: lip line with corner strokes, upper lip, lower lip, upper teeth with two fangs, tongue / inner mouth.
- Lips about 59 px wide (0.32 FW); with corner strokes about 71 px (0.38 FW). The corner is a thin dark line that ends in a dot and goes past the lip.
- Open: height about 42 px (0.23 FW). Closed: about 28 px (0.15 FW). In the open smile the corner is about 3-4 px (2% FW) higher than in the closed mouth.
- Rounder mouth at 39.98 s: about 51 px wide, 14% narrower.
- Speed (17 ms frames): open to shut 39.83 -> 39.87 = about 0.03 s; shut about 0.05 s; shut to open 39.92 -> 40.00 = about 0.08 s.
- The upper teeth stay with the upper lip; the lower lip carries the opening. First a white strip of teeth, then tongue. The tongue is two pink lobes with a middle line and small shine; it shows in every wide opening. It does not come out.

## Eyes, cheeks, expression
- Blink starts at 39.47, 40.50, 41.63, 42.04 s: about one a second (live tracking, too many for us). Shut for 0.19, about 0.35, 0.20 s. Closing takes 1-2 frames (open 41.60, slit 41.62, shut 41.65). Shut lid = thick black curve, wing stays.
- Eye layers (357 s): iris, pupil, white, round highlight, lash block, wing, lower line; the iris is a full ball below the lid.
- Small pearls below each eye and on the nose bridge, about 0.05 FW each, move with the face.
- No cheek deformation seen in the host. The blush is painted, wide and soft. On the second model (741 s) it runs over both cheeks and nose.
- Brows: thin, angular, hardly move. The host stays serious; no big change of mood.

## Body, arms, legs
- Shoulder line tilts with the lean: the trailing (screen-left) shoulder rises 34 px, collarbone 17 px. Head, neck, chest and shoulder all take part.
- Pendant follows the chest; its match is noisy, so no swing value.
- No arm, hand or leg motion by the host.

## Decorations and layers
- Front / middle / back (513-530 s): cuff = 1, hand = 2, dark inside of sleeve = 3. The hand is painted up to the wrist under the cuff.
- Skirt frill 543-547 s: lace apart from the skirt, line apart from colour, so lace does not smear when it bends.
- Bow 640-655 s: loops, knot and each tail are full pieces; tails turned about the knot to both sides, about 30 deg by eye. Second model's waist bow is five or six parts (736 s).
- Wing 573-584 s: membrane, finger bones, front edge and tattered rim are separate, joints overlap.
- Forehead gem complete under the fringe (703 s). Necklace cord complete under the pendant (673 s).
- Outfit toggle 685-694 s: cardigan off shows a finished top with straps and finished arms. Always dressed.
- Emote 740 s: red anger mark with white and red rim, about half a face width, at the hairline, own layer.
- Blend modes 818-866 s: normal, add (light), multiply (shade) only. Light and dark spots are placed locally, dark at root and tip.
- Clean stray pixels before the atlas (755-798 s). Canvas 6164 x 10795 px, 300 dpi.

## End card, drawn wink loop (950.6-958.7 s) - best acting in the clip
Files 950-958s_endcard_loop, 956-957s_wink_30ms, 956s_wink_17ms. Loop about 1.83 s (cuts back at 955.47 and 957.30).
- 0-0.73 s rest, small breathing.
- 0.73-1.0 s head turns away a little, hair swings first (about 6 drawings, 0.03-0.05 s each).
- 1.05-1.25 s head comes round and tilts, eye shuts, brow of the open eye goes up, both hands rise to V signs. The hand is in place in about 0.1 s.
- 1.20 s white flash at the closing eye, then stars and thin lines fly out and fade in about 0.35 s.
- Hair arrives about 0.15-0.2 s after the head and falls to rest by 1.45 s.
- Hold about 0.35-0.4 s, then a hard cut to rest. For us: ease back in 0.25 s instead.

## Could not judge
- Tail motion, leg and arm rigging, physics settings: not in this clip.
- Exact angles of ear, lock and bow tail: label too small, so by eye.
- Ear lag in the big lean: tracking failed there.
- Sound was off; the words come from captions only.
