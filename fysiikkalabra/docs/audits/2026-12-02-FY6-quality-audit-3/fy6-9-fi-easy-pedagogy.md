VERDICT: PASS
CONTENT-HASH: 2594c60d5ab9214c

## Blocking
(none)

## Polish
1. inquiry.json koe-2 intro — it names the threshold ("alle ja yli $4{,}04\,\text{V}$") that answers the experiment's own question "Millä laturin jännitteellä virta vaihtaa suuntaa?". The prediction can still be refuted (it starts at 3,6 V), but the student reads the answer before measuring — fix: give the value range 3,6–4,6 V only and let the table show where the sign changes. Minor.
2. inquiry.json hook vs simulation — the hook says the last 10 % takes "melkein yhtä kauan kuin koko alkuosa" and the phone warms; the model (4,5 V, 2,0 Ah) gives about 0,3 h for the last 10 % against 0,57 h for the first half (checked by solving E' = 0,8(4,5 − E)). A student who compares sim to hook sees a mismatch, and the real constant-current/constant-voltage mechanism is only a paragraph in "Miksi lataus hidastuu lopussa". Fix: have the reflect prompt (or the Käsitetehtävä) ask which part of the phone case the simple model explains and which the electronics does. Minor.
3. exit-ticket.json — both questions test capacity and akku vs paristo; neither tests the lesson's core (current falls as E rises, I = (U_lat − E):(R + R_s)). Fix: replace question 1 (a conversion practised in exercises) with a short why-question on the hook. Minor.
4. lesson.md "Kaava" — the energy formula carries the MAFY name "sähkökentän tekemä työ" under the text "akkuun varastoitunut energia"; an S2 reader meets two names for one quantity. Fix: one sentence linking them, or use the name only in the kaavat fence. Minor.
5. Workload — two predictions, three experiments, conclusion, reflect, example, error-spotting, transfer, exercises, checks and exit ticket; the optional flags on koe-3, pohdi and tarkistus-3 keep it near an hour, but the only explanation check (tarkistus-3) is optional, so the core path never has a why-answer after the conclusion. Fix: leave as is or make tarkistus-3 core. Minor.

## Checked
- Learning path: prerequisites (Ohm, Kirchhoff, source voltage, power) are cited with chapter names; the slot's goals (capacity Ah/Wh, charging circuit) are covered, nothing beyond.
- Predictions come before evidence; each distractor feedback names its misconception. Model numbers (I 2,2 → 1,5 → 1,0 A; E 4,04 V; −0,88 A; 4,17 V; 0,66 A; 84 %) recomputed and consistent.
- Example has seven stages, one step each, symbolic before numeric; the check recomputes from the charger side.
- Paragraphs under 120 words, sentences short; terms (nimellisjännite, akku, paristo) explained at first use; Finnish case endings after number+unit correct.
- Tarkista: concept item uses real misconceptions; the numeric item (6,0 A) is correct with the two natural mistakes as feedback.
- Not checked: captures (none made), phone rendering, the simulation in motion; exercise set (reviewed apart).

## Scores
- 2 Activities: 4 — predictions and experiments fit the topic; threshold given away in koe-2 intro (Minor).
- 3 Lesson form: 4 — figures follow their paragraphs by source and aria text; captures not seen.
- 4 Exercises/solutions: 4 — complete solutions, real mistakes; exit ticket misses the core (Minor).
- 5 Finnish: 5 — clear, glossary terms right, no errors found.
- 6 Phone usability: 3 — not verifiable without captures.
