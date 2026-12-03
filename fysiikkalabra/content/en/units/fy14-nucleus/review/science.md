VERDICT: PASS
CONTENT-HASH: df9ad414b20c7365

## Blocking
None.

## Polish
- unit.md, *The force that holds the nucleus*, the edited sentence: "the electric repulsion of two protons is huge compared with the size of the particles" compares a force with a size, which has no physical meaning. Two possible rewordings are "huge for particles so small and light" or "huge: you will calculate it below (about $58\ \text{N}$)". The physics is not wrong, so this is not blocking. Removing the $58\ \text{N}$ leaves no contradiction with the Coulomb task.

## Checked
Full read of unit.md, inquiry.json, teacher.md and unit.json. The diff since 476b716cdaff8142 is the one sentence above. I recomputed every number in one script:
- Coulomb task: $ke^2/r^2 = 57.68\ \text{N}$ (answer 57.7, tolerance 0.02 fine). The mistakes are $1.15\cdot10^{-13}$ (dividing by $r$) and $5.77\cdot10^{-29}$ ($r$ not converted, $r = 2\ \text{m}$), and their feedback is right. $a = 3.5\cdot10^{28}\ \text{m/s}^2$ and the $6\ \text{kg}$ weight ($5.9\ \text{kg}$) are right.
- Gravity/electric ratio for two protons: $1.24\cdot10^{36}$, so "about $10^{36}$" is right in the text, pred-glue and check-3.
- Worked example (Fe-56): $56^{1/3} = 3.826$, $R = 4.59\ \text{fm}$, diameter $9.18\ \text{fm}$ (figure: 9.2). The nuclear mass from AME minus 26 electrons is $9.286\cdot10^{-26}\ \text{kg}$ (given 9.29). $\rho = 2.29\cdot10^{17}\ \text{kg/m}^3$; ratio to iron $2.9\cdot10^{13}$; teaspoon $1.1\cdot10^{12}\ \text{kg}$. Rounding the density to one figure is justified by the model. It is solved symbolically first.
- $N/Z$ table: 1.15, 1.40, 1.49 and lead $126/82 = 1.537$. Mistakes $208/82 = 2.54$ and $82/126 = 0.65$ are right. The nuclides are stable (Ca-40 observationally), and "no decay observed" fits.
- Ratios: $m_\text{p}/m_\text{e} = 1836$; $m_\alpha/m_\text{e} = 7295$ ("about 7300"). Deuterium $1/6420$ ("1 in 6400"). Stadium $100\ \text{m}$: nucleus $1.7$ to $3.7\ \text{mm}$ ("a few mm"). Atom/nucleus volume ratio $10^{13}$ to $10^{14}$.
- Notation answers: O-17 $N = 9$; U-235 $N = 143$ (distractor 327 is $A+Z$); Pb-208 $N-Z = 44$; He-3 and tritium $Z$/$N$; check-1 has exactly one isotope pair.
- Ranges figure to scale at 46 px/fm: repulsive core 0.70 fm, attraction to 2.5 fm, Fe-56 bracket 9.18 fm. This matches the text and the Wikipedia nuclear-force source.
- Physics claims:
  - The strong force is nearly charge-independent and short-range, with a repulsive core.
  - Every proton repels every other proton, while the strong force acts only between neighbours, so heavy nuclei have $N > Z$.
  - Nothing above lead is fully stable (Bi-209 aside, $10^{19}\ \text{a}$, a level-appropriate C).
  - The diproton is unbound.
  - Neutrons do not "cancel" charge: this is handled correctly in every distractor.
  - Tritium half-life $12.3\ \text{a}$ and C-14 $5700\ \text{a}$ follow the NUBASE source.
- Internal consistency: the predictions, feedback, summary, checks, model answers and teacher notes agree.
- Scope: nuclear structure only; binding energy is deferred to the next unit.
