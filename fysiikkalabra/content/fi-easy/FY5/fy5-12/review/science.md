VERDICT: PASS
CONTENT-HASH: 35eba6679b24fc5b

## Blocking

## Polish
- lesson.md:319 (Tiivistelmä) — "Solmuviivoilla väliaine pysyy lähes levossa" drops the equal-amplitude condition that the theory (l. 158–163) and the glossary state; a C-level simplification here, but adding "kun aallot ovat yhtä suuret" would match the rest.
- lesson.md:141 — "Vesi on levossa kokonaisina viivoina" next to "lähes levossa" two sentences earlier; "lähes levossa" in both is more consistent.

## Checked
- One script recomputed every number from the task data with my own formulas (2|cos(πΔs/λ)| for the amplitude, triangle geometry for s1, s2). Koe 1: Δs = 0; 0,97; 2,00; 3,02; 3,99 cm, A_P = 2,0; 0,1; 2,0; 0,1; 2,0 mm. Koe 2: s1 = 10,0, s2 = 8,0 cm, A_P = 2,0 / 2,0 / 0 mm at λ = 1 / 2 / 4 cm, f = v/λ. All of these match lesson-answers.py, the feedback and the model answers.
- Worked example (λ = 0,500 m, Δs = 1,25 m, ratio 2,5 → destructive), kertaus (0,68 m; the distractors' 1,5 and 170 000 and their unit arguments), siirto (1000 Hz; the mistakes 2000 Hz and 32,9 Hz), tarkistus-2 (4,0 mm; the mistakes 0 and 2,0), virhe (Δs = λ → constructive; 0,40 m / 1,20 m destructive) are all correct.
- sim.js implements the stated model: in-phase point sources, no decay, A_P comes from the sum over 360 samples, nodal hyperbolas with a = (n+½)λ/2 and foci ±d/2. The simState has ds, ratio, AP and f for both experiments, and their locked parameters isolate x (koe 1) and λ (koe 2). The limits (no decay, no reflections, model values) are stated in the model box.
- The kuvio figure is to scale as claimed: d = 2λ, and the asymptote angles of Δs = λ/2, λ, 3λ/2 are about 14,5°, 30° and 49°, which match the drawing. The photo shows d ≈ 3λ, as its caption says.
- In the ehdot figure, the sum is twice the amplitude for Δs = λ and zero for Δs = λ/2. The Fourier figure's frequencies are f, 3f, 5f (220, 660, 1100 Hz) with amplitudes 1 : 1/3 : 1/5 in the curves and the bars. The matkaero figure's construction (an arc of radius s2) gives s1 − s2.
- Exactly one correct option in each choice item: ennuste-1, ennuste-2, koe-2 question, fourier-kysymys, virhe, tarkistus-1. Every distractor's feedback names the right reason.
- The triangle-inequality limit Δs ≤ d, the statement that energy is not lost at nodal lines, the drifting pattern for unequal frequencies, and the always-constructive centre line are all correct. The exit ticket agrees with the theory.
- Scope: superposition and two-source interference for in-phase sources of the same frequency, plus the optional Fourier part, matches the slot's täsmennys. No angular quantities.
