# Test tools of the MiraZ project

Run in `<PROJECT>`. PAGE is a built page (never the live one while someone edits it). Give every run a new output name.

## Pictures
| command | shows |
|---|---|
| `node qa/dev/look.cjs PAGE OUT.png W H COLS outfit@hair@zoom@vx@vy@act@t@dye@face ...` | any moment. Zoom .95, vy -560: head to waist. Zoom .5, vy -220: whole body |
| `node qa/dev/strip.cjs PAGE OUT.jpg outfit id,id [zoom] [vy] [fix.json]` | 14 moments per act, start to release |
| `node qa/dev/arm.cjs PAGE outfit act side from to` | arm values over time |
| `node qa/dev/pit.cjs PAGE OUT outfits angles` | armpit at raised angles 44-140 |
| `node qa/dev/swin.cjs PAGE OUT outfit act zoom vx vy t1,t2` | seated act |
| `node qa/dev/neck.cjs PAGE OUT outfit@yaw@lean` | seated neck, head pitch by lean |
| `node tools/joints.cjs OUT.jpg` | joints over every outfit |

## Numbers
| command | flags |
|---|---|
| `node qa/dev/jerkall.cjs PAGE outfit [ids]` | jolt = largest change of joint speed in one frame. Over 8 is visible. Landings 31-45 and cuts may stay |
| `node qa/dev/armpop.cjs PAGE` | one-frame moves over 60 units |
| `node qa/dev/gmin.cjs PAGE` | shortest forearm; under .15 bad |
| `node qa/dev/trace.cjs PAGE act outfit t0 t1 "exprs"` | prints parameters around a bad frame |
| `bash qa/dev/anat.sh PAGE OUTDIR [outfit] [only]` | joint angles; then `qa/dev/anatrep.py OUTDIR` with a Python that has numpy. Its limits differ from the engine |
| `PG=PAGE node tools/body.cjs FILE.json [only=ids]` / `prop` | balance, foot slide, speed, jump / proportions. Without PG it measures `MiraZ.html`; the same holds for `tools/joints.cjs` |
| `node qa/dev/allrun.cjs PAGE` | only that nothing crashes |

## How to use them
- Numbers sort, pictures decide. Order: 60 fps numbers for all acts, `strip` for the worst, `look` at zoom 2 or more for the joint.
- 20 stills of a 5 s act catch a one-frame fault only 7 % of the time. An act called "ok" from 22 stills had jumps of 136 and 158 units.
- A sheet with 258 pixels per figure passed a fault that is plain on the live page: an elbow was 15 pixels wide.
- Check the crop: one proof picture had the hands cut off, another showed fists 20 pixels wide.
- Short lots, a new browser each. One tab crashed after 16,000 to 44,000 stepped frames; playback at real speed did 101,438 without trouble.
- A jump at .03 s after a hard reset is usually the test. Repeat after 1 and 3 s of idle.
- Run acts one after another as well. Many faults appear only when one act follows another.
- Older tools (crouch, cuff, lights, multi, wrist, zact, head, moment) load the act files of the folder over an old page: useless for before and after of acts.
- Three agents editing the same functions at once wasted a round. One owner per function; look for the same correction made twice.
- A rule that switches on by threshold makes jumps. Feed its target into a critically damped spring (14 rad/s): 85-128 became 4-8.
- Speed: cache sine and cosine of joint angles, skip zero weights, then prove that every point lands in the same place.
