---
name: puppet-mouth-tongue
description: Build or repair the mouth, teeth, tongue and lip sync of an anime 2D puppet from a few numbers, with viseme tables, sizes, colours and timing measured from real clips. Use when a mouth only opens and shuts, vowels look alike, an open mouth looks like a dark hole, the tongue is a flat patch, speech looks like flapping, the talking head is frozen, the mouth slides off in a turn, or a voice, text or face tracker should drive the lips.
---
# Mouth and tongue

Unit **D** = distance between the two iris centres with the face to the front (MiraZ 371 units; D x .49 = share of face width FW). Measure it on your own model first. H, W = height and width of the opening.

Marks: **[clip]** measured in a clip, **[code]** in MiraZ `app/mouth.js` or `app/rig.js` in the last study round, **[guess]** untested start value.

References:
- `references/visemes-and-sizes.md` read when building shapes or lip sync: input values per sound, sizes per clip, blend rules, Thai text
- `references/clip-timings.md` read when timing a phrase, laugh or tongue: time stamps, colours, disagreements between clips
- `references/history-and-tools.md` known faults, failed attempts, commands, clip moments, lesson links

## Sizes (width / height in D, nine clips)

| Shape | Width | Height |
|---|---|---|
| closed | .26-.33 | .03 |
| A | .36-.45 | .27-.35 |
| I, both rows of teeth | .26-.36 | .06-.09 |
| U | .10-.18 | .08-.12 |
| E | .26-.37 | .14-.17 |
| O, at least as tall as wide | .20-.29 | .21-.35 |
| toothy smile | .38-.47 | .10-.17 |
| laugh | .43-.51 | .27-.34 |
| tongue tip out / full out | .26 / .29 | .12 / .16-.24 |

The usual fault is a mouth that is too low: an A of .13 reads as mumbling. Small soft talk is .29 / .17 (-Ify 63.59) and suits a quiet MiraZ.

**Wider or narrower when it opens?** Both, by purpose. In talk a smile gets about 30 % NARROWER as it opens (.41 to .28 D, -Pd2 59.77-60.60). Only a big laugh gets wider. A mouth that always widens looks like shouting.

## Build
- One drawing function that takes open, wide, form, round, press, teeth, bite and tongue {out, up, side, curl, back}. Swapped pictures jump; numbers blend. Comic mouths take the same input pose.
- Back to front: cavity, back teeth only when wide open, tongue with root shade and one wet light, lower teeth as a thin rim, upper teeth with a shadow on the tongue, lower lip line, tongue that leaves the mouth, upper lip line thick at the corners, faint lip colour, short shade under the lower lip.
- Corners pointed for A and smiles, rounded for O and U.
- **The cavity is warm red-brown, never black:** clips #813027, #8b3528, #97493a. MiraZ top .40,.14,.16, bottom .60,.26,.26 [code].
- **The tongue is visible from the first open frame,** 45-60 % of H and .58-.72 of W. In a small mouth it fills 80-90 %, so a closing mouth is pink, not dark. Two soft lobes with a 6-8 % notch; no hard centre line while it is inside.
- Upper teeth: at most .12 H in talk, .20-.25 H in a laugh, following the lip peak.
- Lip line dark at the corners, faint in the middle and at the bottom. Glow alpha .10-.15.
- Crease, tint and glow hang on the LOWER lip edge, or they float when the mouth opens.
- The lower lip does most of the opening: 55/45 (-9Vj) to 80/20 (q_2). Start at 60/40 [guess].
- The chin drops at most .035 D. More looks like a nutcracker.
- The skin behind the mouth is one continuous painted area. A flat patch shows as a ring.

## Timing
- A mouth never overshoots. Critical damping: open 24 to 26 rad/s.
- **Closing has two speeds.** Lip contact (M B P, a snap shut) 34-36 rad/s, .03-.13 s. Ordinary closing about 15 rad/s, .2-.35 s: clips close about twice as slowly as they open (VVpz 56.3-59.0 open .13, close .3). MiraZ does this [code]. The older rule "shut 34 to 36" was right only for contact.
- Only a tongue that is out relaxes, by about 15 %. Out in .10, full at .40; back in .15 to .4.
- Width leads height by .04 s in speech and .12 to .17 s in a laugh.
- **Speech:** start .12 s before the sound (.15 for O, U, W), hold 75 % of it, release in .12 s. M B P close fully and F touches the teeth: compute these last. L N T D K move the tongue only.
- Do not close between words closer than .2 s. Between phrases rest slightly open (.20 of the width) for about .57 s (-9Vj).
- Strong vowels hold 3-4 frames, full closure 1-2 frames.
- Quiet speech .6 of the opening, normal 1, shout 1.15.
- Smile to laugh: round first for .1 s, then the corners (F1Jf 24.72-24.95).

## The head talks too
A frozen head makes good mouths look like stickers (2H3x 1555). Add:
- pitch .5-1.5 degrees on openings above .3; the mouth opens as the head starts to rise (Rsyt 4.4-4.9);
- a slow sway of .02-.05 FW, .8-1.5 s, under the fast mouth (pNKJ; OjRo 1106-1111);
- a nod of .2 s at the end of a sentence, then a hold of about 1 s (QWx 83.73);
- gestures .3-.45 s before the voice (8neT 5.77; DiKC 14.0).
The mouth keeps moving through blinks.

## Turn, nod, roll
- The mouth travels with the nose (.6-.9 of it). Far half about .75 long, near corner .01 FW higher; the far corner line fades out at width .7.
- The tongue tip comes forward: give it depth so it leads. It leans to the low side in a roll and bends toward the turn.
- The closed curve follows pitch by .01-.02 FW.

## Traps
- Give every new parameter a start value. An undefined value turns the spring into NaN, and a clamp hides it. Run all poses and count bad numbers.
- Keep tongue out at or below .75; at 1.0 it touches MiraZ's chin.
- Tongue up jumps between .70 and .81: pass that range within 2-3 frames.
- `openL` / `openR` belong to the EYES (extra closing), not to the mouth.
- Tracking: `mouth = jawOpen x 1.6 - mouthClose`, `form = smile x 1.3 - frown x .7`, `wide = stretch - pucker`. Tongue-out is not reliable in MediaPipe; use a key.

## Order of work and check
1. Measure D, draw the form x open chart (`mouthchart.cjs`) and compare with the clip moments listed in `references/history-and-tools.md`.
2. Fix sizes, then inside colours, then timing. Timing cannot save a wrong size.
3. Check:
- [ ] Chart: every vowel can be told apart at 100 px face width.
- [ ] Front, ±26 and ±36 yaw, down 14, each with A, laugh and tongue out.
- [ ] One sentence every 1/15 s enlarged, and every 1/30 s at M, B, P and F.
- [ ] First and last open frame: no dark hole, no teeth flash.
- [ ] No double lip line, ring or old brow painted on the base.
- [ ] Watch at normal speed with sound, then without: it must still look like talk.

Related: `puppet-expression-acting` when the mouth moves in a face change, `puppet-head-turn` depth, `puppet-skin-shading` lip and cheek colour.
