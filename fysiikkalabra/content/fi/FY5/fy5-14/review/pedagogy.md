VERDICT: FAIL
CONTENT-HASH: 62c90b336bba93f0

## Blocking
- lessons/FY5/fy5-14/figures.py:254 (task "Lue FFT-spektri", inquiry.json:227; also the description at figures.py:250) — the spectrum's y-axis is labelled "korkeus". In this lesson "korkeus" means pitch (title, theory), and the task tests exactly the confusion "the tallest peak is the pitch", so the label feeds that misconception and is not a term for the quantity. Fix: `\text{voimakkuus}` (or "amplitudi (suht.)"), "piikin suhteellinen voimakkuus" in the description, regenerate, and the same in en and fi-easy.

## Polish
- content/fi/FY5/fy5-14/lesson.md:319 — "Kaikkien soittimien, kuten lyömäsoittimien, yläsävelet eivät ole harmonisia" can be read as "no instrument has harmonic overtones". Write: "Joidenkin soittimien, kuten monien lyömäsoittimien, yläsävelet eivät ole harmonisia."
- content/fi/FY5/fy5-14/inquiry.json:158 — koe-2 (and with it the Johtopäätös) sits in the closed "Lisää tutkittavaa" box on a phone, although prediction 2 and the conclusion depend on it. Consider `"core": true` on koe-2.
- content/fi/FY5/fy5-14/inquiry.json:116 — "(jokainen on pakollinen rivi, koska ennusteiden palaute käyttää niitä)" is author's reasoning. Write: "(kirjaa kaikki kolme)"; likewise at koe-2.
- content/fi/FY5/fy5-14/exit-ticket.json:7 — neither exit question touches the Doppler effect, the lesson's opening question. Consider replacing the temperature question with a short one on the pitch at the moment of passing.

## Checked
- Predictions come before the evidence; the hook, recap and simulation text disclose no answer.
- Moved the sim at 102 m/s in both modes: fronts, arrows and readouts make sense (571/308 Hz, 520/280 Hz); both experiments can refute their predictions, with one variable changed.
- Theory figures are beside their text and legible at 390 px; the sim's explanations are in closed boxes.
- Worked example is staged in seven steps and can be followed; transfer task has hints and mistake feedback.
- Checks test concepts with misconception-based options; explain criteria are observable.
- The beats graph is needed to answer and is readable; the theory figure does not give the value.
- Slot goals are covered, including FFT graph and speed-of-sound measurement; Doppler formulas are marked as extra.
- Exercises were not judged (reviewed apart).
