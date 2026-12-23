VERDICT: PASS
CONTENT-HASH: fbf0baffbb14c60f

## Blocking

## Polish
- assets/sims/fy5/fy5-12/sim.js:931 — in koe 2 the recommended λ = 4,0 cm records $A_\text{P}$ as "1,83e−15" mm in the student's table (rounding noise of the sum), while the feedback and the model answer say 0 mm — store tiny values as zero in simState: `AP: AP < 1e-9 ? 0 : AP`.
- inquiry.json (simulaatio, `model`) — the new vaihe-ero slider is explained only in `calc`; with k = 0,5 the readout shows Δs/λ = 1 and $A_\text{P}$ = 0, the opposite of the lesson's rule — add one sentence: the conditions Δs = nλ and (n + ½)λ hold when the phase difference is 0.
- lesson.md (`ehdot` figure) — displacement against time, but the horizontal axes have no $t$ — add it (carried).
- inquiry.json (kertaus, third distractor's feedback) — "kymmeniin metreihin" overstates: at 340 m/s the audible range is about 1,7 cm–17 m — "noin 17 metriin" (carried).
- assets/sims/fy5/fy5-12/sim.js:995 — with *Näytä solmuviivat* on, the measurement line L turns from white to black (stroke colour lost after `c.restore()`) — set the stroke again after the restore.

## Checked
- Every number recomputed with my own formulas: koe 1 (Δs 0; 0,972; 2,00; 3,02; 3,99 cm; $A_\text{P}$ 2; 0,09; 2; 0,07; 2 mm), koe 2 (ratio 2; 1; 0,5), kertaus 0,68 m, example 0,500 m; 1,25 m; 2,5, siirto 1000 Hz (mistakes 2000 and 32,9), tarkistus-2 4,0 mm. All agree.
- Simulation run in the browser with phase differences 0; ⅛; ¼; ½; 1 and other L: $A_\text{P}$ equals $2A|\cos\pi((s_2-s_1)/\lambda+k)|$; the nodal branches $s_2-s_1=(n+½-k)\lambda$ are right and lie on the still water.
- Both experiments started from k = 0,5, L = 5 cm: the sim returns to k = 0, L = 8,0 cm and locks both, so only the named parameter varies; the recorded rows match the texts.
- Conditions stated: in phase, same frequency; full cancellation only with equal amplitudes; energy redistributed.
- Figures: `kuvio` to scale (30°, 14,5°, 49° for d = 2λ), pulse directions after meeting, `matkaero` arc, photo d ≈ 3λ, Fourier 1 : ⅓ : ⅕.
- Worked example symbolic first, rounding justified, real reasonableness check.
- Exactly one correct option in each choice task; the feedback names the real error.
- Scope: slot's täsmennys only, no ω; Fourier optional.
- Exit ticket, summary, glossary and theory agree.
