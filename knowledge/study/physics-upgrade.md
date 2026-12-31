> บันทึกศึกษาเดิม (ภาษาอังกฤษ/ไทย) คัดลอกและตัดข้อมูลส่วนตัวออก ชื่อไฟล์ภาพ แผ่นเฟรม และโฟลเดอร์ที่กล่าวถึงไม่ได้รวมอยู่ในชุดนี้ ค่าต่างๆ เป็นค่าจาก ณ เวลาที่ศึกษา

# Soft body physics: study and upgrade plan (an earlier round)

Scope: hair, ears, ribbons, jewels, sleeves, skirts, coat tails, breathing. Study only, the engine was not changed.
Labels: MEASURED = tracked or read frame by frame. SEEN = looked at only. REPORTED = text of a page or settings shown in a lesson. CHOSEN = my design value. HYPOTHESIS = fits the evidence, not proved.
Units: 45 u = 1 cm. "f" = frame at 30 per second. Pictures and scripts: `<PROJECT>/work/physics/` (qa/s_*.png, probe.cjs film strips, trace.cjs step test, hem.cjs hem / wind / response test, roll.cjs, proto.py).

## 0. The five findings that matter

1. **The present chains amplify.** A 0.4 s move makes the tip lag by 66-90 u and then swing 121-196 u the other way, 1.3 to 2.2 times the lag. Then it swings back almost as far (-99, -156). Good models return 5-50 % and calm down. Cause, from the code: every node hangs on a spring from the node above (`tx=q[i-1]+dx`), so 9 to 17 weakly damped springs are in series and each one adds gain.
2. **The hem really tears at landing.** One hem point stands 286 u (6.4 cm, o_rofan) or 334 u (7.4 cm, o_mint) away from the line of its neighbours, 0.35-0.50 s after landing (landing about 0.60 s into the act), for about 0.2 s. See qa/s_spike_zoom.png: a notch in the middle of the mint hem with two sharp points.
3. **The skirt follows the tilt of the HEAD.** `physics()` gives `ang=P.roll` to every chain with `root` and `hang`; skirts have both. With the body still, head roll 14 degrees moves the hem 260 u (o_rofan), 136 u (o_navy), 66 u (o_school), to the opposite side for opposite roll. This is a bug, one line, big gain.
4. **Wind is invisible.** Wind on or off changes the range of the hem and lock tips by only 1-37 u, mostly about 25 u (0.5 cm).
5. **The knee has no effect on cloth.** In step_on_box and stomp the boot lifts and the skirt front does not change (qa/s_step.png).

## 1. What was watched

YouTube in Chrome, own tab, 1080p unless noted. Whole clip as contact sheet, then dense windows.

| id | what | windows seen closely | use |
|---|---|---|---|
| iMWmL0BmHhA | JP lesson, long skirt deform and physics (きぬたまゆ, 14:24) | 290-740 settings, 749.8-754.8 result tracked | best reference for skirts |
| oMHhDZH-gUQ | JP lesson, hair physics (ひものちゃんねる, 17:43) | 640-1000 pendulum tables | numbers |
| FdrnsmDNOwY | EN hand animation, hair in wind (4:23) | 80-216 | S-curve rule |
| d2gPdu9HRSo | JP pro animator, hair in wind (3:15) | overview, captions only partly readable | wind as air volumes |
| jIMtXIVMh40 | EN, dress walk cycle (11:37, 720p) | 20.0-22.3 | legs push cloth |
| DR4X0oWCloU | finished model IRONMOUSE 8th, by 2wintails, long twin tails | 37.0-40.9 | drop and settle |
| 78OeU90KI9o | finished model by Claire that jumps, coat and skirt | 55.6-58.1, 63.8-66.3 | jump and landing |
| Wr6zzNwW0fs | finished model Synna Moonveil, painted adult woman, tiered dress, necklace | 6.6-11.2, 12.4-17.6 tracked | layers, pendant |
| HQQrnsfwlLw | finished model けろりん, bob, coat, tassels (猫月みらい) | 28.5-33.5 tracked | bob |
| 88yTMD5MGKI | finished model, cat ears, ringlets (AruruSeria) | 19.6-22.2 | curls, ears |
| uOi-hrj8Ey4 | finished model 透々ルチカ, very long tails | 43.0-46.2 | tails, seen only |
| Vx5X7y2LaA8 | real floor length hair, 720p upright | 43-51.5 and 72-83 measured | real hair |
| JzDjo85PLsU | real ballgown runway, 4K source | 347.5-353.5 tracked, 138.5-139.8 | real dress |
| 6KQZQZqxVBI, oIl1gcTdZ0w | slow motion hair flip, slow motion gown | overview only; true speed unknown, so no periods used | look only |

