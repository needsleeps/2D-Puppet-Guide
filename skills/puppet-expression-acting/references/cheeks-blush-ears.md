# Cheeks, blush, face shadow, tears, ears

## Blush
Colour values are in `puppet-skin-shading`. Shape and timing:
- Strength about .45 + .4 x smile lid, eased over .15 s (Rsyt 13.0-13.5). In a face change it starts at .18 s [code].
- Three layers: wide wash, stronger centre, thin slanted lines: 5-8 (F1Jf) or 9-12 (cfDU 3.10, 77.13).
- Top edge at least .05 FW below the lower lid; lower edge at least .1 FW above the mouth.
- Above strength .6 a band crosses the nose at .7 of the cheek strength (VVpz 37-40.8; 0h5C 87.8-94; q_2 16.33).
- The patches turn with the face, 5 to 8 degrees in a nod (tts 372). A flat patch that stays level looks stuck on.

## Cheek puff
| Level | Reads as |
|---|---|
| .25-.4 | sulk |
| .5-.65 | tease, holding air |
| .8-1 | joke only |

- Clip study: EQuZvftpAsU, aACeC9vcE-s (.3 and 37.1 s), yWUz_PgLhKg 0-8, _hxksZnbwK4, ZqHt63OmRRo, YzdUa1zDBEg, 5D6yJ_hj8cM.
- The jaw at mouth height gets a few percent fuller. Chin tip and ears do not move.
- The small raised mouth and ONE bracket line carry the meaning, not a big ball: mouth width x (1-.45 x smoothstep(0,.8,puff)), up 34 units, spring 13/.55 [code].
- `puL` / `puR` puff one side.
- The puff layer uses the same turn key as the face, and its colour is rechecked after every skin change. MiraZ once showed an old-colour patch.
- Above .5 look for small steps in the jaw line.
- A pulled cheek must also move the hair and filler layers in front of it.
- Cheek-puff input from MediaPipe is not reliable; use a key.

## Hand on the cheek
Jaw goes in and up .03 FW, mouth 20 % narrower, contact shadow, blink at the moment of touch (zAWm 60.77-61.08). MiraZ has none of this unless the act sets it.

## Shadow over the face
For gloom, menace or a hat: multiply .84, .75, .71 at the forehead, fading to 1 at nose height, soft edge about 5 % of face height; irises and lights stay bright and the fringe is not darkened (q_2 19.4-23.0; YEk 39.4-44.4; still `stills/face-shadow_YEkAT0TA9mE_41s.jpg`). Pink rim inside the jaw 1 to 2 % FW at alpha .3-.4 (cfDU 78.20).

## Tears and wet eyes
Wet eyes: three big round lights. A drop takes .33 s, the other side follows .25-.3 s later, then the lids shut for at least .2 s (YEk 21.3-23.23).

## Ears with the face
- They answer emotion, not only physics: they fold with the lids at the start of anger (693i 24.20).
- Low-side ear folds in a tilt: 4-12 degrees over .2-.45 s (1YkJ; Sie36 350.0); 6-16 degrees (YEk 11.60, 55.65).
- Both eyes shut longer than .15 s: ears ease level in .4 s and come back in .16 (-Pd2 74.42-75.62).
- Slow fold .36, hold .24, return .20 (oL6K 17.74). Wiggle: left and right .14 s apart (o1bk 11.87). Flick .1 s after a blink (UkPB 529.28).
- Give the two ears separate controls. Ears that turn like boards are the fault to avoid.
