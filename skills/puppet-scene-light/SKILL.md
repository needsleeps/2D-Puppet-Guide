---
name: puppet-scene-light
description: Build backgrounds and light for an animated 2D puppet so scene and figure belong together, with depth layers, living light, shared wind, floor shadow, light presets, dust, rain, petals, camera moves and scene changes that stay calm and cheap enough for an iPad. Holds measured clip values, recipes (room, night balcony, stage, garden), light tables and a tested helper script. Use when adding or repairing a scene, light preset, weather, particle effect, camera move, transition, desk scene or held object, or when the figure looks pasted on, floats, the face turns milky or patchy, the background is dead or nervous, or feet slide over the floor.
---

# Scene and light

Labels: M = measured in a clip, S = seen, C = in the code, G = guess. Light values and materials: `references/light-values.md`. Four scene recipes: `references/scene-recipes.md`. Clips with times and stills: `references/clips.md`. Cost and iPad: `references/cost.md`. Desk, keyboard, mouse and things in her hands: `references/desk-and-props.md`. Functions for wind, lamp and depth: `scripts/scene.js` (run `node scripts/scene.js` for its self-test).

Project: `<PROJECT>` (paths `app/`, `qa/` are in it).

**State in the last study round:** the eight light presets and the floor contact shadow exist in `app/light.js`. Lamp coupling, floor shear, cut scenes and shared wind do not exist yet; those values are starting points that nobody has tried in the engine.

## 1. Five rules
1. **Calm plate, few accents.** Good rooms change only 0-4 of 255 levels over most of the picture; 2-4 small things change 10-80 (M, 8 clips). The figure carries the life. City sparkle of 90 levels reads as nervous (M).
2. **Light must reach things.** One `lamp(t)`, .85-1.15, drives window, floor patch, beam and figure in the same frame, weights 1 / .8 / 1 / .5, face at most half of the figure's (G). In the clips the floor did not follow the window; that is why they look pasted. Here we can be better.
3. **Feet stay put.** Depth shift is 0 at the figure's distance. The floor is a shear fixed at the feet row, not a sliding picture.
4. **One wind.** Everything reads the same gust, later and weaker the heavier it is: leaves 100 % at 0 s, curtain 100 % at .2 s, hair 35 % at .3 s, hem 15 % at .4 s (G). Long rest, fast gust, long hold; never a pendulum (M, real curtain).
5. **The face comes first.** Shadow patches on the face change it by at most 15-25 %. No haze film over the figure: veil only on the lamp side, 3-5 % (S).

## 2. Order of work
1. Say in one line: where is the lamp, what colour, what else gives light, what moves.
2. Look at the reference clip at the listed time (`references/clips.md`).
3. Choose a preset or fill a row of the light table: `lt`, `sh`, `rim`, `ang`, `front`. Lamp in the picture and `ang` must agree.
4. Order or cut the plate in layers, far layers 8-10 % wider than the view, hidden parts painted 2-3 % past each cut, **no painted figure shadow**. Cut only where the shift differs by more than .3 % of the width.
5. Ground her: contact shadow, bounce, rim on the lamp side only.
6. Then motion: lamp, wind, one rare event. Particles last.
7. Measure frame time, then check the list in section 6.

## 3. Figure in the scene
| Item | Value | Label |
|---|---|---|
| contact shadow | proposal: core under each sole 145 x 15 units at .42; wide part .17; gown to the floor .26. In the code now (`SHD.ground` in `app/rig.js`): core half the sole wide, .78, plus .66 around it, wide part .07-.50 by how low the hem is | G; C |
| in a jump of height h | opacity / (1 + h/160) for the wide part, faster for the soles (h/60, h/150), size x (1 + h/900), stays on the floor | C |
| long shadow from a low lamp | .5-1.5 foot lengths away from the lamp, .12, softer with distance; moon .10 blue | G |
| rim | only where the outline faces the lamp; 14-22 units at sunset; never all round | S |
| bounce | floor colour 2-4 % under chin, forearm, skirt | G |
| wrap of background colour | 6-10 px at 1080 rows, .06-.20; half of it at bust zoom | C |
| face range | darkest 2 % at most 60, brightest 2 % at least 225 (moon, drama 215) | target |
| haze on the figure | at most .04 | from the milk-film fault |