Opened but not useful: wn4EDAIsjZI (hands hold the hair), diMYTo-yxTs (too small), G8Veye-N0A4 (walk without a skirt).
Older notes used: clip notes not included in this pack, bilibili.md, body-motion.md.

## 2. Measurements

Error: time +/- 1 f (0.03 s). Position +/- 2 px of a 960 px wide frame. Tracks scored below 0.6 were not used.

### 2.1 Skirt in the lesson, body swung side to side (iMWmL0BmHhA 750-754.5) MEASURED
- Waist: right 750.33, left 750.90, right 751.43, left 752.00, right 752.53. Period 1.1 s, width 22 px.
- Apron ruffle: right 751.83 and 752.83, left 751.33 and 752.40. It comes 0.30-0.40 s (9-12 f) after the waist. Width 43 px, **2 times the waist**.
- The hem corner on the trailing side rises 23 px, 7 % of the ruffle width (about 325 px). So the bell TILTS, it does not only slide.
- Black under-skirt and sash show a different angle from the apron at the same moment. SEEN.
- Settings on screen, REPORTED: four separate groups, side sway 4 pendulums, mobility 0.88 / 0.84 / 0.82 / 0.80; side fluff 2 pendulums 0.70 / 0.65; up-down sway 0.85 / 0.83 / 0.82 / 0.80; up-down fluff 0.80 / 0.75. Length 10, reaction 1, convergence 1. Every ruffle has its own deformer.

### 2.2 Hair settings in the lesson (oMHhDZH-gUQ 700-845) REPORTED
Length 10 / 9 / 8 / 8, mobility 0.93 / 0.91 / 0.90 / 0.90, reaction 1.05 / 1.0 / 0.95 / 0.90, convergence 1.0 / 0.95 / 0.90 / 0.85. The advice on screen is to make the values smaller step by step toward the tip and set the length from the hair length. Live2D manual: mobility 0.7-0.99, convergence 1 is the baseline, https://docs.live2d.com/en/cubism-editor-manual/physical-operation-setting/

### 2.3 Real hair, a wave runs down (Vx5X7y2LaA8 75.8-79.6) MEASURED
- Head shaken with period 0.60 s. Upper back row peaks right at 75.83, 76.43, 77.03, 77.63, 78.23, 78.82, 79.42.
- One wave followed down: 78.82, 78.92, 78.95, 79.10, 79.22 over 0.32 of the picture height. That is 0.40 s over roughly 75 cm, **about 1.9 m/s or 8500 u/s** (length error 15 %, hair near the floor left out).
- For MiraZ: side lock 2080 u gives 0.24 s (7 f), back hair 4356 u gives 0.51 s (15 f).
- Hair thrown to one side and let go: tip right 44.70, left 45.43. Half swing 0.73 s, period about 1.46 s for floor length hair. One sample, started by a hand.
- Calculated for a flexible string: f = 1.2 sqrt(g/L) / 2 pi, https://fermatslibrary.com/s/ponytail-motion . 25 cm gives 0.84 s, 46 cm 1.13 s, 97 cm 1.65 s. The real hair above was about 25 % quicker than this. Drawn models are quicker still.

