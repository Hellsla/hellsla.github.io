VERDICT: PASS
CONTENT-HASH: 9a34f01b8bd275bb

## Blocking

## Polish
- lesson.md:48 — the birth figure's aria-label says "Rintaman takana naru on levossa"; the sim's model box says "rintaman edellä väliaine on levossa". Read the usual way, "takana" puts the resting rope on the source side, which is wrong. — write "Rintaman edellä (oikealla) naru on levossa".
- lesson.md:71 — the tsunami sentence follows the definition of dispersion. A reader can take it as an example of a speed that depends on wavelength, but its speed depends on depth (and a tsunami is practically non-dispersive). — e.g. "Tsunamin nopeus taas riippuu meren syvyydestä: …".
- assets/sims/fy5/fy5-10/sim.js:990 — the readout shows T with 1 decimal when T ≥ 1 s ("f = 1,00 Hz, T = 1,0 s") but f and λ with 2 decimals. This is harmless but inconsistent. — use 2 decimals throughout, or 3 significant figures.

## Checked
- I recomputed every number in one script with my own formulas: kertaus 2,0 Hz (distractors 0,50 / 72 / 12), pysähdy 2,0 m/s, worked example 2,4 m/s → 0,80 m (T check), ennuste/koe λ = v/f (4,0 / 2,0 / 1,0 m; pieni 1,0 m), siirto 4,0 s (mistakes 25 and 9 reproduce their stated errors), tarkistus-2 2,7 m/s (mistakes 1,35 / 0,833 / 5,4 match their feedback), tarkistus-1 1,5 → 0,75 m, exit λ/3. All agree with lesson-answers.py.
- sim.js implements y = A sin(2πf(t − x/v)) for t ≥ x/v. The pulse is half a period (one crest, λ/2). The λ marker sits at crests (x = vt − λ(¼+n)) and at compressions (x = vt − nλ, with −ds/dx > 0 as the compression sign). Both are correct.
- In koe-1, changing `aalto` restarts and zeroes both maxima, so dyMax/dxMax give 5,0/0 cm and 0/5,0 cm. Sampling at 60 frames/s reaches 5,0 cm. xFront = vt gives 6,0 m at 3 s. koe-2 and koe-3 lock everything but the varied key, and simState gives `lambda`, `v` and `f`.
- The model box states the limits: displacement enlarged on the rope, no reflection, no damping, model values.
- Graphs figure: crests 0,25 and 1,25 m (λ = 1,0 m), peaks 0,125 and 0,625 s (T = 0,50 s), A = 4 cm. The two graphs are consistent as one wave with v = 2,0 m/s.
- The birth figure is correct at T/4…T: source position, front at λ/4…λ, crest and trough positions.
- The valokuva figure has crests at 0,5, 2,0 and 3,5 m, which agrees with the solution and hints.
- Each choice item has exactly one correct option, and every distractor's feedback is right. The Etsi virhe item correctly separates T from λ.
- Mechanisms: tension passes the disturbance along. Wave speed is set by the medium, frequency by the source. The frequency is kept at a junction. Energy is carried, not matter (ideal model; Stokes drift and thermal motion are noted).
- Scope matches the slot (transverse and longitudinal waves, v = fλ; reflection deferred). Johtopäätös model answer, exit ticket and summary agree with the theory.
