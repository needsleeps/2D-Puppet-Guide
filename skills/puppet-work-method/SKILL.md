---
name: puppet-work-method
description: How to work on the MiraZ puppet (or a similar 2D rig) without going in circles. Order of work for a repair, the stop rule after two failed rounds, what to check before showing, how to run inspector, judge and repair teams, and how to report to the owner. Use at the start of every MiraZ repair or feature, when the owner reports a fault or repeats one, when a repair failed twice, before publishing MiraZ.html, and before starting several agents on it.
---

# Working on the puppet

Built from the reports of several days of work on one project (reports not included). How to draw or move a part is in the skills of that part (list at the end). Numbers without a source here have it in the reference named beside them. "(guess)" marks a rule that was not measured.

Read when needed:
- `references/ledger.md`: which fault themes came back. Read before promising that something is fine.
- `references/fixes.md`: which repairs worked, which circled, and why. Read at the first failed repair.
- `references/checks.md`: gate, picture sizes, tool commands, tools that mislead. Read before judging or publishing.
- `references/teams.md`: roles, fault card, prompts, merge rules. Read before starting agents.
- `references/owner.md`: how to report, standing wishes. Read before the first answer.

## 1. Order of work for one fault

1. **Say the request back in one sentence**, with the standing goal. If a question was asked, answer it in two sentences before the next tool call.
2. **Crop the picture or clip that was sent and list everything inside the circle.** In an earlier round one circle was read as torso only; the arms were meant too.
3. **Reproduce it on the live page, in the mode the owner uses.** The old head turn was judged on rendered clips while the live page played other motion.
4. **Isolate it.** Show the layer alone on green, or hide one part at a time, or print the value in every frame. This found causes in 16 to 68 s that blind edits had missed for rounds.
5. **Put a number on it, over every outfit, hairstyle and act**, worst first. The number is what the repair must change.
6. **Choose the kind of repair.** Three or more cards with one cause: engine rule. One act: data. Two drawings that never belonged together: redraw in one piece at 1 px = 1 unit.
7. **If the form or timing is new, measure 3 to 5 finished examples first** (skill `puppet-study-first`). Study came after building for shoulders, cheek, lashes and chest, and each circled.
8. **Sheet of the whole range, one variable**: fold 0 to 180 degrees; yaw 0, 12, 24, 34 to both sides with pitch -12, 0, 12, 18, 21; 7 hairstyles; 12 outfits; standing and seated.
9. **Smallest edit.** Back up, assert that the old text occurs exactly once, `node --check`, delete the old output picture, join the steps with `&&`. Old pictures were read after a crashed edit or render at least four times.
10. **Look at the same crop before and after, then at everything around it.** The "before" picture must show the known fault, otherwise the test cannot see it.
11. **Do all siblings**: other side, other outfits, other hairstyles, seated.
12. **Watch it as a film at full speed**, then the gate, then publish, then report.

Change one property at a time. Ten pictures of line and paint (V3 to V11) failed with several changed together; V12 changed saturation only, between two known limits, and was accepted.

## 2. Stop rule

Count rounds per fault. A round is one edit that was built and looked at. **After two rounds without a cure, or when the same spot is named a second time, stop editing** and do one of these:

- hide the parts one by one, or view the raw layer and each half of the limb alone;
- print pivot, hidden share and layer order for every state in one table;
- measure the whole chain, not the last link (body, chair, desk, hand: the desk was 156 units too high while the hands were nudged more than 10 times);
- study finished examples for 20 minutes;
- replace the part: redraw it, or return to the last approved picture.

Also stop when:
- the best fit removes under 25 % of the error, or the best value lies at the end of the range: the model is wrong, not the number;
- the same constant is being set a third time;
- a test run crashed twice: make the lots smaller, do not hunt the crash (over 2 h lost, cause never found);
- a new feature is about to be built on a base that was refused.

## 3. Before showing it

Details and commands: `references/checks.md`.

