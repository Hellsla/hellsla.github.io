VERDICT: PASS
CONTENT-HASH: 0eb00eba08b1632c

## Blocking
None.

## Polish
- lesson.md:56 — the force also depends on E, so "vain" is literally too strong (the formula below is right) — NYT: "Voiman suuruus riippuu vain varauksen suuruudesta $|q|$, ei sen etumerkistä." -> UUSI: "Voiman suuruus riippuu varauksen suuruudesta $|q|$ ja kentän voimakkuudesta, ei varauksen etumerkistä."
- inquiry.json:328 (virhe, correct option's feedback) — 4,57 · 1,41 = 6,44, not 6,46; the final 6,46 cm is right — NYT: "$4{,}57\\,\\text{cm} \\cdot 1{,}41 = 6{,}46\\,\\text{cm}$" -> UUSI: "$4{,}57\\,\\text{cm} \\cdot \\sqrt{2} = 6{,}46\\,\\text{cm}$"
- assets/sims/fy7/fy7-2/sim.js, `readout.html` — F_m is the launch-speed value but stands beside "Vauhti nyt". With both fields on and unbalanced (v = 1,5 Mm/s, B = 0,15 T, E = 150 kV/m) it stays at 3,60·10⁻¹⁴ N while the F_m arrow shrinks below F_s (2,40·10⁻¹⁴ N). Only the closed calc box says so; both guided experiments keep the speed constant and are unaffected — compute the shown F_m from `vNow`, or label it "lähtövauhdilla".
- lesson.md:332 — the summary omits the equal-charge condition the theory states — NYT: "erottaa samalla vauhdilla liikkuvat ionit massan mukaan" -> UUSI: "erottaa samalla vauhdilla liikkuvat, yhtä suuren varauksen ionit massan mukaan"

## Checked
- Read in full: lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py, sim-spec.md, sim.js (from the packet), meta.json, course scope and guardrails. Old reports not used.
- Own script, lesson text: proton F, r, weight and ratio; r-graph values and pixel positions; mass ratio 1840; LHC energy 1,1·10⁻⁶ J.
- Own script, worked example: v = 3,00·10⁵ m/s, m = 3,324·10⁻²⁶ kg = 20,01 u, Ne-22 at 27,4 cm, v/c = 0,1 %.
- Own script, inquiry: kertaus (all options), virhe (both v and r), siirto 0,2252 T with both mistakes, tarkistus-3 6,222 cm with its mistake, exit ticket 3,0·10⁵ m/s.
- Koe-1 and koe-2: own RK4 integration agrees with simState in the browser (d = 5,22; 10,44; 15,66; 20,89 cm; end speed unchanged; y = 0 for all four particles; 24 and 48 fN). Setups isolate the varied parameter.
- Every choice, feedback, hint, model answer and criterion judged: one correct option each, distractors wrong.
- Viewed: hero, force-dir, circle-path, r-graph, spectrometer, syklotroni, four radius options, track-sign, two sim states; directions agree with v × B, signs and motion.
- Not viewed: the three photographs as images (captions and alt texts read). Not judged: exercise set, en and fi-easy.
- Scope: within FY7; the non-relativistic limit is stated where r = mv/(|q|B) is used.
