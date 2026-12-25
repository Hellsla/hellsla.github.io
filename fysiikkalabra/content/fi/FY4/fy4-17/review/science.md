VERDICT: FAIL
CONTENT-HASH: 69cbb8a12e0bbc1b

## Blocking
- lesson.md:101 and figure `ydin` (after it) — **B** — the text lists the forces on a body in a liquid as weight, buoyancy and "tarvittaessa lanka tai pohja", and `ydin` draws the sinking and the rising body with a velocity arrow but only $\overline{G}$ and $\overline{F}_\text{noste}$. A moving body also has the liquid's resistance; the two-force diagram holds only just after release from rest. Only the figure's aria-label says so, and only for the rising body. The simulation draws $\overline{F}_\text{v}$ for the same states (steel sinking at 1.1 m/s: 43 N against 9.8 N of buoyancy), so the lesson contradicts itself, and a student copying `ydin` leaves out a force. — Name the resistance in the list ("ja liikkuvaan kappaleeseen nesteen vastus") and say in the visible text that the figure's force diagrams show the moment just after release, when the resistance is still about zero. Put the same condition for the sinking body in the aria-label.

## Polish
- inquiry.json:529 `siirto` — the 282 kg assumes that the load itself displaces no water; add "kuorma on kokonaan veden pinnan yläpuolella".
- sim.js:105 `tl_lepaa` — before Käynnistä a cube that is to be released reads "levossa" while ΣF ≠ 0; say "lähtötilanne".
- exit-ticket.json:7 — "pallon paino" should include the gas inside, as lesson.md's helium balloon does.

## Checked
- Hash the same at the start and the end; all numbers recomputed with own formulas in one script.
- Worked example: 6.40·10⁻⁴ m³, 0.640, 6.40 cm; symbolic first, rounding and check right.
- `siirto` 282 kg, `check-2` 320 cm³, `check-3` 2.65 / 0.981 / 1.67 N; mistakes and hints right.
- Person in air 0.89 N against 687 N; iceberg 0.90 under water.
- Simulation run in the browser: exp-1 to exp-4 give the G, F_noste, F_p, N and shares quoted in the feedback; each setup isolates its varied parameter.
- Simulation dynamics: signs, resistance against the velocity, settled states and bottom force right; limits stated in the model box.
- Predictions and checks: exactly one correct option each, distractors wrong, feedback physics right.
- Force diagrams `kaava`, `esimerkki`, check-a to check-d and `malli-lanka`: forces, directions, lengths right; each wrong option has one error.
- Archimedes' law, floating condition and added-mass remark right and within the FY4 scope.
