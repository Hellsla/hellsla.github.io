VERDICT: FAIL
CONTENT-HASH: 7358e273456398ef

## Blocking
- inquiry.json:340 — the prompt asks "Kuinka paljon sokeria ja vettä tarvitaan 500 g:aan liuosta, 5,0 %?" and gives the answer in the next sentence (25 g, 475 g) before the student can think. "5 g:n erällä ei saada tulosta 5,0 %" refers to a batch never mentioned. — Drop the given masses: "... Laske ensin sokerin ja veden massa. Punnitse ne sitten ...". Replace the last point with "Talousvaaka näyttää massan yleensä 1 g:n tarkkuudella, joten tee vähintään 500 g:n erä."
- assets/sims/ke1/ke1-8/sim.js — sakkaroosi (not glukoosi) is drawn as pairs of joined circles, like an ion pair, although "1 piste = 0,01 mol" and the theory figures show sugar as single dots. A student reads that a sugar molecule splits in two, or counts 6 dots for 0,03 mol. Affects Koe 1. — Draw sakkaroosi as single circles; keep the pair only for NaCl.
- inquiry.json:274 — the Johtopäätös criteria do not assess the question. Neither asks how massaprosentti changed or which way c went, so a student who wrote "konsentraatio kasvaa" or "massaprosentti kaksinkertaistuu" can tick both. — "Kerroin, että massaprosentti kasvoi mutta ei kaksinkertaistunut, koska myös liuoksen massa kasvoi." / "Kerroin, että konsentraatio pieneni, kun sama ainemäärä oli suuremmassa tilavuudessa."

## Polish
- assets/sims/ke1/ke1-8/sim.js — the 500 ml flask neck is cut off at the top. — Scale the flask to fit.
- inquiry.json:339,352 — "Koe 1: sokeriliuos" and "Koe 2: arvio väristä" repeat the numbers of the simulation experiments (lines 111, 163). — "Kotikoe: sokeriliuos", "Luokkakoe: arvio väristä".
- inquiry.json:365 — "Käytä teorian taulukon arvoja" points to a table the theory does not have, and the sentence does not show on the Tehtävät page. — Give the molar masses in the tasks or remove the text.
- lesson.md:231 — the tetra-amminikupari(II)sulfaatti formula and the disclaimer are far beyond KE1. — "Sarja sinisiä kupariyhdisteen liuoksia. Mitä vaaleampi sininen, sitä pienempi pitoisuus."
- lesson.md:443 — the box states the answer of Käsitetehtävä (check 1) almost word for word. — Change the check's situation (for example, a small sample poured into another glass and compared).

## Checked
- Prerequisites to formulas; opening question answered; slot goals, nothing from KE3.
- Predictions precede evidence; experiments can refute them; locks right.
- Worked example staged, symbolic first.
- Figures by their paragraphs, legible at 390 px.
- Siirto hints and exit ticket sound.
- Phone controls and readout clear; one lesson's workload.
