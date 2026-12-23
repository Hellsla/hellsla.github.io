VERDICT: PASS

Pedagogy review of the text and figure corrections to Transatlantic Space Camp (diff of `claude/tsc-korjaukset`). All paths are under `jaksot/transatlantic/`.

## Critical

None.

## Major

**M1. The A1 question is changed in one place only.**
- Files: `jakso.json` (project card A1), `lessons/lesson-02.json` (last project teaser), `lessons/lesson-06.json` (projects table, row A1).
- New: "How does the material of the wall layer change how much a warm container cools?"
- Unchanged: "you will test how material and thickness change how fast a warm container cools" (lesson 2) and "How do material and thickness change how fast a warm container cools?" (lesson 6).
- Why: a student choosing A1 in lesson 6 reads a question with two variables, while the project page changes the material only and keeps the thickness the same where possible. This breaks the one-variable rule taught in the same lesson.
- Proposed: lesson 6 row: "How does the material of the wall layer change how much a warm container cools?"; lesson 2: "you will test how the material of the wall layer changes how much a warm container cools."

**M2. The article numbers are tied to Lesson 8 only.**
- File: `lessons/lesson-13.json`.
- New: "Do the numbers in Results, Discussion and Conclusion match your test record from Lesson 8?"
- Why: lesson 12 tells the team to bring the before-and-after table and two test records, and calls that table the main evidence. A team that reports version 2 would find "wrong" numbers and might replace them with the version 1 values.
- Proposed: "Do the numbers in Results, Discussion and Conclusion match your test records (Lesson 8, and Lesson 12 if you report version 2)?"

**M3. The challenge introduction of lesson 5 gives build C an impossible step.**
- File: `lessons/lesson-05.json`.
- New: "For build C, one partner does it once and you compare every row. Then your partner causes one fault on purpose, with the power off, by pulling out one end of one wire, and you find it with the checklist."
- Why: build C is on paper. It has no wires and no power. The alternative "changes one number in the sheet" appears only in brackets in step 3, which also begins "Disconnect the power". "Does it" has no clear referent.
- Proposed (introduction): "For build C, give your partner the table and the rule once and compare the decisions row by row. Then your partner causes one fault on purpose: in builds A and B by pulling out one end of one wire with the power off, in build C by changing one number in the sheet. You find the fault."
- Proposed (step 3): "Builds A and B: disconnect the power ... Build C: your partner changes one number in the sheet without telling you which one. Find it and write what you checked, in order."

**M4. Lesson 8 does not tell a team with a long test what lesson 6 promises.**
- Files: `lessons/lesson-06.json` (new), `lessons/lesson-08.json` (unchanged activity list).
- New in lesson 6: "A longer test, up to about 40 min, works only if you write the update while the cups cool and leave the second test for lesson 12."
- Lesson 8: "Essential · Look at your failures, change one thing and test again (10 min)."
- Why: the 40 min limit depends on this exception, but in lesson 8, where the team acts, the second test is still Essential. A team with a 39 min test cannot finish and is not told what to drop.
- Proposed (end of Step 2 or in the activity item of lesson 8): "If your test takes more than about 25 min, write the update while you wait and do the second test in Lesson 12."

## Minor

