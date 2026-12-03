VERDICT: PASS
CONTENT-HASH: 1d82b49cd028e3dd

1. Blocking: none

2. Polish
- waste-data, the 50 % distractor's feedback: "Momentum is shared, not energy" is loose. Better: "The two products get momenta of equal size. The lighter neutron therefore moves faster and takes most of the energy" (C, not a finding).
- The tritium solution's reasonableness check says "about 94 kg of fuel". $3.156 \cdot 10^{16}\ \text{J} : 3.4 \cdot 10^{14}\ \text{J/kg} = 93\ \text{kg}$, or $94\ \text{kg}$ with $3.37 \cdot 10^{14}$. That is harmless.
- The Summary still names only the 2050 net-zero milestone. Since the opening section now names two milestones, adding the 2030 cut would keep them consistent. It is not wrong as it stands.

3. Checked
- I recomputed every number in one script of my own, comparing the text's values with mine.
  - Worked example: $E_1 = 2.820 \cdot 10^{-12}\ \text{J}$, $m_1 = 8.355 \cdot 10^{-27}\ \text{kg}$, $e = 3.375 \cdot 10^{14}\ \text{J/kg}$, ratio $7.27 \cdot 10^{6}$.
  - Electron share: $0.022\ \%$ for D+T and $0.018\ \%$ for T. The new "atomic mass" wording is correct, and the electron remark holds at three significant figures.
  - fuel-data: $3.298 \cdot 10^{14}\ \text{J/kg}$ and ratio $7.11 \cdot 10^{6}$. The answer is $7.1 \cdot 10^{6}$ (tolerance 3 %, rounded inputs stay inside). Mistake value: $7108$ ✓. Petrol equivalent $1.49\ \text{kg}$. Two significant figures from $0.21\ \text{mg}$ is the right reason.
  - waste-data: $14.1 : 17.6 = 0.801$. Kinematic check: $E_\text{n} = Q\, m_\text{He}/(m_\text{He}+m_\text{n}) = 14.05\ \text{MeV}$. There is exactly one correct option. Each distractor is really wrong (20 % share; neutron held in the plasma, but it is uncharged; equal split), and its feedback is right. Alpha heating is attributed correctly.
  - Tritium task: $N = 1.119 \cdot 10^{28}$, $m = 56.07\ \text{kg}$. Mistakes: $93.5$ ✓ and $1.78 \cdot 10^{-6}\ \text{kg}$ ✓. The 25 kg stock is $2.24$ times smaller and lasts about $5.4$ months (teacher.md says "five").
  - check-2: $(1/2)^{10/12.3} = 0.569$, so $14.2\ \text{kg}$ is left; the decay is $5.48\ \%$ a year. The "5.5 %" correction is right.
  - grid-data: wind + solar $17.2\ \%$; coal + gas $54.8\ \%$; the table sums to $100.0\ \%$. Low-carbon $43\ \%$ against the $40.1\ \%$ listed is explained by the bioenergy in "other".
  - Deuterium: $1$ in $6420$ and $0.035\ \text{g/L}$. NIF: gain $1.54$; $300 : 3.15 \approx 95$, i.e. "about a hundred times".
- IPCC SR1.5 milestone (about 45 % below 2010 by 2030, net zero around 2050): it agrees with the source in unit.json and is used consistently in the opening section, the Key idea timing paragraph and the grid-discuss model answer. STEP 2040 likewise agrees with its source.
- Sorting task: all nine items are classified as the revised definitions say. The two invented items are labelled "typical example", so no data is presented as measured that is not. The model answer, criteria, word bank and teacher.md assessment agree with unit.md.
- Fuel and breeding equations, the fission/fusion table, waste and activation statements (about 100 years), the no-runaway argument and the find-error distractors and feedback are correct. teacher.md timing adds up to 75 min (Investigate 32 min).
- The deterministic check line reports a missing `sovella/tasks.json`; this unit has no Sovella task set, so it was not judged. Unit hash is the same at start and end.
