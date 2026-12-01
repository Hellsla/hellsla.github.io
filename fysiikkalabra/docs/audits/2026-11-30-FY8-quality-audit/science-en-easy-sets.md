# FY8 quality audit 2026-11-30: science (physics and mathematics), en and fi-easy fy8-9, Sovella set, Esimerkkikoe

Science reviewer, fresh full assessment of four items. Earlier PASS reports were not relied on; no content file was
changed. Every numeric answer, rubric sum and point total below was recomputed independently in one script per item.
The scripts used my own formulas, a separate least-squares fit and the simulation's own JavaScript random number
generator run in Node. Severities follow `docs/EDITORIAL_QUALITY_STANDARD.md`; A/B follow `docs/physics-guardrails.md`.

Content hashes were taken at the start and again at the end, and they had not changed:
- en fy8-9: `37809b21af7c6c0d`
- fi-easy fy8-9: `10e59ab40e812232`
- Sovella FY8: `2eca79ed0e1b7452`
- FY8/koe: `46ac8e1c30d0df71`

## 1. fy8-9 *The decay law and half-life* (en), audit round 1

**Verdict: PASS.** No Critical or Major finding.

**Translation against the Finnish.** I compared every number in lesson.md, inquiry.json, exit-ticket.json,
exercises.json and solutions.md with fi, SVG markup excluded, as multisets. The en text adds or drops no number;
the only extra token is the exponent in "the unit $10^{14}$" (L2-02), which is only phrasing.

The English uses the same terms as the glossary:
- activity, with $1\,\text{Bq} = 1\,\tfrac{1}{\text{s}}$
- decay constant, with the unit $\tfrac{1}{\text{s}}$
- half-life, defined as "half of the undecayed nuclei"

It gives the same model conditions:
- the decay law holds for a large group, while a small group deviates randomly;
- "in practice" independent of temperature, pressure and chemistry;
- no memory;
- the daughter nucleus is stable in the simulation.

The simulation's canvas, controls and readout are in English on the en page (sim-1280 capture).

**What I recomputed (all agree):**
- **Theory numbers:**
  - Tc-99m: $\lambda = 3.204\cdot10^{-5}\,\tfrac{1}{\text{s}}$
  - "Find the error": $4.33\cdot10^{10}$ (wrong) against $6.24\cdot10^{10}$ (right), a 30.7 % error ("about 31 %")
  - worked example: factor $0.17754$, $A = 97.65\,\text{MBq}$
  - Ba-137m fit: $T_{1/2} = 151.9\,\text{s}$, −0.8 % from 153.1 s
  - check 3 (Tc against Cs): half-life ratio 43 903 ("about 44 000"), 1 459 Tc half-lives in a year, 97.7 % of the Cs left
- **Simulation values.** I ran the mulberry32 code from sim.js in Node:
  - experiment 1: 1600, 792, 399, 208
  - experiment 2: 7, 12, 13, 7, 10
  - experiment 3: 792, 800, 783, 815, 805

  These are exactly the numbers in the predictions' feedback and the conclusion's model answer. The setups isolate
  the varied parameter: experiment 1 varies t with N0, T and series locked; experiments 2–3 vary the series with
  N0, T and t locked. `simState` has `N` and `frac`. The lifetime draw $\tau = -\tfrac{T_{1/2}}{\ln 2}\ln u$ is the
  memoryless exponential model the lesson states.
- **Sovitus (Pa-234m).** My own grid least-squares fit of $A e^{-Ct}+B$ to the 21 tabulated counts gives:
  - $C = 0.010127\,\tfrac{1}{\text{s}}$, $A = 376.6$, $B = 5.54$, so $T_{1/2} = 68.45\,\text{s}$ (answer 68.4)
  - $1/C = 98.7$ (mistake value 98.7)
  - fit without $B$: 71.77 s (mistake value 71.8)
- **Figures.**
  - The decay-law graph is to scale: $\tfrac12, \tfrac14, \tfrac18$ at $y = 194.5, 253, 282.5$ against computed 194.5, 253.3, 282.6.
  - The activity graph used by check 2 and L2-10 starts at 720 kBq and has $T_{1/2} = 5.0\,\text{h}$.
