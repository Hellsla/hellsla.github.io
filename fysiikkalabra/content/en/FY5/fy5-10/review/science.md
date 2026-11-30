VERDICT: PASS
CONTENT-HASH: 2b6fe89ddb7cd659

## Blocking

## Polish
- inquiry.json `simulaatio.model` — the box says "the mass per unit length of the rope stays the same … the speed depends only on the tension", but the coil spring gets the same two speeds under the same *Tension* menu. In a real spring, stretching it also changes its mass per unit length and its stiffness. The equal speeds for both kinds of wave are a fair model choice (C), but the box could add "the spring is given the same speeds as the rope" so the menu does not read as a law for springs.
- sim.js `dyMax`/`dxMax` — the largest displacement is sampled once per frame. At *fast* speed and $f = 2.5\,\text{Hz}$ it can read $4.8\,\text{cm}$ instead of $5.0\,\text{cm}$. The experiments use $1.0\,\text{Hz}$, where the reading is at least $4.97\,\text{cm}$, so this has no effect now. A frame-independent maximum, for example sampling between frames, would make it robust.
- lesson.md "The speed depends on the medium…" — "the frequency stays the same, but the speed and the wavelength change" is true when the speeds of the two media differ. Optional: "usually change".

## Checked
- Definitions (wave, pulse, transverse and longitudinal, wavelength, snapshot vs graph of one point) agree with the glossary, the summary, the exit ticket and the checks. Thermal motion and Stokes drift are qualified correctly. The tsunami (√(gh)) and dispersion remarks are right.
- $v = \lambda/T = f\lambda$ is derived from "one wavelength per period". The figure *birth* matches $y_s = A\sin(2\pi f\tau)$: handle at $+A$ at $T/4$, at $-A$ at $3T/4$, and at $t = T$ a trough at $\lambda/4$ and a crest at $3\lambda/4$.
- Figure *graphs*: I measured the pixels. $\lambda = 1.0\,\text{m}$, $T = 0.50\,\text{s}$ and $A = 4\,\text{cm}$, consistent with $v = 2.0\,\text{m/s}$. Figure *valokuva* has crests at 0.5, 2.0 and 3.5 m on grid lines.
- I recomputed every number in one script (kertaus, worked example, siirto and its mistakes 25 and 9, tarkistus-1 and -2 and their mistakes, experiments 2 and 3, exit ratio). All agree with the texts and with lesson-answers.py.
- Worked example: symbolic first ($\lambda = s/(ft)$), 2 s.f. justified, and the reasonableness check $vT = \lambda$ is a real check.
- Simulation: $y = A\sin(2\pi f(t - x/v))$, zero ahead of the front. The pulse is half a period ($\lambda/2$). The λ marker is at the crests ($\tau = T/4 + nT$) and at the compressions (strain $-\partial u/\partial x$ largest at $\tau = nT$, the front excluded). The compression shading has the right sign. The model's limits are stated (enlarged transverse displacement, no reflection, no damping, model values).
- Experiment 1 varies only the kind of wave. A change restarts the run and zeroes `dyMax` and `dxMax`, so each row gives 5.0 cm in one direction and 0 cm in the other. `xFront` is 6.0 m after 3 s.
- Experiments 2 and 3 isolate $f$ and the tension respectively. `simState` gives `lambda`, `v` and `f` with values 4, 2 and 1 m, and 2 and 1 m/s.
- Exactly one option is correct in kertaus, both predictions, virhe and tarkistus-1 and -3. Every distractor's feedback names the right reason.
- The model answer of johtopaatos and its criteria match the model values. Scope: mechanical waves only, light not mentioned (FY7).
