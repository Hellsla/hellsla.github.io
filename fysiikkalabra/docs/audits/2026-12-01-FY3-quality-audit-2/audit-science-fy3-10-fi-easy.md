VERDICT: FAIL
CONTENT-HASH: 8cf08d2cce01091f

## Blocking
- inquiry.json:449, :453 (check-1) — B, Major: "Paine kasvaa törmäystiheyden mukana" and "koska hiukkaset osuvat seiniin useammin" do not say *per unit wall area*. In the sim, halving V raises the shown total hit rate ("osumia/s", the flashes) only 1,48-fold while p doubles (my port of `step()`: 95 → 141 /s, p 1,00 → 2,00). A student who checks this sees a contradiction. — Fix: "Seinän pinta-alayksikköön osuu sekunnissa kaksi kertaa enemmän hiukkasia, ja jokainen osuma on yhtä voimakas", and the same wording at :453.

## Polish
- lesson.md:205, :198 — "aina yhtä monta moolia" and "riippuu vain…" hold for an ideal (thin) gas: write "ideaalikaasussa" or drop "aina".
- lesson.md:59 — "Malli ei toimi … matalissa lämpötiloissa. Silloin hiukkaset ovat lähellä toisiaan" gives the wrong mechanism for low temperature: slow particles no longer escape each other's attraction.
- lesson.md:53 — "keskimääräiseen liike-energiaan": add "etenemisliikkeen" (guardrails). This is C in the ideal-gas context.
- sim.js header comment "more flashes = more pressure" holds only for a change of N (hits ∝ √T).

## Checked
- I recomputed every answer in one script and all agree: example 0,2073 mol, 0,829 g, air 6,01 g, 24,1 l/mol; m/M for the four gases; R = 8,32 (mean) and 8,302 (He) with mistakes 121,7, 8302 and 0,0083; siirto 91 200 mol → 2645 kg (mistakes 9869, 2,64); virhe 1,22 → 0,083; exit 0,601; check-c2 1,068; check-2 3,0 (2,25, 1,69); Boyle 150 (66,7).
- taulukko pV/(NT) is right. Figure ratios: √(29/4) = 2,69; CO₂/He 11; air/He 7,25.
- sim.js: impulse per unit perimeter gives p = NkT/A in 2D. The speeds are a 2D Maxwell distribution rescaled to kT/m, and compression is isothermal. Port runs reproduce p/p_ref 1, 2, 2, 2, 1 and 3, and the spread at N = 20 is about ±11 %, as `calc` says.
- exp-1 and exp-2 isolate N. `simState` has `hitRate` and `pMeasured`, and the answer 50 is reachable with slider step 10.
- Every choice item has exactly one correct option. The pred-1 helium feedback (rate ∝ 1/√m, impulse ∝ √m) is right.
- The model's limits are stated, the data are labelled invented and the sim's numbers are called model values. Everything is inside the FY3 scope.

## Scores
- 1 Physics and mathematical correctness: **3** — all numbers are reproduced and the theory is sound, with one B finding (check-1).
- 6 Experimental reasoning (models, uncertainty): **4** — the controls are clean and the scatter is stated, but the uncertainty is not carried into R.
- Severities: Blocking item Major (B); Polish items Minor.
