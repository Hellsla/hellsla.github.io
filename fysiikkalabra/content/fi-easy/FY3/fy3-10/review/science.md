VERDICT: PASS
CONTENT-HASH: fc286bcd89553e5d

## Blocking

## Polish
- lesson.md:53 — "Kelvinlämpötila on suoraan verrannollinen hiukkasten keskimääräiseen liike-energiaan": the guardrail wording is the energy of motion from place to place. This is level C, but "etenemisliikkeen liike-energiaan" would match the other FY3 chapters — add the word.
- lesson.md:59 — "matalissa lämpötiloissa. Silloin hiukkaset ovat lähellä toisiaan": at low temperature the slow particles let the attraction matter. Closeness is the reason only at high pressure — split the two reasons ("hiukkaset liikkuvat hitaasti, ja vetovoima ehtii vaikuttaa").
- inquiry.json:268 (exp-2 solution, Periaate) — "Rivi N = 100 näyttää 600 K:ssä paineen kaksinkertaistuvan, joten p ∝ T": two temperatures show a doubling, not proportionality — say "paine kaksinkertaistuu, kun T kaksinkertaistuu (kuten edellisen luvun laki p ∝ T ennustaa)".
- lesson.md:14 (fig helium-ilma) — several helium arrows run from one particle to another, which can read as particle–particle collisions or paths. The sim box and theory say the particles hit only the walls — shorten those arrows so they start at a particle and end in empty space.

## Checked
- I recomputed every number in one script, with my own formulas set beside lesson-answers.py:
  - the m/M of the four gases (0,2075/0,2064/0,2076/0,2068 mol, spread 0,56 %) and their mean 0,2071 mol
  - R = 8,32 (text 8,3); helium's R = 8,302 and its mistakes 121,7/8302/0,008302
  - the worked example: 0,2073 mol → 0,83 g; air 6,0 g; 24,1 l/mol
  - siirto: 91 200 mol → 2644,8 kg; its mistakes 9869/2,64; the check 2639 kg
  - virhe: 1,22 vs 0,083 mol; check-c2: 1,068; check-2: 3,0 (mistakes 2,25/1,69); kertaus: 150 kPa (67); exp-2: N = 50; exit ticket: 0,601 mol
  - the taulukko pV/(NT) column. All of these agree.
- Sim physics. Impulse 2m|v⊥| per unit perimeter gives exactly NkT/A in 2D. thermalize sets ⟨vx²⟩ = ⟨vy²⟩ = kT/m. The √T rescale is right, and so is the isothermal piston, which the "model" box states.
- I ran the sim headless at the taulukko states and the exp-2 states:
  - measured/predicted = 1,00 ± 0,01 throughout
  - the spread of one 2 s average is 5 % at N = 20, which matches the "±10 %" in the calc box
  - the taulukko example values (1,05; 3,91) are plausible model scatter
- exp-1 and exp-2: T and V are locked and N varies. The adapter's `get` gives `pMeasured` and `hitRate`. N = 50 is reachable with slider step 10.
- Every choice item has exactly one correct option. Each distractor's feedback names the right mechanism: more frequent hits; helium's lighter hits are offset by its faster particles; only kelvin temperatures are proportional.
- Units: kPa·l = J and Pa·m³ = J are right. The significant figures follow the datum that really limits each result: 0,83 g, 4,0 g/mol, 75 %, 29,0 g/mol.
- Scope: within the FY3 contents (ideal gas law, molar quantities, the particle model of pressure). No later-course physics.
- Figures:
  - mole-masses: 8 particles in each box, bars to scale 4 : 29 : 44
  - helium-ilma: 12 particles in each balloon, speed ratio √(29/4) = 2,69 ≈ 2,7
  - paine-ja-tekijat: N, 2N, 2T and V/2 all give 2p
- Consistency: the theory, summary, sim boxes, conclusion model answer and exit ticket say the same thing. The weighing data is labelled as invented and the sim values as model values. The rigid evacuated sphere removes buoyancy.
- The hash was fc286bcd89553e5d at the start and at the end.
