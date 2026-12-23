VERDICT: PASS
CONTENT-HASH: 12a3870c644b8a2d

## Blocking

## Polish
- content/en/FY5/fy5-12/inquiry.json (simulaatio, `model`) — the phase-difference slider is explained only in `calc`. With a phase difference of 0.5 the readout shows Δs/λ = 1 and $A_\text{P}$ = 0, the opposite of the lesson's rule — add one sentence: "The conditions $\Delta s = n\lambda$ and $\Delta s = (n + \tfrac{1}{2})\lambda$ hold when the phase difference is 0."
- assets/sims/fy5/fy5-12/sim.js:919 — in koe 2 at λ = 4 cm simState.AP is 1.8e-15 (rounding noise), which the results table would print in that form, while the texts say 0 mm — `AP: AP < 1e-9 ? 0 : AP`.
- content/en/FY5/fy5-12/inquiry.json (kertaus, third option's feedback) — "from centimetres to tens of metres" overstates: at 340 m/s the audible range is about 1.7 cm to 17 m — "from about two centimetres to about 17 metres".
- content/en/FY5/fy5-12/lesson.md, "Two sources in phase" — "The water is at rest along whole lines" stands beside "almost at rest" in the sentence before it, and the 3 mm and 2 mm example shows why it is only almost — write "almost at rest" (carried).

## Checked
- Recomputed with my own formula $2A|\cos\pi((s_2-s_1)/\lambda+k)|$. Koe 1: Δs 0; 0.972; 2.00; 3.02; 3.99 cm, $A_\text{P}$ 2; 0.09; 2; 0.07; 2 mm. Koe 2: ratio 2; 1; 0.5, $A_\text{P}$ 2; 2; 0 mm. All texts agree.
- Kertaus 0.68 m; worked example 0.500 m, 1.25 m, 2.5; siirto 1000 Hz (mistakes 2000 and 32.9); virhe ratio 1; tarkistus-2 4.0 mm.
- Simulation run on this language's preview page with six settings, three of them with a phase difference: the amplitude equals my values, and the English labels, units and decimal points match the values.
- Code: S2 lags by k, nodal branches $s_2-s_1=(n+½-k)\lambda$; an experiment sets L = 8 cm and k = 0 and locks both, so only the named parameter varies.
- The changed sim texts (same frequency, in phase at the start, S2 lags) match the code.
- Conditions stated: in phase, same frequency, equal amplitudes for full cancellation; energy redistributed.
- Figures: `kuvio` directions fit d = 2λ, `pulssit` sums and directions, `matkaero` arc, model picture d ≈ 3λ, Fourier bars 1 : ⅓ : ⅕.
- Worked example symbolic first, rounding sound.
- One correct option in each choice task.
- Summary, exit ticket and theory agree; scope fits.
