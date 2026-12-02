VERDICT: PASS
CONTENT-HASH: a3fd24e9d4512fee

## Blocking

## Polish
- inquiry.json koe-3 question.solution — the step is headed "Kuvaajan lukeminen", but the student reads a table, not a graph — rename it "Taulukon lukeminen".
- lesson.md "Valosähköinen yhtälö" — the only reason given for $E_\text{k,max}$ being a maximum is the energy lost on the way to the surface. Electrons that start below the most weakly bound level also leave with less (the "energia" figure already says W is measured from the most weakly bound electron) — optionally add "tai on sidottu tiukemmin".
- inquiry.json simulaatio.model — "Mallin tulokset vastaavat sitä, mitä 1900-luvun alun kokeissa mitattiin" — the linear $E_\text{k,max}(f)$ was measured precisely only by Millikan in 1916 (the theory names him). Consider "Lenardin ja Millikanin kokeissa".
- lesson.md "Fotoni: valon energiakvantti" — "Jos $hf > W$, elektroni irtoaa" reads as if it always does; the model box says correctly that only a small share of photons frees an electron. "voi irrota" would match the next paragraph's "voi irrottaa". Level C, not a finding.

## Checked
- I recomputed every number in one script with my own formulas, and all match lesson-answers.py. Checked: pysähdy 1 ($6{,}9\cdot10^3$ s ≈ 1,9 h), pysähdy 3 (0,7 → 3,7 eV, ratio 5,3), the eV conversion example (2,00), 500 nm (3,97e-19 J, 2,48 eV), hc = 1240 eV nm, λ0 for Na (543,9 nm) and Zn (287,7 nm), 365 nm UV-A at 3,40 eV < 4,31 eV, worked example 0,782 eV, koe-3 (540 nm emits with 0,016 eV, 545 nm does not), kertaus, virhe (3,97e-28 J), siirto 652,6 nm, tarkistus-2 2,756 eV, and the exit ticket (6,6e-19 J, 4,1 eV, 2,10 and 2,64 eV).
- The numeric mistake values are right: f0 for Na is 5,51e14 Hz, f0 for the photocathode 4,59e14 Hz, W left in eV gives 1,05e-16 nm, and the result left in joules is 4,41e-19.
- Kuvaaja figure (to scale): f0 Na at x = 207,5 and Zn at 307; the line ends at 4,34 and 2,31 eV; both slope-triangle corners lie on the Na line (slope 4,12e-15 against h/e = 4,14e-15 eV s, which is within the pixel rounding).
- Energia figure: the bar heights are in proportion to 1,91, 2,28 and 3,06 eV, and 544 nm gives 2,279 eV, so labelling it "hf = W" is right.
- sim.js implements E = hc/λ and Ek = E − W only when E ≥ W, with n = 0,4·I. The speed setting changes only the animation. simState has the measured keys E, Ek and n. The adapter sets lambda, I and metal. The 5 nm slider step reaches every value the experiments ask for.
- Each experiment varies one parameter with the others locked (koe-1 and koe-2 lock λ and metal; koe-3 locks I and metal). The model box states that intensity means photon rate and why real light of shorter wavelength carries fewer photons at the same power.
- Predictions, kertaus, virhe and tarkistus-1 each have exactly one correct option. The distractor feedback is right and uses the same numbers as the model.
- The causal chain (one photon to one electron, no accumulation of energy, intensity sets the number of photons, frequency sets the photon energy) is the same in the theory, the misconception box, the summary, the conclusion model answer, tarkistus-3 and the exit ticket.
- Scope fits FY8: E = hf, the electronvolt with the conversion shown, and no de Broglie.
- UV-C safety is stated, and so are the condition of a negatively charged plate and the effect of a clean surface.
