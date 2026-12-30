VERDICT: FAIL
CONTENT-HASH: b0e5ca40c4978951

## Blocking
- inquiry.json:85, 127, 169 — **A**. All three experiments say "Press *Reset*", and :127 adds that the atom then has 11 protons, 12 neutrons and 11 electrons. The button that sets the initial state is *Set up*. *Reset* (Finnish *Nollaa*) unlocks the sliders, sets 6/6/6 (carbon-12), clears the table and disables *Record* (templates/inquiry.js:522). In Experiment 2 the student therefore gets carbon, not sodium, and cannot record. — Write "Press *Set up*" in all three (Finnish: "Paina *Alkutila*"; en/ke1-7 already uses *Set up*).
- inquiry.json:98–100, 140–142, 182–184 (`names`) and 115, 157, 199 (`label`) — **A**. The quantities are in Finnish on the English page: "protonit = 11", "Varied: elektronit", table column "varaus". The measured charge is not named to the reader, although the conclusion asks about "the charge". — "protons", "neutrons", "electrons", "charge".

## Polish
- lesson.md:438–441 and 484, 485, 536, 537 (figures kuorimallit, ionit) — the list comma has become a full stop: "2. 4", "2. 8. 1", "11 p⁺. 11 e⁻". Carbon's "2. 4" can be read as the decimal 2.4, and the text writes 2, 8, 1. — Use list commas: "2, 4", "2, 8, 1", "11 p⁺, 11 e⁻" (the {,} of lessons/KE1/ke1-3/figures.py is a separator here, not a decimal comma).
- inquiry.json (liekkikoe, `criteria`) — a student who did not see the demonstration does only step 1, but criterion 2 concerns the unknown sample. — "If I saw the demonstration, I compared …".

## Checked
- Recomputed: Na 11 p, 12 n, 11 e; Ca²⁺ 18 e; Cl⁻ 18 e; ³⁷Cl 20 n; 2n² = 2, 8, 18, 32; electron mass 1/1836 ≈ 1/1840.
- Chlorine: 35.45 gives about 76 % chlorine-35, so "about three quarters" holds.
- Shell filling is limited to Z = 1–20 where it is used; the potassium explanation is right for the level.
- Excitation, photon energy and colour, and the limit "more energy levels than shells" are correct.
- Figures: electron and nucleon counts match labels and text; Na → Na⁺ and Cl → Cl⁻ conserve protons.
- Simulation code: A, q and filling 2, 8, 8, 2 follow the lesson; its own English texts are correct.
- Choices: exactly one correct option each; distractor feedback, transfer task and exit ticket are correct.
- Safety text of Experiment 3 says the same as the Finnish one. I do **not** approve it for publication: the teacher approves it.