### 2.4 Finished models
- Twin tails after a drop (DR4X0oWCloU): widest about 37.3, narrowest 37.84-37.88, wide again about 38.5. Half swing 0.55-0.65 s, period **1.1-1.3 s**. MEASURED by eye, +/- 0.07 s. The curl at the tip points inward at 38.04 and has turned outward by 38.37: the tip answers after the length of the tail. No node is ever sharp.
- Earlier notes, same method: side lock 0.67 s, bun 0.80 s, bow knot 0.87 s, long ribbon 1.05 s, damping ratio 0.2-0.3 (0.05-0.2 ribbon). Second reading: one return of 5-13 %.
- Bob (HQQrnsfwlLw): side tips turn with the face within 2-4 f, no ringing above 5 px (1.5 % of face width) while the head rests at 32.1-32.6. A bob is almost rigid. MEASURED, short window.
- Pendant (Wr6zzNwW0fs 12.4-15): peaks 13.73 and 14.27, neck 13.70 and 14.27. Delay 0-1 f, travel 44 px for 67 px of the neck. It lies on the chest: small, not a swinging pendulum. The curl beside it travels 80 px. MEASURED.
- Tiered dress (same, 6.6-10.5): side peaks of upper and lower tier are 0-3 f apart. Layers are close in time in calm motion; the difference is in angle and size. MEASURED, lower tier vertical track noisy.
- Cat ears (88yTMD5MGKI): fold and spring separately from the head. SEEN.

### 2.5 Jump and landing (78OeU90KI9o, 64.70-65.50) MEASURED at 1 f
- Leaves the floor 64.77, top about 64.90, lands 65.10. In the air 0.33 s.
- Coat hem opens from 64.80, widest 64.90-65.03, closed again by 65.13-65.20. By eye 20-30 % wider at most.
- Skirt and coat sink a little LOWER than rest at 65.20-65.26 and are home at 65.40-65.46. So: open in the air, one soft dip 0.10-0.15 s after landing, still after 0.35 s. The hem stays one smooth line all the time.

### 2.6 Real ballgown walking to the camera (JzDjo85PLsU 347.5-353.5) MEASURED
- Step 0.70 s (8 steps). The bell rocks as one body: hem centre moves 34 px for 25 px of the waist, 1.4 times. Side lag not usable (-2 to +8 f).
- With every step the front of the hem goes up and down 12-14 px of a figure about 390 px high, **5-6 cm**, camera perspective included.
- Narrow gown (138.5-139.8): each foot kicks out the front hem; the pleated cape opens and closes in long smooth folds. SEEN.

### 2.7 Lessons in words
- Wind: draw an S. The root is pushed first, the bend travels to the tip, the tip still goes the old way while the root goes the new way. Keep the length, let the bend move. Locks of one tuft are offset copies, not the same line (FdrnsmDNOwY). SEEN.
- Dress walk: the leg pushes from inside; the cloth bulges at thigh and knee first, the hem follows, then falls behind the leg (jIMtXIVMh40 20.4-20.8). SEEN.

## 3. The present model, tested

Head turn 0 to 30 degrees in 0.4 s, wind off. Tip relative to root, u at frame (60 per second). MEASURED with trace.cjs.

| chain | lag | first swing | second | under 5 % after |
|---|---|---|---|---|
| master side lock | -66 @24 | +121 @42 | -99 @56 | 1.95 s |
| s_braid side | -79 @24 | +162 @42 | -117 @57 | 1.98 s |
| s_wave side | -69 | +118 @58 | -47 | 2.1 s |
| s_hime back | -44 | +117 @78 | -38 | 2.75 s |
| s_bob side | -62 | +75 @38 | -58 @50 | 1.55 s |
| master bow | +46 | -91, +94 | -46 | 2.1 s |
| skirt middle, hip shift 90 u, body | -90 | +185 @43 | -156 @60 | 2.2 s |
| same, o_hunter coat | -90 | +196 @40 | -179 @55 | 2.0 s |
| same, o_azure | -90 | +194 @46 | -171 @63 | 2.3 s |

- The swing period is 0.45-0.65 s even for a hem of 4899 u (109 cm). It should be 1.0-1.25 s. Too quick is what makes heavy velvet look like paper.
- Response of the o_navy hem to a waist moved 40 u: 1.7 times at 0.5 Hz, 3.8 at 0.9 Hz, 5.5 at 1.4 Hz, 6.6 at 1.8 Hz. It grows with speed. References: 1.4 (real) to 2.0 (lesson) near 0.9 Hz. Any fast act whips the hem.
- Idle: hem tips wander over 250-390 u in 10 s with wind off (5-9 cm). Part of it is finding 3. Too much for a lady standing still.
- Largest joint kink in a jump: 10-13 degrees long skirts, 17-26 degrees short skirts.
- Cost now: 0.86 ms per step on the test machine, 122 chains built, 1350 nodes. There is room.

