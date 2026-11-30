VERDICT: PASS
CONTENT-HASH: d06159c5c8e4e088

## Blocking

## Polish
- lesson.md:235 — The result says "noin 6,8 J ... kaksi merkitsevää numeroa", but W comes only from 150 µF and 300 V, which have three significant figures each under the house rule. Only P is limited by 1,0 ms. — Give W = 6,75 J (three figures) and P ≈ 6,8 kW (two figures, limited by the time), and give each its own reason.
- inquiry.json:574,576 — The tarkistus-3 model answer and its criterion say the charge and voltage "säilyvät", with no limit. Real capacitors leak, and many power supplies have a bleeder resistor. The theory says "pitkään". — Write "säilyvät pitkään" (or "voivat säilyä pitkään") so the answer matches the theory.
- lessons/FY6/fy6-13/lesson-answers.py:68,81-83 — `air-1cm-kV` and the `kertaus` E = U/d entries (300 V, 2,0 mm) match no number in the lesson or the inquiry. The retrieval task is now P·t. — Remove them so the file only holds numbers that appear on the page.

## Checked
- Recomputed every number in one script: C = 88,54 pF; experiment 1 Q/W (44,3/88,5/132,8/177,1 nC; 11,1/44,3/99,6/177,1 µJ); experiment 2 C ∝ 1/d; experiment 3 U and W per dielectric (glass 0,179 kV, 7,9 µJ); experiment 4 glass 495,8 nC, 247,9 µJ; worked example 6,75 J, 6750 W, 3,4 s; virhe 33 840 / 0,034 J / 67 680 / 2820; siirto 190,35 µJ (mistakes 380,7, 42,3); TV 11,98 J; exit ticket 1,2 mC; pysähdy 2,0 mJ and 160 V. All match lesson-answers.py and the text.
- Predictions 1 and 2: exactly one correct option each. Every distractor's feedback gives the right reason and the right model values (11→44 µJ; 89 nC, 0,18 kV, factor 5,6).
- sim.js implements the lesson's model: C = ε0εrA/d, Q = CU0 when connected, Q held when disconnected, E = U/d, W = ½QU. Breakdown at E > Emax: connected, a spark plus an ideal-model note; disconnected, Q = 0. With Q fixed, E does not depend on d, which is correct.
- Adapter `set` fires the controls in key order, so `lahde: irrotettu` is set last and Qheld = C(air)·1,0 kV. The koe-3 capture confirms 88,5 nC, 1,00 kV, 44,3 µJ. Every measured key is in simState.
- Each experiment locks everything except its varied parameter. Experiments 1–4 never reach breakdown (E ≤ 2 MV/m). In experiment 5 breakdown starts just above 3,0 kV.
- The colour-legend removal changes no physics. The howto still explains the charge and field-line colours.
- Theory: polarisation direction, the field weakening, the connected/disconnected table, the source giving QU with half stored (condition "tämän mallin tulos" stated), internal energy transferred as heat (P1 wording), the plate formula's conditions stated, the εr/Emax table values standard.
- Figures: the energy-figure bars sit under the line (left Riemann sum), U/2 is at the midpoint, and the charge/discharge current changes sign. Qualitative only, within the LOPS täsmennys.
- Scope: no capacitor connections and no exponential function. Breakdown strength and safety are covered.
- Hash the same at start and end.
