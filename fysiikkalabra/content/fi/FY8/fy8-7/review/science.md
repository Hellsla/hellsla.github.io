VERDICT: FAIL
CONTENT-HASH: 6869cb4aeb7e19a2

## Blocking
- inquiry.json:422 (siirto, solution "Vastaus") — A: the question asks for the least heat per second ("vähintään"), and the solution rounds the lower limit 96,311 W down to $96\,\text{W}$. House rule P7 says a "vähintään" value is rounded up to the safe side, so the answer is $97\,\text{W}$ with two significant figures, because $1{,}0\,\text{kW}$ is given to two. The numeric answer 96,3 with tolerance 0,02 still accepts it. — fix: write "$97\,\text{W}$ (pyöristetty ylöspäin, koska kysytään vähimmäisarvoa), kaksi merkitsevää numeroa kuten $1{,}0\,\text{kW}$".

## Polish
- inquiry.json:403, 422 (siirto prompt and solution) — "Kuinka paljon lämpöä kuituun syntyy sekunnissa" and "Lämpöä syntyy vähiten" say heat is created in the body, which goes against the guardrail "heat is energy in transfer". The prompt's own "energiaero jää kuituun sisäenergiaksi" is right. — fix: ask "Kuinka suuri lämpöteho kuidusta on vähintään siirrettävä pois?" or "kuinka paljon kuidun sisäenergia kasvaa sekunnissa".
- inquiry.json ennuste-1, third option feedback — "Ylätilassa on koko ajan vain $55\,\%$" holds only above the threshold. — fix: "kynnyksen yläpuolella ylätilassa on koko ajan $55\,\%$".
- glossary.json "populaatioinversio" — "aineeseen, jossa on ainakin kolme energiatasoa" leaves out semiconductor lasers, where the lesson says the inversion comes from current in the energy bands. — fix: "atomi- ja ionilasereissa aineeseen, jossa on ainakin kolme energiatasoa".
- lesson.md:222 — "kaivon paksuus valitsee aallonpituuden": the material sets the wavelength too. — fix: "kaivon paksuus säätää aallonpituutta".

## Checked
- I recomputed every number in lesson-answers.py with my own formulas in one script and all of them agree: graph rates 2,04/2,68/3,27·10¹⁵ 1/s, worked example 3,18·10¹⁵ 1/s and 633 nm, the quantum-dot energies, CdSe bulk gap 713 nm, the check-your-understanding stops (1,9 keV; 2,76 eV, +1,0 eV), the error-spotting task (1,3·10¹⁶; the wrong 1,3·10²⁵ gives 5 MW), tarkistus-2 (532/397/228 nm) and siirto (96,3; mistakes 87,9 and 1096).
- Sim rate equations: three levels $n_2=W\tau/(1+W\tau)$, clamped at 55 % above the threshold (1,22 W); $P_\text{ulos}$ 12,5/35/80/125/170 mW; two levels $W\tau/(1+2W\tau)$ gives 33,3/40,0/45,5 %; no mirrors gives 66,7/83,3 % with no beam. The sim, sim-spec, the calc box and the feedback all agree.
- koe-1/2/3: the medium and the mirrors are locked and only P varies; simState gives n2, inv and Pout.
- Each prediction has exactly one correct option; the distractors are really wrong and their feedback quotes the model values correctly.
- Two-level saturation, three-level ruby (pump at E3, a metastable E2 of a few ms, 694 nm), the mirror threshold and laser-diode facets are correct, with their conditions stated.
- Figures: the rate graph is to scale (I checked the pixel coordinates), the dot radii are proportional to d, the inversion figure shows 7 against 4 atoms, and the process diagram is right.
- Tunnelling (exponential decay in the barrier, constant transmitted probability) and the 2025 and 2023 Nobel facts are correct.
- Scope matches the FY8 central contents and täsmennys; quantum-dot sizes stay qualitative and the example data is labelled invented.
- The worked example is solved symbolically first and has all seven stages; its significant figures are justified.
- The exit ticket and the tarkistus-3 model answer agree with the theory.