What the pictures say (qa/s_shake, s_head, s_jump_long, s_land, s_arm, s_wind, s_step, s_looks; outfits rofan azure navy school noel mint knit hunter noir grey body, all 7 hair styles, lights none moon window sunset drama):
- Good: roots hold, no seams between strips, the bangs are calm, the resting shapes are beautiful, skirt outlines are smooth in slow sway.
- In the air the skirt keeps almost the same bell; it does not open. The landing has no dip that reads as weight, then the hem tears.
- Hair of all lengths swings with one tempo. Bob, braid and long wave have the same accent. Braids bend like flat ribbon.
- Capes, layered ruffles, puffed sleeves and epaulette cords are glued to the arm or chest. After a fast arm lift they stop dead with the arm.
- Neck bows, bow tails, pearls, brooches: rigid.
- Hair passes over the shoulder and raised sleeve without being moved, laid down or lifted.
- The hem also tears without a jump: o_azure, 1.0 s into twirl_ask_look, a sharp point hangs from the hem centre. At rest and at 0.5 s and 1.5 s it is not there (qa/s_azure_rest.png, s_azure_hem.png), so it is motion, not a fault in the art. In the three tears looked at (mint, rofan, azure) the place is the MIDDLE of the hem, near chain 4 of 0-8.

HYPOTHESIS for the tear: chains share nothing sideways, and the length limit 0.93-1.05 pushes a compressed chain left or right as chance decides, so neighbours buckle to different sides. The middle chain hangs straight down, so it has no natural side to fold to. Proof needed: switch the limit off, or tie neighbours, and compare the bump in hem.cjs.

## 4. The law to build

Replace the series of springs by **one spring per node on a delayed copy of the root**:

    target_i(T) = root(T - tau*s_i) + R_i * (N_i - N_0)        s = i/(L-1), 0 root .. 1 tip
    a = w_i^2 (target_i - q_i) - 2 z w_i (v_i - air_i)         w_i = 2 pi / lerp(.55*T0, T0, s_i)

- The delay gives the travelling bend. The own spring gives the return. Nothing is multiplied from node to node, so the tip cannot run away.
- R_i: hair keeps the present head roll rule. **Cloth: R_i from hip tilt and body lean, never from P.roll.** Locks (`O.lock`) keep their warped rest `W`; use W_i(T-tau) - W_0(T-tau).
- `air_i` is the wind speed (section 5, item 6).
- After the step: one soft length pass, root to tip, 0.97-1.03, that corrects position AND removes the speed along the link. Then the angle limit as now, softened with tanh.
- Store the root in a ring buffer of 80 samples at the fixed substep (150 Hz) per group. Fill it in `rest()`. If the root jumps more than 600 u in one step (outfit change), call `rest()`.

Offline test of exactly this formula (proto.py, step in 0.4 s; percent of the move). One node alone, without length pass, limits or drawing, so re-tune in the engine.

| part | T0 s | z | tau s | lag | return | second | <5 % after | gain, lag at 0.9 Hz | gain 1.8 Hz |
|---|---|---|---|---|---|---|---|---|---|
| bangs | .50 | .45 | 0 | 33 | 11 | 2 | .62 | 1.1, .07 | 1.2 |
| bob tip | .48 | .50 | .03 | 43 | 8 | 1 | .64 | 1.1, .10 | 1.1 |
| side lock tip | .85 | .30 | .14 | 84 | 30 | 11 | 1.4 | 1.6, .27 | .62 |
| back hair tip | 1.15 | .34 | .28 | 99 | 28 | 9 | 1.9 | 1.4, .57 | .28 |
| twin tail tip | 1.10 | .26 | .16 | 91 | 37 | 16 | 2.2 | 1.9, .43 | .33 |
| braid tip | .95 | .42 | .12 | 84 | 19 | 4 | 1.1 | 1.3, .32 | .42 |
| bow tail | 1.0 | .22 | .12 | 84 | 42 | 21 | 2.0 | 2.3, .31 | .43 |
| short skirt | .75 | .38 | .05 | 63 | 20 | 6 | 1.1 | 1.3, .16 | .77 |
| long light skirt | 1.15 | .35 | .12 | 87 | 27 | 8 | 1.7 | 1.4, **.41** | .28 |
| velvet, o_rofan | 1.25 | .45 | .12 | 89 | 18 | 4 | 1.4 | 1.0, .44 | .22 |
| coat tail | 1.0 | .32 | .14 | 87 | 29 | 10 | 1.6 | 1.6, .36 | .40 |

