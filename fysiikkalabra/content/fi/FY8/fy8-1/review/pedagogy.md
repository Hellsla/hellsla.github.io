VERDICT: PASS
CONTENT-HASH: a3fd24e9d4512fee

## Blocking

## Polish
- inquiry.json ennuste-1 prompt — the stem already states "Elektroneja ei irtoa" and the hook shows UV-C working and red failing at any brightness, so ennuste 1 is close to a restatement of the hook and the wrong options are weakly tempting. Fix: drop "Elektroneja ei irtoa" from the stem or ask for the reason (taajuus vs. intensiteetti) instead of the outcome.
- lesson.md "Valo irrottaa elektroneja metallista" / figure "energia" — eV values (2,28 eV, 1,91 eV) appear before the eV subsection ("esitellään luvun lopussa"). Fix: a one-clause gloss at first use ("eV on pieni energian yksikkö, $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$") or move the subsection before the figure.
- inquiry.json tarkistus-3 criterion 4 — "nopeampia elektroneja saadaan lyhyemmällä aallonpituudella" is not asked by the prompt (intensiteetti muuttaa/ei muuta). Fix: remove it from the criteria or add the question to the prompt.
- inquiry.json koe-3 — the intro bundles a guess, three fixed readings, a search for the cut-off and a comparison before one numeric question; the heaviest step of the hour. Fix: give the readings and the search as two sentences, or make "vertaa" part of the numeric hint.
- inquiry.json ennuste-1 — the 650 nm photon energy $1{,}91\,\text{eV}$ appears only in feedback, so the student cannot reason quantitatively before committing. Fine for a prediction; consider adding the red photon's energy to the stem.

## Checked
- Path: hook (UV-C works, strong red does not) is answered through the three experiments, and the wave-model failure, hf, W, hf = W + Ek,max and f0 all land in the slot's goals; no extra topics (the wave-particle remark is deferred to a later chapter).
- Predictions are committed before evidence and experiments can refute them (koe-1 red at 20 to 100 %, koe-2 doubling I, koe-3 sweep); each wrong option's feedback repairs its own misconception.
- Variables are controlled and locked per experiment; sim numbers called model values; model box states simplifications (every photon above W frees an electron).
- No premature disclosure: theory with the answer sits in Teoria after the experiments; the wave-model calculation (pysahdy, 1,9 h) is a convincing delay argument.
- Worked example has seven stages, one step each, with symbolic solution first, unit conversion, rounding reason and a sanity check.
- Figures (sim 390 px, energy diagram) legible; colour is paired with labels and wavelengths; the sim's text is behind Käyttöohje / Mallin oletukset / Laskennan selitys; 1280 px lab layout puts the sim beside the experiments.
- Tarkista: concept check (distractors from teho = energy-per-electron and "both") and a calculation check; explain item has observable criteria and model answer; exit ticket tests the core idea (taajuus vs. kirkkaus).
- Safety: UV-C only as teacher demonstration or simulation.
- Finnish and glossary terms (fotoni, irrotustyö, Planckin vakio, kvantti, elektronivoltti) consistent; units in LaTeX with correct case use.
- Workload is one lesson (optional: kertaus, virhe, tarkistus-3); exercises were reviewed separately.
