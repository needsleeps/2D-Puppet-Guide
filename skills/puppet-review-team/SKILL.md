---
name: puppet-review-team
description: Run inspectors, judges and repairers over many acts, faces or outfits of a 2D puppet so that faults are really found, confirmed, repaired once at the cause and closed by someone else. Holds ready prompts, output schemas, sheet layouts, pass or fail limits, planted-fault tests and a script that finds cards without verdict and groups them by cause. Use when more than about 10 acts, faces or outfits must be checked, before a large release, after an engine change that touches every act, when choosing between rival versions, or when earlier reviews called something clean and the owner found a fault.
---

# Inspectors, judges, repairers

For one fault work directly with `puppet-work-method`; a team costs more than it gives there. That skill holds the order of work, the stop rule, the gate and merging of code. This one holds what each agent is told and when a result counts.

- `references/prompts.md` prompts and schemas: inspector, judge, repairer, closer, preference judge, clip student. Copy, fill in the capitals.
- `references/limits.md` what fails, by body part, and what is only style.
- `scripts/cards.py` checks the lots: cards without verdict, planted faults missed, groups by cause, open list for the gate.
- Sheet sizes and commands: `puppet-frame-compare/references/sheets-and-tools.md`.

## What the last rounds showed

Runs of the last round, 423 acts and 30 sheets of faces, counted from their journals while the repairs were still going:

- 25 finished pairs: 944 faults reported, 1,046 verdicts, yet 24 items had no verdict, 15 of them grade 2 or 3. Nobody noticed. -> **Count cards in and verdicts out.**
- Counted again the same day from the two journals, 31 pairs (14 + 17): 1,229 faults, 1,361 verdicts, 1,344 of them "real" (99 %). Either the inspectors were very good or the judges agreed too easily; nobody can tell, because no false card was planted. An earlier round with a planted check threw out two false faults (`pad_lose`, `phone_scroll`). -> **Plant faults for inspectors and false cards for judges.**
- About 39 % of the confirmed cards (523 of 1,344) were engine or art faults, not faults of one act. Repairing them act by act would have been wasted. -> **Group by cause before anyone repairs.**
- Nine reviewers once judged 135 sheets from a tool that did not deform the mesh. -> **Try the tool first.**

## Order of a round

1. **Freeze.** Copy the page, write down its hash. Nobody works on another build until the round ends.
2. **Try the picture tool** on three acts against the live page: one with an item, one with both hands, one seated.
3. **Numbers first.** Per frame: jolts, folded arm, wrist, foot slide. Every lot gets the worst moments of its acts.
4. **Make lots.** At most 12 acts or 30 faces per inspector. In each lot 2 planted faults and 2 clean acts, known only to you. Plant by a small change in a copy (hand mirrored for 6 frames, sleeve edge open 80 units, one finger layer missing, one jump of 120 units). Hair, tail and seated acts get their own lot.
5. **Inspect.** One line per region: ok, fault or cannot see. "Cannot see" orders an enlargement. No enlargement, no "ok" for hands, elbows, neck, waist.
6. **Judge.** Another agent, another tool, own crop. In each batch 2 false cards. One verdict for every card.
7. **Check the lots** with `cards.py`. A planted fault missed -> the lot is done again, larger. A false card confirmed -> that judge's whole batch goes to another judge.
8. **Group by cause.** Three or more cards with one cause = one engine repair.
9. **Repair.** One owner per function and per act id, own copy of the app, own picture folder. Start with the first confirmed group, do not wait for the last inspector.
10. **Close.** The judge, not the repairer, renders the same crop before and after, then the whole figure, the other side, other outfits, seated. Then the card is closed.
11. **Gate and publish** by `puppet-work-method`. Print the open list with it.

Stop a card after two failed repairs: look for the cause (hide layers one by one, print the value in each frame) or replace the part.

## Rules for every agent

- One question per judge. "Is anything wrong and is it pretty" gets a vague yes.
- "Unknown" and "cannot see" are allowed answers. Guessing is not.
- Silence is weak evidence. In a test of 13 vision models the best named 40.7 % of small changes, but invented a change on only .4 % of equal pairs (arXiv 2605.29615). So a firm report deserves a look, and "nothing found" does not mean clean.
- The inspector does not get the builder's report, nor what was repaired.
- No picture, no fault. No fault text without second, screen side and part. Always "screen left", never "left".
- One worker per clip in studies, one owner per function in repairs.
- An agent never writes "passed" or "beautiful" about looks. It writes "no fault found at N px per 100 units in these moments". Taste waits for the owner.

## Grades

| Grade | Meaning | Effect |
|---|---|---|
| 3 | anyone sees it: broken, missing or turned limb, tear, flash, jump | stops publishing |
| 2 | looks cheap or unnatural at normal size | stops publishing |
| 1 | only when enlarged | goes on the list |

Verdicts: `real`, `tool` (the picture tool made it), `meant`, `unknown` (stays open).

## Choosing between versions

First let a judge throw out versions with grade 2-3 faults. For the rest: two separate pictures named X and Y, same pose, same crop. Three judges with one question each (anatomy, softness, face, silhouette). Every pair twice with the order swapped: a pairwise judge kept its winner after the swap only 57-82 % of the time (arXiv 2406.07791). No winner in both orders = tie. Ties and matters of taste go to the owner as a labelled A / B / C board.

## Finished means

Every lot looked at, every planted fault found, every card with a verdict, every closed card with a before and an after picture, open cards listed by grade. Anything less is reported as it is, with what was not looked at (other outfits, seated, film speed).