The long skirt lag of 0.41 s agrees with the 0.30-0.40 s measured in the lesson. For airy cloth (o_azure, o_mint) use z .27 to come nearer to the 2.0 gain. Side locks at 30 % sit between the two families of older measurements (5-13 % and 40-50 %); if it looks too lively, raise z to .42 (about 17-20 %).

## 5. Upgrades in order of visible gain

1. **New law for all chains** (section 4). In `physics()`, `group()`, `lockChain()`, `SKR`, the STY chain options. Targets: tip return 15-40 % of the move, second swing under half of the first, under 5 % within 0.6-2.2 s by part, hem gain at most 2.0 at 0.9 Hz and below 1.0 at 1.8 Hz. Give each option {T,z,tau,lim,wind,m} instead of {k,c}.
2. **No tears, soft landing.** (a) Tie neighbours of a skirt or back hair group: after each substep, vertical offset from rest d_i += .35*((d_{i-1}+d_{i+1})/2 - d_i), two passes, y full strength, x at .2, ends free. (b) Vertical spring of its own for cloth: T .42, z .55, limits -170 up and +70 down for long skirts, -200 / +45 for short ones, through tanh. (c) Bell opening: x offset from the middle times (1 + .22*u), u = smoothed fall speed of the waist / 1500 u/s, 0..1, rises in .08 s, falls in .16 s, weight s^1.5. Targets: neighbour bump under 40 u at all times (now up to 334), hem widest between the top and the landing, dip 40-70 u at 0.10-0.15 s after landing, home by 0.40 s. Short skirts: never above rest by more than 200 u, and the under layer must cover.
3. **Cloth follows the hips, not the head.** `ang` for chains whose st starts with '=' or that hang on bodyW: P.ht*.5 + lean part. Target: hem moves less than 5 u for head roll +/- 14 with a still body (now 260). Idle hem range 60-120 u, slow, period 3-6 s.
4. **Knees and steps push the skirt.** In `physics()`, after the target: for each leg take the knee from `legW` (acts.js), lift q = P.qL / qR, bend k. Add to cloth targets near it: x outward g*(70q+45k), y up 120q, weight exp(-((x-knee.x)/300)^2) * sm(4300,5900,y), delayed .06 s, falls back with the skirt spring. In a step the hem in front of the foot rises 110-130 u and returns, the other side follows 0.1 s later. The 5-6 cm come from the ballgown; the widths are CHOSEN. Add one or two shade folds from the hip to the lifted knee only if the light team agrees.
5. **Layers that arrive one after another.** Skirts are one or two meshes, so do it by region: `sk` gets a tier number from y bands per outfit (o_azure 5 tiers, o_rofan lace edge, o_mint hem frill, o_noel fur edge). Tier j adds .03-.04 s delay and 1.0, 1.12, 1.25 times the angle, blended over 120 u so nothing splits. Sleeves: in `deformBody()` for m.arm, one 2D spring per sleeve driven by the acceleration of the elbow and one at the cuff: T .38, z .32, at most 45 u for puffs, 70 u for ruffles and wide cuffs, 15 u for tailored sleeves, weight by distance from the arm axis and .0 at the seam. Cape layers of o_noir and o_noel: same, T .5, 40 u, weight toward the free edge. After an arm stops, cloth goes on 2-4 f and returns once.
6. **Travelling gusts.** One field for everything: air(x,y,T) = base + sum of 3 gusts, each a soft bump that crosses the body in .5-.9 s (speed about 5000 u/s), every 2.2-5 s, plus small noise of 1.1-2.3 Hz with the phase moving down each strand (T - 2080 u per .24 s). Seeded random, not a sine. Targets for the wind button: side lock tips lean 90-160 u with +/- 60 flutter, back hair 160-280 u, long hem 90-160 u, short hem 60 u, bangs 20-35 u. Indoors: the present calm value, tips at most 12 u. Two locks side by side must not peak together: at least 2 f apart. Values CHOSEN from the look of the lessons.
7. **Shoulders and arms touch the hair.** Three capsules a side: shoulder slope (neck foot to q.S, radius 120 u), upper arm, forearm (radius .5*m.hw + 25). Only for side locks, twin tails, braids and the back hair edge. Push = min(depth*.6, 90) along x and up, with a soft edge of 60 u and speed damped .85 while touching. Side locks lie ON the shoulder: under y 2075 the rest path bends outward by up to 40 u with the turn. A raised arm on the same side lifts the back hair edge by up to 120 u and lets it slide down in .5 s. Never push across the face. Test with wave, hands on hips, arms crossed.
8. **Strand character.** Table per style: hime smooth and heavy (z .42, one return); wave and master long curls add stretch, length 1.00-1.04 with T .5, so curls bob; twin tails z .26 with the delay; braid stiff between knots (angle limit 6 degrees a joint, loose tuft under the band T .5, z .3); bob z .5 and a small inward flick of 8-12 u at the stop; updo: only the thin tendrils move, T .55, z .28. Spread of T inside a style +/- 9 %, from the lock number, never random per load.
9. **Jewels and bows.** Small region springs on the clothes mesh (centre, radius, axis per outfit in one table): pendant and brooch T .5, z .3, 2-3 degrees and at most 14 u; pearls 8 u; neck bow tails T .85, z .24, delay .08, 25-45 u; bell of o_noel 20 u; tie of o_school 18 u; epaulette cords 14 u. The pendant follows the chest within 1 f, it does not swing free.
10. **Ears, bun, breath.** Ears: base stays, tip gets a second spring T .30, z .35 behind the first (total 6 degrees on a fast turn), left and right 4 % different, single twitches every 6-14 s. Bun: T .78, z .24, max 40 u, add 2 degrees of tilt instead of only sliding. Breath: chest up 9 u as now, shoulders .25 s later, side locks that lie on the chest rise 5 u, sleeve and skirt waist 3 u later again; 4.05 s a breath is right for calm, 3.0 after a jump for 5 s. Chest cloth in a jump: at most 18 u down, T .36, z .45, whole garment front together. Modest.
11. **No jitter.** Fixed 150 Hz steps with the remainder kept for the next frame, dt over .1 s cut into at most 15 steps, no `Math.round(dt*150)` drift. Speed limit per node 9000 u/s. Under .5 u from target and 5 u/s: sleep. Drag of the mouse at any speed: no node turns more than 18 degrees against its neighbour (now 26).

