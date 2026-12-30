VERDICT: FAIL
CONTENT-HASH: commit 6a7e8c0a (the packet names no lesson hash; unchanged during the review)

## Blocking
- [P1] lesson-01 `log-row` (Investigate): asks the student to keep "your research question", but it is written later, in Challenge. The instruction points at work that does not exist yet. Fix: move `log-row` to the end of the Challenge stage, after `challenge-steps`.
- [P1] lesson-04 `log-row`: sits right after the introduction card, before any call or recording, and says "questions you asked ... and what they answered". Nothing has been asked yet, and on the asynchronous route answers may come after the lesson. Fix: "International contact: keep the two questions on your introduction card. Add your partners' answers when you get them."

## Polish
- [P2] 1280 px, rows of L2, L6, L8, L12: `.ml-add` (templates/site.css) is about 1090 px wide, past the 700 px reading column, on all 15 lessons. Fix: cap it at the column width (38 rem). Shared file, so a separate PR that merges first; it can wait because the text itself wraps in the column.
- [P2] lessons 05, 06, 13, 15: the row asks for what a wrap-up question also asks (hardest fault; change after feedback; peer-review change; partner comment), against brief 17 "no writing twice". Fix: name only the material to keep, e.g. L5 "keep your test log; you need it for the fault question", L15 "keep the comment you got".
- [P2] lesson-08 `log-row`: "the question you sent" is not yet true when the teacher sends the update later. Fix: "the question you wrote for your partner team".
- [P2] lesson-10 `log-row`: "what you changed to make the systems fit" assumes a change; the budget steps ask for none. Fix: "your energy budget table and why you gave power to each system".
- [P3] lesson-08 wrap-up 2: three questions answered in one "because" sentence is crowded. Fix: "One or two sentences, with “because”."

## Checked
- Captures: l02, l06, l08, l12 rows (390, 1280); l08, l12, l16 wrap-ups (390; 1280); log-390, log-1280, log-print-bw.
- Own 390 px captures of the L1 and L4 rows from site/ (in the session scratchpad).
- Row claims against lesson JSON block and stage order for lessons 1–13, 15, 16; lesson 14 out of scope.
- Changed L8, L12, L16 questions: clear British English, legible, no clipping or overflow in the captures.
- Rows of L3, L5, L7, L9, L10, L11, L13, L15, L16 were not looked at as captures (same component).

## Scores
illustrations n/a · typography 4 · English 4 · accessibility 4

---

## Delta review, commit 0a66d8a1 (replaces the FAIL above)

VERDICT: PASS
CONTENT-HASH: commit 0a66d8a1

Both P1s are fixed: the L1 row now follows the challenge steps, where the research question is written; the L4 row asks only to keep the card and add the answers later. The earlier P2s on L5, L6, L8 and L10 and the P3 on L8's wrap-up are fixed; the L13 and L15 rows no longer repeat the wrap-up question.

### Blocking
None.

### Remaining
- [P2] Mission Log "How to use it": "optional, also when the wrap-up of a lesson suggests one" is weaker than what the wrap-ups say ("Write your entry in your notebook"), so a student may read two different rules. Fix: "... optional, even if the end of a lesson tells you to write one."
- [P2] unchanged: `.ml-add` is wider than the reading column at 1280 px (shared CSS, separate PR).
- [P3] L13 row: "your section after it" is unclear. Fix: "your section as you changed it after the review".

### Checked
- Own 390 px captures from site/: rows of L1, L4, L5, L13, L15, L16; L7 wrap-up; Mission Log intro and entry lead; Mission Control card.
- Updated log-1280 and l08-wrapup-390.
- Diff 6a7e8c0a..0a66d8a1 for all reworded texts (L6, L7, L8, L10, L12 rows from the diff); no clipping or overflow in the captures opened. Print layout not rechecked.