1. `lesson-10.json`, "Read the names of the systems in the table below ... how many of the eight systems do you think must stay on?" The minimum column beside the names already shows a 0 W system, so the answer can be read off, and nothing later returns to the guess. Proposed: put the question before the table is in view, for example give the eight names in the sentence, or ask "which two systems will you give the spare power to?"
2. `lesson-10.json`, "Find a plan that gives both the cabin heater and the radio more power than in your first plan." This has no solution if the first plan already leaves all other systems at their minimum (a likely first plan). Add: "If no other system can give up power, say why it cannot be done."
3. `lesson-16.json`, "Do this at home with your final Mission Log entry". The entry is written in class (wrap-up, 5 min), and the homework list does not name this task. Proposed: "Do this at home, after the lesson; use your final Mission Log entry", and add one item to the homework list.
4. `lesson-04.json`, "The challenge puts together what you did in Today's work: your team, your research question and your roles." The challenge steps also ask for a method in three steps and a named user. Proposed: "The challenge starts from your team, research question and roles, and adds a method and a user."
5. `lesson-13.json` and `jakso.json` (Book Club IV). The card now allows "or, if you have finished it, the pages your teacher names again", but lesson 13 still says only "The reading before the lesson is the last section of your book". Add the same alternative there. Wording in `jakso.json`: "or, if you have finished the book, read again the pages your teacher names".
6. `jakso.json`, comparing books: "The others listen to a mixed group ..." stands between the description of the mixed group and "The mixed group compares ...". Move it after that sentence. Lessons 10 and 13 have it in the right place.
7. `jakso.json`, D3: "for each unit roll a die ... (with four users, 1 to 4 ...)". The scenarios may have five users. Add "with five users, 1 to 5, and roll again on 6". By hand, with 10 tries, at least 5 runs and 2 or 3 scenarios, this is well over a thousand rolls; suggest a smaller supply or fewer runs for the hand version.
8. `jakso.json`, D3 theory: "These two simple rules are good at different things." Only one rule has been named before this sentence. Proposed: "Compare two simple rules. Each is good at a different thing."
9. `jakso.json`, B2: the added sentence gives facts but no advice. Add: "So for snow and sea temperature, a winter month works."
10. `jakso.json`, D1 and Mission D: "how many faults it catches (the share of faults caught)" mixes a count and a share. Proposed: "what share of the faults it catches".
11. `lesson-05.json`: "breadboard" appears in the equipment table and is explained only in the troubleshooting table. Move the explanation to the first use.
12. `lesson-08.json`, example update in the solution: it leaves out "What did you notice about our test?", which Step 4 asks for. Add it.
13. `kuvat/c2-grid-routes.svg`: in the row-by-row grid the detour round the obstacle shares segments with the earlier row and reads as a fork. A small offset or an arrowhead would show the order.

## Checked

- Every changed line of the diff, with the unchanged text around it and the related lessons and project pages.
- Time budgets: lesson 6 (40 min limit, 39 min example, exercise 4), lesson 8 (10 + 25 + 10 + 10 = 55 min), lesson 12 (repeat of version 1 inside the 20 min), lesson 16 (wrap-up 5 + 2 + 3 min). Apart from M4 they add up.
- Book Club instructions in lessons 4, 7, 10 and 13 and on the Book Club page.
- Model answers against the changed tasks (lessons 3, 5, 6, 8, 9, 13, 15); build C counts against the table (400: three switches; 300: one).
- Changed figures on the two before/after sheets, and the zoomed Pale Blue Dot picture against its new description.

## Not checked

- Page captures were not available, so layout, figure size on a phone and the placement of the new closed box in lesson 5 are not judged.
- Simulations were not run (the sand note was compared with the model text only).
- Factual claims and links (Artemis II, Motiva, part values) were not verified against their sources.
- Problems in unchanged text were ignored unless a change contradicts them.

## Round 2

Review of the fixes listed in `KATSELMOINTIKORJAUKSET.md`, checked in the uncommitted diff and in context. The findings above describe the text before these fixes. Verdict now: PASS. No Critical or Major finding remains.

### Majors

- **M1, resolved.** Lessons 2 and 6 now use the material-only question of the A1 card. The remaining "material and thickness together" sentences in lesson 2 describe the lesson 2 cup test and are right there.
- **M2, resolved.** Lesson 13 names both test records.
- **M3, resolved.** The introduction and step 3 of lesson 5 give build C a step it can do, and keep the power and wire instructions to builds A and B.
- **M4, resolved.** Lesson 8 now says what a team with a long test leaves for lesson 12, lesson 6 says that only the changed version is tested there, and lesson 12 allows the same number of tries as for version 1. One round of three cups (about 13 min) fits the 15 min test slot of lesson 12.

### New Minor findings from the fixes

1. `lessons/lesson-12.json`: the activity item ("at least five tries (15 min)") and the table row "Your new test record, at least five tries" still ask for five, while Step 4 now allows fewer for a long cooling test. Add "(long cooling test: as many as for version 1)" or say "see Step 4".
2. `lessons/lesson-12.json`, Step 3 (unchanged): "test version 1 again too, in about five of your twenty minutes" cannot be done with a cooling test, and lesson 6 now says that only the changed version is tested. Suggested addition: "For a long cooling test, run one cup of version 1 beside the cups of version 2."
3. `lessons/lesson-16.json`: "Use your final Mission Log entry too; ... Use your Mission Log, ..." repeats itself. The first of these sentences can be dropped, keeping "Do this at home, after the lesson; it is not part of the 75 min."

### Other fixes

The changes in lessons 10 and 11 and in `jakso.json` (driver module, order of the mixed-group sentences, the two simple rules) are clear and create no problem. The Minor findings listed as not done stay as above. Page captures and simulations were again not checked.
