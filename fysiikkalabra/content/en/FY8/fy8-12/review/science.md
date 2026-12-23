VERDICT: PASS
CONTENT-HASH: 2d9180d3e7f7f383

## Blocking

## Polish
- lesson.md "The half-value thickness depends on…": the concrete-to-lead factor of about 7 holds at 662 keV (39 / 5.5); at low energies the factor is much larger. Fix: say "for caesium-137 gamma".
- inquiry.json ennuste-1, correct option's feedback: alpha behind 5 mm Al gave 9 pulses against a background mean of 4 (about a 2 % chance). Fix: mention random variation.

## Checked
- Full review. The sim diff (e8b54adf88) changes only drawing code; trans(), plan(), the seed and simState are unchanged. The hash was the same at the start and at the end.
- Re-ran the sim model in node. It gives every quoted value: paper 5/550/577, Al 9/4/535, Pb 590/332/175/89/57. These agree with the feedback, the conclusion and sim-spec.
- Beta range 1.095 g/cm² (Katz–Penfold) and μ 6.6 cm²/g. XCOM half-value thicknesses: Pb 5.5, Fe 12.0, Al 34.4, concrete 39.1, water 80.9 mm.
- The `model` box states the sim's limits. The experiments set and lock the right parameters, and `pulssit` exists in simState.
- Ennuste-2: the net-count ratios are 0.56 and 0.29 (0.284 expected), and the data give a half-value thickness of 5.6 mm. Exactly one correct option per item; the distractor feedback is right.
- Recomputed: 4761.9 → 4.7·10³; 1.61·10⁵ ion pairs; 1.2·10⁵ ion pairs; 1.72–3.26 eV; 0.125.
- Worked example 23.77 → 24 mm. Siirto 5.568 %, mistake values 84.7, 94.4 and 12.0; Pb at 60 keV 0.122 mm.
- Figures are to scale: the attenuation curves, the log energy axis, and the tarkistus-2 graph (400 at 12 mm, 200 at 24 mm).
- The interaction table, the GM tube, the biology section, the misconception section, the exit ticket and the summary are correct and agree with each other.
