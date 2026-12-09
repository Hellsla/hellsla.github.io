# Science review, round 2: Lesson 2 work half and model answers (PR 2.5a)

VERDICT: PASS

## Round-1 findings
- **Major, claim / challenge-criteria / a-claim** (k cannot be isolated): fixed. The claim frame no longer asks for "small $k$". challenge-criteria says "the best wrapping in your experiment". fair item 4 and a-claim say that the test compares wrappings (material and thickness together), that $P$ falls when $k/d$ is small, and that foil works mainly on radiation and still air.
- **Minor, a-ex3** significant figures: fixed ($0.68$, $0.39\,\text{K/min}$, ratio $1.7$, with the reason given).
- **Minor, a-claim vs a-ex5** ("safe from one test"): fixed ("the claim holds for this test", and a-ex5 asks for a repeat).
- **Minor, a-ex5 reason 1**: fixed. It now says that the cup starting $7\,\text{K}$ cooler ends cooler at the same rate.
- **Minor, a-ex6 last paragraph**: fixed. Only doors, windows and pipes justify "larger".
- **Minor, a-check 2**: fixed. A low-emissivity or multilayer skin cuts radiative loss at night, and shade is limited to the day.

## Major
None.

## Minor (new, not blocking)
- **a-ex5, fix for reason 1** (B): "or compare the fall in temperature instead of the final temperature" is fair only when the starts are close. In Newton cooling the fall grows with $T_0-T_\text{room}$, so the cup at $41\,{}^\circ\text{C}$ falls less, even with the same wrapping. Suggest: "…or, if the starts differ a little, compare the falls and say this is only approximate".
- **a-ex3** notation: the text defines $\Delta T$ as start minus end, which is the opposite of the usual $\Delta T=T_\text{end}-T_\text{start}$. Suggest naming the fall ($\Delta T_\text{fall}$) or writing the rate as $-\Delta T/\Delta t$.
- **a-ex6 check**: "$1.16\cdot10^{9}/3.6\cdot10^{6}$" reads as $(1.16\cdot10^9/3.6)\cdot10^6$. Write $\dfrac{1.16\cdot10^{9}}{3.6\cdot10^{6}}$. The comparison "about what a flat uses in a winter month" holds only for a flat without electric heating ($\sim300\,\text{kWh}$). Either qualify it or drop it.

## Checked
- Independent recomputation: ex1 $32\,\text{W}$; ex2 $0.32\,\text{m}$ (the "at least" limit is exact, so no rounding issue); ex3 $0.675\to0.68$ and $0.390\,\text{K/min}$, ratio $1.731\to1.7$, difference $5.7\,\text{K}$; ex6 $P=960\,\text{W}$, $t=1.2096\cdot10^6\,\text{s}$, $E=1.161\cdot10^9\,\text{J}\approx1.2\,\text{GJ}=322.6\,\text{kWh}\approx3.2\cdot10^2\,\text{kWh}$. All page values agree.
- Figure 5 (`s-fig-cooling-1280.png`): the ten points match ex-data. Newton fits toward $21\,{}^\circ\text{C}$ give a roughly constant per-$5\,\text{min}$ rate constant ($0.20$–$0.21$ bare, $0.09$–$0.11$ wrapped), so "the curves bend near room temperature" is right, and so are the sim spec's $\tau\approx24$ and $51\,\text{min}$.
- a-ex4 (vacuum flask), a-check 1 (halving) and a-check 3: correct.
- Safety (at most $50\,{}^\circ\text{C}$, no kettle) agrees with the $45\,{}^\circ\text{C}$ start. The fair test, procedure, readings, error list, lunar night ($\approx14\,\text{days}$), the Mars night (about half a sol) and the challenge-criteria rows are correct for the level and consistent with each other.