## 6. Order of work and tests

Order: 3 (one line) -> 1 -> 2 -> film strips -> 4 -> 6 -> 5 -> 7 -> 8 -> 9 -> 10. Item 11 belongs to 1.

Every step: trace.cjs and hem.cjs with PG=work/physics/MiraZ.html, then LOOK at strips from probe.cjs.
- Strips at 1/30 s: twirl_ask_look (o_azure), jump_back, hop_side, jump_fists, bunny_hop_steps, stomp, step_on_box in rofan, mint, azure, navy, school, noel. Hem zoom .75, vy -5600 for long skirts.
- Shake .3 s and .6 s and stop, 7 hair styles, bust zoom.
- Wind 4 s in 3 outfits, idle 10 s in all 12.
- Numbers to pass: bump < 40 u, kink < 18 degrees, hem gain < 2.0 / < 1.0, head roll leak < 5 u, step cost < 1.6 ms.

## 7. Limits of this study

- No browser measurement of real wind on hair with a known time base, so the wind numbers are chosen.
- One real dress and one real hair clip with usable numbers. Phone and runway cameras move a little; motion was taken relative to the wall sign for the dress, to the picture for the hair.
- The first overview sheets may be off by up to 0.2 s because the player was still running. All numbers above come from windows where the exact frame time was read or the video was paused.
- True physics settings of the finished models are not visible; only results were measured.
- The new law was tested offline on single nodes. How it looks on MiraZ is not proved.
- Chinese clips: only through the earlier Bilibili note; this time the Chinese search gave nothing useful for cloth.