- **All 22 numeric exercises** agree within tolerance: L1-01 92.82, L1-02 16.29, L1-03 0.02303, L1-04 13.34, L1-05 24.0,
  L1-07 3.125, L1-08 17.51, L2-01 1.0003, L2-02 7.294, L2-03 777.2, L2-04 0.6953, L2-05 149.2, L2-06 59.7
  (log-linear fit of all net points), L2-07 33.2, L2-08 39.69, L2-09 70.85, L2-10 0.1386, L3-01 7957, L3-02 5.046,
  L3-03 6.97, L3-04 2.683, L3-05 4.960.
- **Data consistency.** L3-04's table matches $800\cdot2^{-t/6}+200\cdot2^{-t/64.4}$ within 1 MBq at every point. L3-05's
  table matches $T_\text{eff} = 3.07\,\text{d}$.
- **Choice tasks.** L1-06 and L1-09 each have exactly one correct option. In L1-09, option D gives
  $800e^{-1} = 294\,\text{kBq}$.

**Findings**

1. **Minor (assessment consistency; shared with fi).** Target: `exercises/exercises.json` fy8-9-L2-09 and its solution.
   - Evidence: the task uses the same Pa-234m data as the lesson's *Sovitus* task and asks "What is the half-life of
     the sample?". The answer is 70.9 s with tolerance 0.02.
   - My recomputation: the two-point estimate is $200\cdot\ln2/\ln(375/53) = 70.85\,\text{s}$, but a fit of all 21
     points gives 68.45 s (as the lesson itself teaches), and the literature value is 69.5 s. A student who applies
     the fit is 3.4 % off and is marked wrong.
   - Fix: ask "Estimate the half-life from these two readings", and add one sentence to the solution saying that a fit
     to all points gives about 68 s and is the better estimate.
2. **Minor (internal consistency; shared).** Target: solutions.md fy8-9-L3-04, Reasonableness.
   - Evidence: "With a third pair of points the result stays the same: … $T_2 = 62.4\,\text{h} \approx 2.6\,\text{d}$".
   - My recomputation: 62.4 h against 64.4 h is a 3 % difference, so the result does not "stay the same".
   - Fix: "gives nearly the same result".
3. **Minor (code comment only).** Target: `lessons/FY8/fy8-9/lesson-answers.py`, comment on `ex-factor`.
   - Evidence: the comment says "0,17750"; the code prints 0.177542, and the lesson shows 0.17754.
   - Fix: correct the comment.

## 2. fy8-9 (fi-easy), audit round 1

**Verdict: PASS.** No Critical or Major finding.

The same number comparison against fi shows no difference in any of the five files. I read the fi-easy lesson prose,
all inquiry activities (prompts, options, feedback, model answers, the sim boxes) and every solution's Principle and
Reasonableness lines. The simplification keeps every condition and causal step:
- the law is for a large group;
- the probability per unit time is the same for every nucleus and independent of age;
- the background must be subtracted because it does not decay;
- a missing $B$ term makes the half-life too long;
- $A$ in the fit is counts, not activity.

The added gloss "Isotooppi tarkoittaa saman alkuaineen ydintä, jossa on tietty määrä neutroneja" is correct (C). The
Geiger caption shortens "ionising particles" to "hiukkasia", but the Aktiivisuus paragraph right after it keeps
"ionisoivista hiukkasista ja fotoneista", so nothing is lost (C). In the GA Pro steps, the Finnish menu names plus
"(englanninkielisessä versiossa *Natural Exponent*)" describe the same fit.

**Findings:** only findings 1 and 2 of item 1, inherited from the shared content. fi-easy makes neither worse.

## 3. FY8 Sovella itsenäisesti (5 tasks, 84 points)

**Verdict: PASS.** No Critical or Major finding.

**Points.** The task totals are s1 15, s2 20, s3 17, s4 16 and s5 16, which is 84. In every one of the 22 parts, the
criteria points add up to the part's points.

**Recomputation (all agree with the solutions and answers.py):**
- **s1 (aurora):**
  - photon energies 2.223 and 1.968 eV, sum 4.192 eV
  - third line $\lambda = 295.8\,\text{nm}$ (UV)
  - $5000/4.19 = 1193$ excitations
  - Si cut-off 1107 nm; a 1500 nm photon has 0.827 eV
  - the lifetime and collisional-quenching argument is correct
