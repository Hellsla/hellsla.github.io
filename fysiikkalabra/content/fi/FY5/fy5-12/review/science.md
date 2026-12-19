VERDICT: PASS
CONTENT-HASH: 1d4695db40bc2abe

## Blocking

## Polish
- lesson.md:92 — the `ehdot` figure plots the displacements against time (the alt text says so) but its horizontal axes have no $t$ label, while the simulation's matching panel has one — add a $t$ at the right end of each axis.
- inquiry.json (kertaus, third distractor's feedback) — "senttimetreistä kymmeniin metreihin" overstates the upper end: at $340\,\text{m/s}$ the audible range gives about $1{,}7\,\text{cm}$–$17\,\text{m}$ — "noin kahteenkymmeneen metriin" (carried from the previous report).
- assets/sims/fy5/fy5-12/sim.js — the interface strings are literals, not entries in `lang/fi.json` under `sims.fy5-12`. This is a house-rule matter, not physics (carried from the previous report).

## Checked
- Recomputed every number in one script with my own formulas, using the sim's geometry $s_i=\sqrt{(x\pm d/2)^2+L^2}$ and $A_P=2A|\cos(\pi\Delta s/\lambda)|$:
  - koe 1: Δs 0 / 0,97 / 2,0 / 3,02 / 3,99 cm; $A_P$ 2,0 / 0,09 / 2,0 / 0,06 / 2,0 mm
  - koe 2: ratio 2 / 1 / 0,5; $A_P$ 2 / 2 / 0 mm; f 20 / 10 / 5 Hz
  - kertaus 0,68 m (the distractors' 1,47 and 170 000 carry the right units); worked example 0,500 m, 1,25 m, 2,5; siirto 1000 Hz (mistakes 2000 Hz and 32,9 Hz); tarkistus-2 4,0 mm
  - All agree with lesson-answers.py, the feedback and the model answers. The "0,1 mm" in the feedback is the sim's one-decimal readout.
- Laws and their conditions: $y=y_1+y_2$ is added with signs. Δs = nλ and (n+½)λ are tied to in-phase, same-frequency sources. Full cancellation needs equal amplitudes. The pattern stays still because the frequency and the phase difference stay the same. Energy is moved to other places, not destroyed.
- Worked example: solved symbolically first, significant figures justified, and the reasonableness check is a real check (it also names decay and reflections).
- sim.js implements the stated model: no decay, as the `model` box says. $A_P$ comes from summing the two waves over 360 samples, so the result emerges from the physics. The nodal hyperbolas $x=a\sqrt{1+y^2/b^2}$ with $a=(n+\tfrac12)\lambda/2$, drawn only while $(n+\tfrac12)\lambda<d$, are correct. The colour map uses the same phase convention. simState gives ds, ratio, AP and f.
- The experiments isolate the varied parameter: koe 1 locks d and λ; koe 2 locks d and x (a 3-4-5 triangle). Every slider value the text asks for can be reached.
- `kuvio` is to scale as it claims: d = 2λ (about 202 px and 100 px). The asymptote angles of the Δs = λ line and the n = 0 and n = 1 nodal lines (30°, 14,5°, 49°) match arcsin(Δs/d). The photo has d ≈ 3λ, as its caption says.
- `fourier` figure: periods 250 / 83 / 50 px and amplitudes 52 / 17,5 / 10,5 px are in the ratio 1 : ⅓ : ⅕ at f, 3f, 5f. The sum at T/4 (0,867) is drawn right, and the bars follow the same ratio.
- Exactly one option is correct in each of the two predictions, Etsi virhe, the spectrum question and tarkistus-1, and every distractor's feedback names the real error.
- Scope matches the slot's täsmennys: two in-phase sources of the same frequency, with Fourier as an optional box. No ω and no physics from later courses.
- The exit ticket, summary, glossary and theory state the same conditions. The hash was the same at the start and at the end.
