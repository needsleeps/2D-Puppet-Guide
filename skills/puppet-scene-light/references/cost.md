# Cost and iPad

No test on a real iPad has been made. Budgets here are aims.

## Budget
1. All back layers into one half-size target at 30 frames/s; reuse it in between. Figure at full size and rate.
2. At most 5 back and 2 front layers. Trim empty borders. Beams, haze and leaf light inside the half-size target.
3. Up to 100 points in one draw call. No `discard` in large layers.
4. Tablets: device ratio at most 1.5 on the lit path (44 % fewer pixels than 2). Compare lashes at full size first.
5. Mean frame over 20 ms for 2 s: drop front bokeh, haze, ratio 1.5, bloom levels 6 to 4, still background, in this order. Go up only after 10 s under 14 ms. Resize at most once in 10 s.
6. After the blit call `invalidateFramebuffer` on the multisampled buffer (MDN advice). It is not in the code yet. Render targets at 2360 x 1640 come to about 196 MB by calculation.
7. A blurred far layer needs only 768 x 512: a quarter of the memory.

## Measured on the PC (RTX 3060, 2048 x 1536, order of size only)
| Pass | ms |
|---|---|
| moving noise beam | .07 |
| one picture layer | .15 |
| leaf light from 2 textures | .17 |
| blur with 9 reads | .30 |
| leaf light from noise, as `leaves()` now | .66 |
| 45 reads, like the lit pass | 1.25 |

Page itself at the time: drawing 2-3 ms, moving the meshes about 19 ms. Meshes are the cost, not the scene.
Others report for phones: bloom by mipmap 2.97 ms, dual filter 4.25, Gaussian 7.17 at 3.3 million pixels. Plain mipmaps flicker with small bright points.

## Order to try on MiraZ
| Step | Pass when |
|---|---|
| 1 lamp coupling in `window` | floor and rim change together, face at most 3 % |
| 2 floor shear | mark beside the shoe under 1 px |
| 3 cut `moon` into sky, wall, curtain, vase | no hole at full yaw |
| 4 shared wind | curtain leads, hair .3 s later |
| 5 leaf light from two textures | face quieter, spots alive |
| 6 `invalidateFramebuffer`, then a real iPad | measured there |
| 7 new plates for stage and garden | delivered as layers, no painted figure shadow |

## Test commands
`node qa/dev/lights.cjs PAGE OUT w h cols outfit@hair@zoom@x@y@act@t ...` all lights; `qa/dev/speed.cjs` frame time; `qa/dev/mem2.cjs` memory. `look.cjs` keeps the yaw of the picture before: give each item its own small yaw.
