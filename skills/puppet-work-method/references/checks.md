# Checks before showing or publishing

Run from `<PROJECT>`. PAGE is a path below that folder, for example `qa/dev/n20.html`. Measured values come from `qa/retro/web/review-method.md` unless another source is named. 45.07 rig units = 1 cm. `.../scripts/` below means `<SKILLS>/puppet-work-method/scripts/`; use Git Bash. Python needs numpy, opencv (cv2) and pillow.

## 1. Order of the gate

| Step | Command | Pass | It does not show |
|---|---|---|---|
| numbers | `bash <SKILLS>/puppet-work-method/scripts/gate.sh PAGE` | "GATE PASSED" | looks |
| standing acts (in gate) | `node qa/dev/allrun.cjs PAGE` | bad 0, errors 0 | jumps: its `mx` is declared and never filled |
| seated acts (in gate) | `node .../scripts/seatrun.cjs PAGE outfit all [part] [of]` | bad 0, errors 0, no BROKEN | looks |
| arms folded (in gate) | `node qa/dev/gmin.cjs PAGE` | arms under .15: 0 | |
| three screens (in gate) | `node qa/dev/smokeT.cjs PAGE` | errors 0, overflow 0 at 1440, 1024, 390 | a real iPad |
| jolts | `node qa/dev/jerkall.cjs PAGE outfit ids`, then `python qa/dev/jksum.py` | under 8 units per frame | |
| arm jumps | `armpop` in qa/dev | under 60 units | |
| joints | `qa/dev/anat.sh`, `anatrep.py`; `<TOOLS>/biomech/biocheck.py` | each card looked at | its limits differ from the engine; MyoSim limits were too tight for 41 of 178 poses |
| camera, keys, touch | `camtest`, `tracktest`, `keytest`, `mirror`, `touchall.cjs PAGE from to` in qa/dev | each passes | a real person on camera |

`jksum.py` in the last study round read old result files: 404 acts, 54 above 8. Run `jerkall` again before quoting it.
Tested in the last study round: all 19 seated acts of `qa/dev/rv.html` in o_navy ran, bad 0, errors 0, with six values BROKEN FROM LOAD. So the gate stops on that page until `P` in `rig.js` has start values for them.
Give the gate time: `allrun` and the seated run take minutes each. Start it in the background, or run parts with `ONLY="syntax smoke open"`. Do not run a check and the publishing copy without a condition between them: in an earlier round camtest failed and the page was published.

## 2. Pictures

- Body: 10 px or more per 100 units, at most 2 acts per sheet. Hands, elbows, neck, face: about 30 px per 100 units (guess).
- Keep the long side at or below 2,576 px; larger pictures are scaled down before they are seen.
- Chance that evenly spaced stills hit a fault in a 5 s act: one frame long, 14 stills 5 %, 20 stills 7 %; four frames long, 20 stills 27 %. So take the moments from the numbers (worst jolt, widest arm, end of hold, release) and add even ones.
- "Before" and "after" have the same page state, crop, zoom and second.
- New file name for every round. Delete the old output before rendering: old pictures were read after a crashed render.
- Do not judge MiraZ with MediaPipe; it is trained on real people.

| Want | Command |
|---|---|
| chosen poses | `node qa/dev/look.cjs PAGE OUT w h cols outfit@hair@zoom@vx@vy@act@t@dye@face` |
| one act, 20 moments, seated too | `node qa/dev/rv.cjs PAGE OUTDIR outfit acts part of [fix.json]` |
| strip of acts | `node qa/dev/strip.cjs PAGE OUT outfit ids zoom vy [fix.json]` |
| a value in every frame | `node qa/dev/trace.cjs PAGE act outfit t0 t1 "expr"` |
| shoulder and armpit over the lift | `node qa/dev/pit.cjs PAGE OUT outfits angles` |
| which layer is it | `part.cjs`, `cheekiso.cjs`, `hairlay.cjs` in qa/dev |
| film | `tools/film2.cjs`, seated `tools/seatfilm.cjs` |

## 3. Fixed start, for comparing two builds

Hair, tail and blinks use random numbers and the clock. Fix both **before** the page loads:

```js
await page.addInitScript(()=>{let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};
  performance.now=()=>0;Date.now=()=>1767000000000;window.requestAnimationFrame=()=>0});
await page.goto(url);await page.waitForFunction('window.ready',null,{polling:200});
// then hold=true;auto=false; per frame: step(1/60);deform(); and render() for the picture
```

With this, 15 of 15 pictures matched to within 2 of 255. Seeding after the load left 0.8 to 3.4 % of the pixels different. Tools that wait for an animation frame, such as `jerkall.cjs`, hang with it. It was measured standing; seated is untested.

Then `python .../scripts/tilediff.py BEFORE.png AFTER.png OUT.png`. A tile above 5 % is a question: was this meant? It needs numpy and opencv.

## 4. Tools that mislead

| Tool | Problem | State |
|---|---|---|
| `strip`, `look`, `loop` | once had no `deform()`: 135 sheets rendered twice, 9 reviewers misled | repaired, seen in the code |
| `look` | loaded new acts into an old page | repaired; `DISK=1` gives the old way |
| `crouch, cuff, lights, multi, wrist, zact` (qa/dev), `tools/head.cjs`, `tools/moment.cjs` | still load the present act files into the page given | build the page first |
| all that call `settle({...BASE})` | hide values that are broken on the live page from load | `seatrun.cjs` reports them |
| `tools/same.cjs` | compares at rest | pass says nothing about motion |
| `qa/dev` text results (`bio.txt`, `jk*`) | made on older builds; `bio.txt` is from before the wrist limit | run again |

Test a new tool on three acts: one with an item, one with both hands, one seated. Then plant a fault and see whether it is found.

## 5. Long runs

Time 5 acts first. Lots of about 40 acts, a new browser per lot, results written as they come, run in the background (a call ends after 120 s, at most 600 s). With several teams on the machine a run takes much longer: in the last study round three seated acts took over 90 s. The page is 40 MB: a picture tool once stopped with "page.goto: Timeout 30000ms". That is a busy machine, not a fault of the page; run it again alone.