- **s2 (MMRTG):**
  - $\Delta m = 0.006005\,\text{u}$, so $Q = 5.594\,\text{MeV}$
  - $A = 2.232\cdot10^{15}\,\text{Bq}$, $m = 3.523\,\text{kg}$
  - Pu in PuO₂: 4.231 kg, so the share is 83.3 %
  - Po-210 after a year: 0.160 ("noin kuudesosaan"); U-238 / Pu-238 activity ratio $5.1\cdot10^7$
  - 14 a: 1790.5 W and 98.5 W
  - lung dose: $E = 2.83\cdot10^{-4}\,\text{J}$, $H_\text{E} = 0.566\,\text{mSv}$ (9.6 % of 5.9 mSv)
  - The text follows the guardrail wording: energy "muuttuu polttoaineen sisäenergiaksi … lämpönä siirtyvästä energiasta".
- **s3 (school Cs source):**
  - background 22.4 per min
  - my unweighted fit of $1/\sqrt{R}$ against $r$: slope $5.622\cdot10^{-3}$, $d = 1.31\,\text{cm}$, $K = 3.16\cdot10^4$; a Poisson-weighted fit gives $d = 1.17\,\text{cm}$, inside the accepted 1.0–1.6 cm
  - $r = 36.3\,\text{cm}$
  - dose rate there 0.23 µSv/h, or 0.27 µSv/h with $r + d$ (both accepted under "Hyväksytään myös")
  - the 20 cm point has 13–14 % relative scatter
  - 1 mm error at 3.3 cm: 6.1 %
  - The data are labelled as computed from a model with added noise, not measured.
- **s4 (first minutes):**
  - $\Delta m = 0.782\,\text{MeV}/c^2$
  - $N_p/N_n = 7.163$
  - neutrons left 0.8575, so $t = 136.1\,\text{s}$
  - with 1:5: 0.735, so 271.5 s
  - $T_{1/2} = 878.4\,\text{s}\cdot\ln2 = 608.9\,\text{s}$, consistent with the 609 s given
- **s5 (Oklo):**
  - U-235 share 2.0 Ga ago: 3.671 %
  - OL3 time 3.488 a
  - $E = 4.73\cdot10^{17}\,\text{J}$, which is about 5.8 t of U-235 at 200 MeV per fission ("noin 6 t")
  - 82 988 Pu-239 half-lives
  - The water-moderator feedback explanation is correct.

**Findings**

1. **Minor (rubric mapping).** Target: `content/fi/FY8/sovella/tasks.json` fy8-s2 b, criterion `reasonableness`.
   - Evidence: the criterion title is "Tuloksen järkevyys on arvioitu", but its detail is the calculation of the
     second asked quantity: "Plutoniumin osuus PuO₂:sta on 238 : 270 … noin 83 % siitä on plutonium-238:aa".
   - Effect: the asked share is graded under a "reasonableness" label, and no criterion grades a reasonableness check.
   - Fix: make it `calculation` (or a free criterion) with the same detail. If a reasonableness point is wanted, it
     can be the solution's own check, 0.57 W/g for Pu-238.
2. **Minor (term).** Target: `content/fi/FY8/sovella/solutions.md` fy8-s5 c, Principle.
   - Evidence: "Lämpöenergia on teho kertaa aika."
   - Problem: the guardrails keep "lämpöenergia" for FY2 only, and the task itself speaks of "lämpöteho" and "saman
     energian".
   - Fix: "Tuotettu energia on teho kertaa aika."

## 4. FY8 Esimerkkikoe

**Verdict: PASS.** No Critical or Major finding.

**Points.** The total is 70, which equals `max_points`:
- Osa 1: fy8-k1, 10 × 2 p = 20
- Osa 2: choose 2 of 4 tasks of 15 p = 30
- Osa 3: choose 1 of 2 tasks of 20 p = 20

In every part of k2–k7, the criteria points equal the part's points.

**Recomputation (all agree):**
- **k1 (choices).** The marked option is right in every item, and each distractor is wrong for the reason the
  solution gives:
  - a: count doubles, maximum kinetic energy unchanged
  - b: $W = hf_0 = 3.71\cdot10^{-19}\,\text{J}$ (2.32 eV)
  - d: 10.2 / 1.889 = 5.4
  - e: $1.9\cdot650/450 = 2.74\,\text{V}$
  - g: $3.2/0.10 = 2^5$, so 20 h
  - h: $5\cdot10^7$
  - i: 20 mSv and 1.0 mSv
  - j: d → u by the weak interaction