Shrink bloom, haze and wrap when the camera pulls back (.84 at the face, .38 full body), or a small face washes out (tried).
Faults seen in our own presets: `soft` a milk film, `leaf` grey camouflage over an eye, `sunset` a straight vertical split on the face, `drama` pink film without drama. Fix by taking light from form and occlusion, not from the outer outline alone.

## 4. Time
- Lamp curves: sun behind thin cloud = sines of 7 and 17 s, +/-3 %. Candle = holds .5-1.5 s, ramps .4-.7 s, 12 % at the flame, 3-4 % on her. Stage = attack 1.6 s, release 1.2 s, wall x 1.9. Moon = -20 % for a cloud every 25-40 s.
- Leaf light: neighbouring spots differ up to 15 times in speed (M). Two or three textures at different speeds, 5 and 13 s; one common sine is wrong. The present `leaves()` runs at 20-27 s, too slow to see.
- Live page: periods that do not divide each other (7, 11, 17 s). Exported loop of length L: every period L/n.
- One rare event every 25-60 s (meteor, bird, cloud) hides repetition (S).
- Changing light by hand 1.2-2 s; the code's .22 s is a switch, not a sunset. Day to night 40-60 s, sky first, figure 2 s later.
- Never cross-fade two plates with different buildings. Cross-fade the sky, multiply the room.

## 5. Camera and transitions
| Move | Value | Source |
|---|---|---|
| idle drift | .3 % W, .2 % H, 11 and 17 s | G near M (.27-.44 % W) |
| push-in on emotion | 1.00 to 1.04-1.06 in 6-8 s | G |
| punch on a mood change | 1.5-1.6 to 1.0 in .17-.20 s | M, q_2MyOZrTA8 19.4 s |
| cut to close-up | 1.6 x, on shut lids, hold 1.5-2.5 s | M, yeUOnzb7Y4Y 1396 s |
| scene opening | pull back 1.15 to 1.00 in 3-5 s, fast start, soft stop | shape M, size G |
| scene change by zoom blur | 1.0 to 2.0 in .20 s, then .8 to 1.0 in .13 s, mirrored edges | M, swQnC5ro_zk 0-.37 s |
| round wipe | .20-.25 s | M, 693iLdVs3DY |
| entrance | background to 70 % in 1.0 s, figure rises .20 face widths, overshoot 18 % | M, ksL3x2CPTXo |
| focus pull | .7 s, one overshoot, .5 s settle | shape S |
| depth shift | 1.5 % W at yaw 30, follow time .25 s, dead zone 1 degree | G |

No roll except as a deliberate cut. Hold the camera still while the user drags or touches her. Drive depth from the smoothed head value, never from raw tracking.

## 6. Check before calling it done
- [ ] A mark on the floor beside the shoe moves under 1 px while yaw goes -30 to 30.
- [ ] Lamp up and down: floor and rim change together, face changes at most 3 %.
- [ ] All 8 lights x light and dark outfit x face, bust, full body. Look at hair edges against the new layers.
- [ ] No picture edge shows at full yaw, pitch, drift and push together.
- [ ] Watch 60 s: nothing repeats visibly, nothing pumps or sparkles.
- [ ] Jump: gap between sole and shadow is visible.
- [ ] Flashes: at most 3 in any second (WCAG 2.2). `prefers-reduced-motion`: drift, shift and push off, dust to a third.
- [ ] Frame time old and new page in turns, same session. A PC number is not an iPad number; say so.

## 7. Limits
Do not copy code from Shadertoy "Heartfelt" (CC BY-NC-SA); write our own. Take timing from the clips, not style. Related: `puppet-skin-shading` for skin under strong light, `puppet-soft-physics` for hair and cloth in wind, `puppet-character-design`.
