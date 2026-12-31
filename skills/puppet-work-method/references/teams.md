# Inspector, judge and repair teams

The short rules of this project. For a check of more than about 10 acts, use the prompts, schemas and card script of the skill `puppet-review-team`; where the two differ, that skill is the more detailed one.

From `qa/retro/web/review-method.md` and the reports p02, p04, p08, p11, p12. Existing prompts: `<PROJECT>/qa/dev/BRIEF.md` (repairer), `qa/fix/CHECK.md` (judge, 9 points).

## 1. Order

1. Copy the page, note its hash. Everybody works on that file until the round ends.
2. Try the picture tool on three acts against the live page.
3. Run the numbers. Finders get the worst moments with their lot.
4. Finders write cards. Judges confirm. Cards are grouped by cause.
5. Repair starts with the first confirmed group; it does not wait for the last finder.
6. Judge looks again: same crop, then around it, then the siblings.
7. The open list is printed at publishing. Nothing leaves it without a judge.

## 2. Fault card

`qa/fix/confirmed.json` (written by `qa/fix/prog.py`) holds the judges' results with `id, what, real, kind, grade, remedy` but no `state`, and may hold one fault several times. Merge the repeats and add a state before using it as the open list.

One JSON object per line; `scripts/gate.sh` reads `id`, `grade`, `state`, `what` from `qa/fix/open.jsonl`.

```json
{"id":"a07-3","page":"<hash>","act":"wave","outfit":"o_school","t":1.42,"side":"screen left","part":"elbow","what":"white gap between sleeve halves","should":"sleeve closed","size":"40 units","crop":"qa/rv/a07/3.png","tool":"rv.cjs","grade":2,"state":"open","cause":""}
```

- Grade 3: anyone sees it at once (broken or missing limb, flash). Grade 2: looks cheap or unnatural at normal size. Grade 1: only when enlarged. 3 and 2 stop publishing.
- State: `open`, `closed`, `tool` (the picture tool's fault), `meant`, `unknown`. `unknown` stays on the list.
- "Screen left", never "left": her left is the other side.

## 3. Roles

| Role | Gets | Gives | Must not |
|---|---|---|---|
| Finder | at most 12 acts, the tool, the list of regions | per act one line per region: ok, fault, or cannot see | read the builder's report; write "looks fine" for a whole sheet |
| Judge | the card, another tool, the frozen page | real, tool, meant, unknown, with own crop | trust the finder's crop |
| Repairer | one cause with all its cards, own copy | change, before and after, what was not checked | close a card; touch other files |
| Merger (one) | all changes | one build, the gate | take a whole file from a worker |
| Study | **one clip** | time stamps, measured values, lesson, what is a guess | summarise a clip it did not step through |

Regions for a finder: face, hair, ears, neck, collar, each shoulder, elbow, wrist, hand, item, chest, waist, hem, legs, feet, tail, shadow.

**Plant tests.** Two known faults and two clean acts in each lot. If a planted fault is missed, the lot is done again larger. If a clean act is reported, judge that finder's cards more strictly.

## 4. Splitting and merging repairs

- Split by file or function. One owner per function, one owner per act id. While the main worker edits `rig.js`, others hand in a described change.
- Each worker: own `app` copy, own picture folder, own page name. Build with `APP=copy python tools/build.py qa/dev/x.html`.
- Merge three ways with the common original (`git merge-file` or `qa/dev/merge3.py`). Remove CR from all three first. Load test after each merge.
- Start as many as there is separate work. Nine clips took 16 min with nine agents; three agents in one function took 3 h 10 min.
- All share one graphics card, so render runs slow each other. Leave long number runs to one agent.

## 5. Rival designs

When form or taste is open: two or three designs on copies, same poses, one sheet with labels A, B, C, and a list of what must stay. A judge may sort out broken ones. The choice between sound ones is the owner's. Choosing from labelled boards worked at the first try (old0).

## 6. What a finished agent must report

What changed and where; the number before and after; the pictures looked at and their size; what was not looked at; what is still wrong. A report without the last two is sent back.