- **k2 (LEDs).**
  - $f$ = 4.797–6.972·10¹⁴ Hz
  - least squares: $h = 6.81\cdot10^{-34}\,\text{J s}$, intercept −0.110 V
  - My brute-force search of lines through all five ±0.05 V bars gives $h_\text{max} = 7.37$ and $h_\text{min} = 6.18\cdot10^{-34}\,\text{J s}$, so ±0.60.
  - The example reading points in criterion b lie on the fitted line (2.015 V and 2.780 V).
- **k3 (short-lived sample).**
  - log-linear fit: $T_{1/2} = 3.179\,\text{min}$, $N(15) = 30.5$
  - my unweighted exponential fit: 3.197 min and 30.9, both within tolerance
  - $\sqrt{803}/803 = 3.5\,\%$
- **k4 (D–T fusion).**
  - He-4: 28.30 MeV, 7.07 MeV per nucleon
  - $Q = 17.59\,\text{MeV}$
  - $3.37\cdot10^{14}\,\text{J/kg}$, $1.1\cdot10^7$ × coal
- **k5 (hydrogen).** 656.5 nm, 121.6 nm, 2.80 eV.
- **k6 (lead shield).**
  - net 7.9 per s
  - $\mu = 0.1137\,\tfrac{1}{\text{mm}}$, $d_{1/2} = 6.10\,\text{mm}$
  - $d = \ln(17.78/0.5)/\mu = 31.4\,\text{mm}$
  - $\sqrt{950}/790 = 3.9\,\%$
  - Extrapolation and the narrow-beam assumption are graded.
- **k7 (PET tracer).**
  - 0.321 left after 3.0 h
  - $A_0 = 1540\,\text{MBq}$ needed
  - photon energy 511.1 keV, wavelength 2.426 pm
  - patient dose 5.32 mSv
  - C-11: 0.0022 left, 2.70 TBq needed
- **Scope.**
  - The orbital is described qualitatively as a standing wave and a probability region.
  - Annihilation is argued from momentum conservation.
  - No later-course physics appears.

**Findings**

1. **Minor (B, statistics stated as a limit).** Target: `content/fi/FY8/koe/tasks.json` fy8-k3 d, criterion `uncertainty`, and
   `solutions.md` fy8-k3 d, Vastaus.
   - Evidence: "Pisteiden poikkeamat käyrästä ovat enintään noin $\sqrt{N}$:n suuruisia".
   - Problem: $\sqrt{N}$ is one standard deviation. For Poisson counts about a third of points lie further than
     that from the curve, so "enintään" teaches a limit that does not exist. In this data set every deviation does
     happen to be below $\sqrt{N}$: 0.7–16.3 against 9–28.
   - Fix: "tyypillisesti noin $\sqrt{N}$:n suuruisia (tässä aineistossa kaikki alle $\sqrt{N}$)".

## Scores

| Item | Dim 1 Physics and mathematical correctness | Dim 6 (physics: models, uncertainty) |
|---|---|---|
| fy8-9 en | **4**: every number, sim value, fit and figure recomputes; two Minor consistency slips in exercise solutions (L2-09, L3-04), nothing taught wrong. | **4**: simulated and example data are labelled, the background term and √N scatter are taught well; L2-09 contradicts the lesson's own fit of the same data. |
| fy8-9 fi-easy | **4**: same physics, every number and condition kept; only the inherited Minor findings. | **4**: same as en; the simplification loses no step of the fitting or background reasoning. |
| Sovella FY8 | **4**: all 84 points and every answer recompute; one mislabelled rubric criterion (s2 b) and one FY2 term (s5 c). | **5**: s3 has labelled model data, a linearising fit, √N uncertainty, the dominant error per region and a sound safety conclusion. |
| Esimerkkikoe FY8 | **4**: every key, answer and point total is right; one Minor B overstatement in k3 d. | **4**: error bars, extreme lines, background subtraction and extrapolation are graded well; k3 d's "enintään √N" misstates scatter. |
