# Four scene recipes

Source: `<PROJECT>/qa/retro/web/scenes-light.md`. Back to front, cam 1.5 % W at yaw 30. W, H = picture width, height. Values are G unless marked M. None is built yet.

## Room in the morning
| Layer | Z | Motion |
|---|---|---|
| sky and trees, blurred | 6 | cloud .15 % W/s |
| glass and frame | 2.6 | glow follows the lamp, 7 and 17 s, 6 % peak to peak (M) |
| sheer curtain, mesh 6 x 10 | 2.4 | hem 1.5 % W at rest, gust to 8 % W in .8-1.2 s, hold 3-5 s, back in 1.5 s, every 11-17 s |
| wall, shelf, bed | 2.5 | still |
| floor with window patch | shear | patch follows the lamp at .8, edge sways .3 % W |
| figure | 1 | |
| beam, half size | between | .08-.14, texture drift .5 % W/s |
| dust | .7-2 | 70 behind, 10 in front, only inside the beam |

- Curtain: shift = amp x wind x v x v x sin(2 pi (1.2 v - t/1.2) + fold), v 0 at the rail, 1 at the hem.
- Curtain over the window: saturation x .85, lift 4 %. Curtain open: floor patch +10 %.
- Dust .02-.06 H/s (measured real dust .114 H/s, today .008-.026). 60 % sink, 40 % rise, brightness falls 70 % as a grain turns (M 74 %).

## Balcony at night
| Layer | Z | Motion |
|---|---|---|
| sky, moon, stars | far | stars 5-8 % twinkle, 2-6 s, 1 in 10 active |
| clouds, 2 textures | 20 | .1 and .25 % W/s |
| city, bokeh | 8 | 25-40 discs of .6-1.8 % H, 4-6 breathe 10 % over 4-9 s |
| balustrade | 1.4 | still, thin moon edge on top |
| floor, wet if wanted | shear | reflection moves with the lamps, ripple .15 % W |
| figure | 1 | moon rim 1.05 behind, warm door light +.25 on the other side |
| side curtain | .7 | 5 % W, blurred |

- Rain: far 1.2 H/s, alpha .10, 1 px; near 2.2 H/s, .16, 2 px; steep 70-90 degrees; loop 4 s or more. 12-20 floor rings of .35 s.
- Drops on glass: 5 s cycle, 85 % slow, 15 % fast, two sizes 1 : 1.85. Between room and sky, never over her face.
- A wet floor that mirrors the moving neon is something the measured clip lacked.

## Stage
| Layer | Z | Motion |
|---|---|---|
| back wall | 4 | colour drift 20 s |
| 4-6 beams | 3 | +/-12 degrees, 6-9 s, not in step |
| haze | 2 | two textures, .6 % W/s, .10 |
| floor with light pools | shear | follow the beams at .5 |
| figure | 1 | neutral key high in front, coloured rims |
| confetti | .6-2 | on cue, 40 pieces, .25-.45 H/s, turn .8-1.6 s |
| front bokeh | .6 | 6-8 discs, 4-7 % H, alpha .05 |

Cue: rest 41 to peak 78 in 1.6 s, back in 1.2 s, peaks 1.4-4 s apart (M). For a song start on the bar; at 120 beats one bar is 2.0 s. No strobe.

## Garden
| Layer | Z | Motion |
|---|---|---|
| sky, far trees | 8 | .1 % W/s |
| hedge, arch, fountain | 3 | water: two copies half a cycle apart, 4 s |
| mid flowers | 1.6 | .15 % W, 3.1 and 6.8 s |
| path, grass | shear | leaf shade moves |
| figure | 1 | leaf light, leaf rim |
| near flowers, blurred | .7 | .4-.6 % W, 3.1 and 7.5 s (M .37 and .56) |
| near branch, top corner | .55 | .8 % W with the wind |
| petals | .6-3 | 14-20, .06-.12 H/s down, turn 1.5-4 s |

- Sway from the root: shift x v squared. Phase = x across the picture x .8 s + random .4 s, so a gust is seen to travel.
- Leaf spots 25-70 px at 1080 rows; on the face at most 15 % dimmer. Grass bounce .90,1.0,.82 at 2 %; more looks ill.

## Bokeh and haze
Disc flat inside, edge 10-15 % brighter, soft over the last 12 %. Life 5-8 s, fades 1.5 s. Keep the middle third of the face free. Bake blur into far layers.

## Extra touches from clips
Lantern spill on the skirt beside it (8neTRyw__80 113 s). Round light arch behind the head and dark side frames; background hue opposite to the hair and less saturated (-IfyuiH_hFc). Large pale copy of the figure behind her, 1.6-2 x, 25-35 % (VVpzrZh-UAg). Gold flashes with body speed, rises in one frame, fades in .10 s (z8rkz2COjyE). Curtain opens in two pulls 1.5 s apart (yiIRGzTthII 13 s).
