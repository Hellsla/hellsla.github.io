VERDICT: PASS
CONTENT-HASH: acfff69f3560b15f
MODE: audit (full), round 1. No Critical, no Major finding.

## Blocking
(none)

## Findings (Critical 0 · Major 0 · Minor 7)
- [Minor] inquiry.json `koe-2` intro / `ennuste-2` — the lesson's prefix chain stops at TJ (lesson.md "Kaava"), but the experiment asks the student to record energies in "eksajouleina ($1\,\text{EJ} = 10^{18}\,\text{J}$)", defined only in the experiment's intro line — a prefix jump the theory comes after — end the chain at TJ and let the table show $6{,}2 \cdot 10^{20}\,\text{J}$ (or add EJ to the chain as a "kuten" remark).
- [Minor] inquiry.json `ennuste-2` prompt "ihmisten voimalat ja moottorit ovat pieniä pisteitä Maan pinnalla" — the framing leans toward "Aurinko on valtava", so the argument is partly given; the surprising answer (an hour ≈ a year) stays a good prediction — drop the clause or keep it neutral ("Vertaa Auringon tunnin energiaa ihmiskunnan käyttöön").
- [Minor] inquiry.json `koe-1`, `koe-2` — both experiments are lookups of two values from the ladder (`vary: kohde`); they can refute the predictions, but the student acts on nothing but a menu — acceptable for an orders-of-magnitude topic; to raise it, ask the student to place their predicted answer on the ladder before opening the values.
- [Minor] inquiry.json `johtopaatos` prompt — three questions (petrol/food ratio, Sun/humanity, final form of the chain) in one explain task, and the third is answered by `ketju`, not by the experiments named in `after` — split off the third question or point to the chain table.
- [Minor] lesson.md "Joule" — "Tässä luvussa joulen suuruus opitaan esimerkkien avulla." is filler; and the figure `ketju`/hero aria-label says "viljasta leipään" while the text speaks of puuro — remove the sentence; word hero and text alike.
- [Minor] inquiry.json `ketju-lampo` solution Järkevyys "Tämä on enemmän kuin veteen jäänyt energia, kuten voimalaitoksissa." and hint 2 "Veteen ei päätynyt energia on …" — unclear Finnish — "Tämä on enemmän kuin veteen jäänyt energia, mikä sopii voimalaitosketjuun." / "Muualle kuin veteen päätynyt energia on …".
- [Minor] lesson.md Ydinajatus — why dispersed heat "ei ole enää helppo käyttää" is asserted ("hajaantuu niin laajalle"), no picture or example of it — add one sentence (a warm room cannot lift the bicycle again) or accept for FY2.

## What works
Pohdinta question is answered by theory and Johtopäätös; the retrieval, two predictions with justification and misconception-based wrong options whose feedback cites the values; the worked example has seven single-step stages with symbolic solution first and a significance remark; error-spotting item (kilo = 1000) and transfer task with three hints and real mistake values (51000, 351); checks have genuine misconception distractors (1000 vs 7000 times); exit ticket tests the core idea; LOPS scope kept (no E_k, E_p, W = Fs). Workload is long (2 predictions, 2 experiments, chain, explain, transfer, 23 exercises, 3 checks) but the heavy parts are optional or closed.

## Checked
Packet text of lesson.md, inquiry.json, exit ticket, sim-spec; exercise list and solutions as they bear on the lesson (separate report). Captures and simulation were not opened (visual audit covers them; mechanics tested).

## Scores
conceptual clarity 4 · pedagogical effectiveness 4 · exercise quality 4 · exam readiness 4 · experimental reasoning 4 · phone use of tasks 5
