# Sheets and tools

Source where nothing else is named: `<PROJECT>/qa/retro/web/review-method.md` (tested in the last round, one reviewer, standing acts).

## 1. How large

px per 100 units = height of the cell in px / units shown in it x 100. MiraZ is about 7,500 units tall, 45 units = 1 cm, face width 718 at the cheek, about 755 just below the eyes, 830 at the irises (mesh).

| Shown | Cell needed at 10 px per 100 units |
|---|---|
| whole figure, 7,900 units with some air | 790 px high |
| head to hip, 4,000 units | 400 px high |
| hand, elbow, neck, waist: 1,000-1,700 units | 300-500 px high at 30 px per 100 (suggestion) |

Blind test with 11 planted faults on 15 pictures: 5.2 px per 100 units -> 3 found; 9.6 px -> 10 found. In the project a figure of 258 px was called clean, and a shoulder fault was found 3 minutes after publishing.

- Long side of a sheet at most 2,576 px, otherwise it is scaled down before an agent sees it. With more than 20 pictures in one talk keep each under 3,000 px on both sides. Pictures under 200 px invite mistakes.
- A crop with a hand 20 px wide is useless. Check that the crop holds the whole hand: this was missed before.

## 2. Which moments

Chance that evenly spread stills of a 5 s act catch a fault of the given length:

| Length of the fault | 3 stills | 8 | 14 | 20 | 75 (15 per s) |
|---|---|---|---|---|---|
| 1 frame (at 60 per s) | 1 % | 3 % | 5 % | 7 % | 25 % |
| 4 frames | 4 % | 11 % | 19 % | 27 % | 100 % |
| 8 frames | 8 % | 21 % | 37 % | 53 % | 100 % |
| 12 frames | 12 % | 32 % | 56 % | 80 % | 100 % |

So: run the per-frame numbers first, take the worst moments with frames -4 to +4 around them, then add even ones.

## 3. Layouts

| Sheet | Layout | For |
|---|---|---|
| Act | 5 x 4 cells of 380x430 (1900x1720): 8 start, 7 play, 5 release, release times in another colour | first look at an act. Framed to head and hands: work out px per 100 units; a full figure in it is only about 5.5, so enlarge |
| Moment | 9 cells, frames -4 to +4, crop on the part | jolts, flips, torn seams |
| Range | one value from 0 to 1 in 5-9 steps, columns = steps, rows = outfits | fold, lift, turn, lid, mouth |
| Turn grid | yaw 0, 12, 24, 34 both ways x pitch -12, 0, 12, 18, 21 | head, neck, hair |
| Before/after | rows = before, after; columns = the same 4-5 moments | proof of a repair |
| Clip | rows = clip, before, after at equal face width (`rows.py`) | learning |
| Siblings | 12 outfits or 7 hairstyles in one pose | after any change to body, sleeve or hair |
| Film | whole act, 60 pictures per second, then half speed | rhythm, softness, jolts |

Two separate pictures were judged better than one joined picture in 9 of 10 kinds of change (arXiv 2603.07888). So give an agent the before and after as two files as well. A difference picture helps for place, and hurts for order in time.

## 4. MiraZ render tools

Run in `<PROJECT>`. PAGE is a built test page such as `qa/dev/n20.html`.

| Want | Command | Limits |
|---|---|---|
| act sheets, seated too | `node qa/dev/rv.cjs PAGE OUTDIR OUTFIT act1,act2 0 1 [fix.json]` | one outfit; the two numbers = part and number of parts |
| act sheets in 7 pages at once | `qa/dev/rvall.sh` | loads the graphics card |
| one act enlarged at given times | `node qa/dev/zact.cjs PAGE OUT.jpg ACT OUTFIT master ZOOM VX VY 520 520 5 t1,t2,...` | puts the present act files a to f (not g) and `qa/dev/try.json`, if it exists, over the page: wrong tool for a frozen page; negative VY looks lower |
| chosen poses | `node qa/dev/look.cjs PAGE OUT w h cols outfit@hair@zoom@vx@vy@act@t[@dye@face]` | zoom .5 vy -220 = whole body; .95 / -560 = head to waist; `DISK=1` puts act files over the page |
| strip | `node qa/dev/strip.cjs PAGE OUT OUTFIT act1,act2 .5 -220 [fix.json]` | standing only; two acts at most, three make 2100x2280 |
| letting go | `node qa/dev/loop.cjs PAGE OUT OUTFIT acts` | 0 to 1.0 s after release |
| jolts | `node qa/dev/jerkall.cjs PAGE OUTFIT ids` | wrist divided by 6 and elbow by 3 before the limit of 8, so a hand may jump far more; not seated; small lots |
| folded arm | `node qa/dev/gmin.cjs PAGE` | found a forearm inside out for 18 frames that two reviews of 404 acts had missed |
| which layer | `node qa/dev/cheekiso.cjs PAGE ...`, `hsone.cjs`, `hairlay.cjs`; `part.cjs` | hide one by one, count changed pixels. `part.cjs` takes no page: `n5.html`, outfit and spot are written in it, edit a copy |
| 30 fps film | `node tools/film3.cjs PAGE OUT.mp4 W H scenes.json` | |

Standing caution: `crouch, cuff, lights, multi, wrist, zact, head, moment` load the act files from the disk over the page. For a before picture build the old page completely first. `rv, strip, look` set the random numbers after loading: good for looking, not for `tilediff.py`.