1. From `<PROJECT>`, in Git Bash: `bash <SKILLS>/puppet-work-method/scripts/gate.sh qa/dev/PAGE.html` (the scripts named below are in the same folder). It stops on page errors, broken numbers, folded arms, overflow and open faults of grade 2 or 3. It says nothing about looks. "405 acts, 0 errors" was true three times while faults were plain to see within minutes.
2. Pictures at a size where a fault can be seen: at least 10 px per 100 units for the body. On a small sheet (5.2 px) a blind test found 3 of 11 planted faults, on a large one (9.6 px) 10 of 11. Elbows, hands, neck, face: about 30 px per 100 units (guess).
3. Moments chosen by the numbers, not evenly spaced. Twenty stills of a 5 s act catch a one-frame fault 7 % of the time.
4. Fix random seed and clock before the page loads, then compare tile by tile with `scripts/tilediff.py`. A hole of 80 units is 0.0097 % of the picture but 15 % of its worst 20 px tile.
5. Seated acts are separate: `scripts/seatrun.cjs`. `allrun.cjs` does not play them.
6. Every joint that was touched, zoomed, in all 12 outfits.
7. Publish only if each step passed (`&&`), with a rollback copy and a line in `qa/AUDIT.md`. Confirm with `cmp` that the published file is the tested one.

Ask one last question: what would a reviewer circle in 15 seconds?

## 4. Words that may be used

| Word | Only when |
|---|---|
| "built" | it is in a test page |
| "checked" | say what was looked at, at which size, and what was not |
| "published" | `MiraZ.html` was replaced and `cmp` agrees |
| "approved" | the owner said so. No new complaint is not approval |
| "all fixed", "clean", "gone" | never before the owner has looked. Say it is waiting for review |

A listed known fault is a fault left in. Repair it, or say what blocks it.

## 5. Teams

Details, card and prompts: `references/teams.md`. The short form:

- **Freeze the page** (copy and hash) and try the tool on three acts first. Reviewers were once misled by 135 sheets from tools that did not deform the mesh.
- **Finder, judge and repairer are three different agents.** The judge renders again with another tool. The builder never closes a card.
- At most 12 acts per finder, with 2 planted faults and 2 clean acts in each lot.
- **Group by cause before repairing.** Split repairs by file or function, never by outfit on shared code. Three agents in the same functions cost 3 h 10 min; 2 of one agent's 6 repairs were used.
- Study: one agent per clip. Repair: each worker has its own copy of `app` and its own picture folder.
- An agent's verdict on beauty is an opinion. The owner decides.

## 6. Test tools can lie

Check the tool when all results are bad, all are good, or nothing changed after an edit.

- Test tools call `settle({...BASE})`; the live page calls `settle({},1)`. In the last study round this hid six mouth values (`press teeth bite tOut tUp tSide`) that are NaN on the live page from load, because `P` in `rig.js` has no start value for them (seen again on build n20). `seatrun.cjs` reports such values as BROKEN FROM LOAD.
- `crouch, cuff, lights, multi, wrist, zact` (qa/dev) and `tools/head.cjs, moment.cjs` load the present act files into an older page.
- Stills cannot show softness, jerk or timing.

## 7. Record in the same minute

A correction by the owner goes into the skill of that part, with number and date, before the next edit. A new fault goes into the open list. When something is approved, write down the file, the hash and the exact words of the approval, and keep the picture untouched as the base.

## Related skills

Study: `puppet-study-first`, `puppet-frame-compare`. Face: `puppet-head-turn`, `puppet-expression-acting`, `puppet-mouth-tongue`. Body: `puppet-body-acting`, `puppet-walk-locomotion`, `puppet-soft-physics`. Desk, keyboard, mouse and held things: `puppet-scene-light/references/desk-and-props.md`. Art: `puppet-character-design`, `puppet-part-cutting`, `puppet-skin-shading`, `puppet-scene-light`, `live2d-from-image` (external, not included). Teams: `puppet-review-team` (prompts, schemas, card script for large checks).
