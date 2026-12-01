VERDICT: PASS
CONTENT-HASH: 04216fa6485c32d0

## Blocking

## Polish
- lesson.md:160, inquiry.json:343 — the symbol $e$ means the elementary charge ($F_\text{m} = evB$, $eE = evB$) and then, a line later, the induced voltage ($e = vBl$), so the derivation reads as if $e$ cancels into itself (Minor) — write the charge as $|q|$, as `prior` and the exercise solutions do ($F_\text{m} = |q|vB$, $|q|E = |q|vB$).
- lesson.md:240 (Tiivistelmä) — "Kenttää vastaan kohtisuoraan liikkuvan tangon … $e = vBl$" leaves out that the rod itself must be perpendicular to both $v$ and $B$. The theory (line 164) states this in full, so this is Minor, B in kind — add "kun tanko, nopeus ja kenttä ovat keskenään kohtisuorassa".
- inquiry.json:301 (check-1) — "Käämi liikkuu tasaisesti kokonaan homogeenisen kentän sisällä": a coil turning steadily also "liikkuu tasaisesti", and the lesson itself teaches that turning changes the flux (Minor) — "liikkuu suoraviivaisesti kääntymättä".
- inquiry.json:61 (ennuste-sisalla, correct option) — "käämin läpi kulkeva magneettikenttä ei muutu" should say *magneettivuo*, the quantity the lesson defines (Minor).

## Checked
- Recomputed every number of the lesson and inquiry in one script with my own formulas: pysähdy 8,0 V and 0,30 V; worked example 0,20 V (one turn 0,80 mV); graph Φmax 2,0 mWb, ±20 mV, phase times 0,5/1,5/2,5/3,5 s; koe-1/koe-2 −40 mV, 0,50 s, −10/−40 mV, e·Δt = −20 mWb; retrieval 1,6·10⁻¹³ N; virhe 72 V → 0,72 V, distractor 0,36 V; siirto 4,8 V and its three mistakes; tarkistus-2 0,50 V, 50 V, 1,0 V; exit 20 mWb. All agree with the text and lesson-answers.py.
- Graph figure "mittakaavassa": pixel positions match Φ(t) and e(t) for N = 10, l = 0,10 m, v = 0,10 m/s, B = 0,20 T, field width 0,20 m.
- Rod figure: v right, B into the page; the electron's $\overline{F}_\text{m}$ points down, the bottom end is negative, $\overline{E}$ points top to bottom, and $\overline{F}_\text{s}$ is up. This agrees with $q\,\overline{v}\times\overline{B}$.
- The sim implements Φ = B l·overlap and e = −N dΦ/dt. e_tulo and e_sisalla are sampled at the middle of each phase, t_tulo = l/v, and the 0–8 s axis covers the slowest run (8,0 s). The model box states the voltmeter assumption (no current, no braking), the sharp edge and the field height.
- Experiments: koe-1 locks B and N and varies v; koe-2 locks v and B and varies N; simState gives the measured keys after a run.
- Predictions: exactly one correct option each, and every distractor's feedback uses the model values correctly.
- Sign convention (e < 0 while the flux grows) is the same in the theory, the graph, the sim, the feedback and the model answer; the direction is deferred to Lenz.
- Scope: Φ = BA, the induction law and e = vBl as in the slot; no self-induction and no Lenz direction.
- Exit ticket 2 (zero slope at the peak gives zero voltage) and the explain model answers match the theory.
- Hub dynamo (magnet ring turning with the shell round a fixed stator) and the Faraday sequence are described correctly.

## Scores
- 1 Physics and mathematical correctness: 5. Every number recomputes, the conditions are stated where the laws are used, the derivation is causal and the figure directions are right. Findings: four Minor (one B), no Critical or Major.
- 6 Experimental reasoning (physics): 5. Each experiment isolates its one variable, the sim's values are called model values, and e·Δt = −NΔΦ comes out of the data rather than being assumed.
