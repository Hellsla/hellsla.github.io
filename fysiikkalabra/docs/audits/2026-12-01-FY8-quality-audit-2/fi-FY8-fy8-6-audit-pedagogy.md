# Audit (pedagogy): fi FY8 fy8-6 LEDin valo ja Planckin vakion mittaaminen

VERDICT: PASS (audit; no Blocking item)
CONTENT-HASH start: a3dea478ae5c304c (exercises 7a46917d3f0bf707)
CONTENT-HASH end: a3dea478ae5c304c (unchanged)
Scope: lesson, inquiry.json, exit ticket, exercise set + solutions; captures 390 px (sim, figures 5 and 8). Earlier PASS reports not relied on.
Recomputed (numpy): all exercise answers L1-01..L3-05, fits of L2-05 (1,857 V), L2-08 (k 3,976e-15, SE 0,21e-15), L3-01 (6,748e-34), L3-04 (6,742e-34), aineisto (6,494e-34), L2-06 (5,86/6,33/6,87e-34), sim values of ennuste-1/2 (softplus, R 18 ohm). All hold.

## Findings

### Major
1. **Slot goal "spektrejä vertaileva mittaus laserdiodilla" has no student activity.**
   inquiry.json has no activity on the spectra; the comparison is a schematic figure ("kuva on suuntaa-antava") and one paragraph in lesson.md ("LED, laserdiodi ja hehkulamppu"). Only L2-07 (optional exercise) has spectrum data, and no task has the student compare lamp/LED/laser. Fix: add a short `interpret` activity with a table of three spectra (peak, width at half maximum) and a question "which source gives the more exact lambda for the h measurement, and why", then move exit-ticket q2 under it.
2. **Experiment 1 can pass its reveal without testing the prediction.**
   inquiry.json `koe-1`: `"min": 3`, `reveal.min 3`, vary lambda over six LEDs. A student can record red, orange, yellow (all lit) and the reveal opens; ennuste-1 options 1 and 3 (blue largest / all equal) are refuted only by blue/violet. Fix: require at least one of the two short-wavelength LEDs (or min 5), or order the six so the first three include blue.
3. **Exercise L2-06 teaches by contradiction without saying so before the answer.**
   exercises.json L2-06: Eero's "correct" reading gives h −4,5 %, Salla's "wrong" one +3,65 %; the numeric box asks Salla's deviation, so the student's own numbers favour the wrong method. The solution handles it ("Sallan arvo osuu sattumalta lähemmäs") but only after the answer. Fix: ask in c) for the deviation of Eero's value and add d) "why is closeness to h not the test of a method".

### Minor
4. **Sim thresholds are built from hc/(e lambda) minus about 0,1 V** (sim-spec.md), so koe-1, koe-2 and the "aineisto" confirm the model, not nature; the text says "mallin arvot" honestly, but a real measurement is only an offer ("Jos koulussa on LED-sarja"). Fix: a one-line optional challenge to compare with the school's own LEDs.
5. **Ennuste 2 is nearly answered by the hook and ennuste 1** (hook: "LEDit eivät syty yhtä aikaa"; options 1 and 3 are caricatures). Fix: make option 3 a realistic misconception (current saturates because the source limits it) or drop the prediction to "optional".
6. **Figure-reading precision on a phone.** tarkistus-2 (`tolerance 0.03`, fig-8 at 332 px, 0,1 V / 0,2e14 Hz grid): a reading error of 0,05 V in each point gives about 5 % in h, beyond tolerance; L2-10 asks a 0,095 V difference of two near-equal numbers with tolerance 0,1 (accepts 0,086-0,105 V only). Fix: give the two read points in the figure's description as gridline crossings or widen to 0,05 / 0,15.
7. **Blue is 450 nm in the first stop-and-think but 470 nm in the sim, figure and exercises**, and the text says "sinisen noin 2,6 eV" (450 nm gives 2,76 eV; 470 nm gives 2,64 eV). Fix: use 470 nm.
8. **L3-02 is arithmetic** (Delta h = e(k1−k2)/2 with both slopes given) yet level 3; L2-08 asks more. Fix: give the data and let the student find the steepest/shallowest line, or move it to level 2.
9. **L2-10 c) / lesson "Todellisessa mittauksessa…"**: five listed causes, some of which (rakenne, virta-alue) do not give a direction; the model answer only implies thermal energy lowers the threshold. Fix: name thermal energy as the reason for "smaller" and call the rest "varies by LED".
10. **Exit ticket** q1 repeats L2-01/siirto (calculate U_k from lambda); the core idea (why blue needs more voltage; slope gives h/e) is only in the optional tarkistus-3. Also "laserdiodin kynnysjännite" collides with the laser's own threshold current. Fix: q1 as a conceptual question, use an LED.
11. **Finnish.** "Kuinka moninkertainen on sinisen LEDin puolijohteen energia-aukko punaisen LEDin verrattuna?" Corrected: "…punaisen LEDin energia-aukkoon verrattuna?". L1-03 answer stored as 461000000000000.0 (check display as 4,61·10^14).
12. **Workload.** Core path: 2 predictions, sim, 2 experiments (9 + 3 readings, a paper graph and a fit), explain, GA fit of six LEDs, theory, example, transfer, exercises, 2 checks, exit: tight for one hour. Fix: mark `aineisto` or the paper graph of koe-2 optional, since the sim already plots the points.

## Strengths
Worked example has seven stages and a derived reasonableness check; misconception handling (constant offset vs slope) is consistent from text to Etsi virhe to L2-08, L3-04; option feedback names the evidence; the 390 px sim is clear, with hidden boxes behind Käyttöohje/Mallin oletukset/Laskennan selitys; Finnish and the "sisäenergia, joka siirtyy lämpönä" wording follow house rules.

## Scores
- 2 Learning path and goals: 4. Opening question answered, prerequisites clear; spectra-comparison goal passive (finding 1).
- 3 Activities and inquiry design: 3. Strong core investigation, but weak reveal condition, model-built result, near-trivial ennuste 2 (2, 4, 5).
- 4 Exercises and checks: 4. Varied, correct, good feedback; L2-06 framing, L3-02 level, figure tolerance (3, 6, 8).
- 5 Finnish and terminology: 4. Few slips (7, 11).
- 6 Usability and page form: 4. Phone sim and figures legible; workload tight (12).
