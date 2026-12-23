VERDICT: PASS
CONTENT-HASH: d0e9a170364efe0d

## Blocking

## Polish
- content/en/FY5/fy5-12/inquiry.json:112 — the phase-difference slider is explained only in `calc`; at a phase difference of 0.5 the readout shows Δs/λ = 1 with $A_\text{P}$ = 0, the opposite of the lesson's rule — add "The conditions $\Delta s = n\lambda$ and $\Delta s = (n + \tfrac{1}{2})\lambda$ hold when the phase difference is 0." (carried).
- assets/sims/fy5/fy5-12/sim.js:81 — in koe 2 at λ = 4 cm `simState.AP` is about 1.8e-15 (rounding noise), which the results table prints in that form while the texts say 0 mm — `AP: AP < 1e-9 ? 0 : AP` (carried).
- content/en/FY5/fy5-12/lesson.md:40 — "The water is at rest along whole lines" stands beside "almost at rest" in the sentence before it — write "almost at rest" (carried).

## Checked
- Delta only: the feedback of the third option in `kertaus` (inquiry.json:39), "from a couple of centimetres to about 17 m".
- Recomputed: λ = v/f at 340 m/s gives 17 m at 20 Hz and 1.7 cm at 20 kHz, so both ends of the new range are right; this fixes the earlier polish item.
- Same feedback: 340/500 = 0.68 m, and the unit of v·f is m/s²; the option (170 000 m) is still wrong and exactly one option is correct.
- No other sentence in this language's lesson.md or inquiry.json states the audible wavelength range, so nothing contradicts it.
- The rest of the lesson is as approved in the previous report; it was not recomputed here.
