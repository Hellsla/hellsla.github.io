VERDICT: PASS
CONTENT-HASH: 7f2c383f6f416450

## Blocking

## Polish
- content/fi-easy/FY6/fy6-10/inquiry.json (koe-2 conclusion `model`) — with two positive charges the lines do not end on a charge but run off the screen; the model answer is right as written, but a short "kun toinen varaus oli negatiivinen" before "Ne päättyivät negatiiviseen varaukseen" would match what the student sees in both cases — optional.

## Checked
- lesson.md:227 Yleinen virhekäsitys: "kummankin varauksen kaksinkertaistaminen nelinkertaistaa" is correct (both charges doubled, product ×4, F ∝ q1q2); consistent with line 119 ("toinen varaus kaksinkertaistuu → voima kaksinkertaistuu") and the action–reaction claim.
- koe-2 intro: the new *Kenttäviivat* step uses a real control (sim.js `selField`, label `kentta` = "Kenttäviivat" in lang/fi-easy.json); q1 and r stay locked, the field select is not, so the step can be done.
- sim.js fieldLines: traced forward from positive and backward from negative charges, heads oriented along E; lines leave + and end on −, so the new model answer and criterion match what the sim draws.
- New criterion (lines outward from +, inward to −) agrees with the glossary's *pistevaraus* entry and the lesson's qualitative point-charge field (slot täsmennys); asks only what the prompt now asks.
- Field-line direction treated qualitatively, within FY6 scope; no guardrail breaks in the diff.
- Teacher-approved figure pictures: carried, not judged.
