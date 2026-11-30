VERDICT: FAIL
CONTENT-HASH: 6869cb4aeb7e19a2

## Blocking
- inquiry.json:422 (siirto solution, "Vastaus") — A: the task asks for the least heat ("vähintään"), and the lower limit 96,311 W is rounded down to $96\,\text{W}$. Rule P7 says a "vähintään" value is rounded up, which gives $97\,\text{W}$ (two figures, as in $1{,}0\,\text{kW}$). The tolerance already accepts 97. — fix: write $97\,\text{W}$ and say it is rounded up because a minimum is asked.

## Polish
- inquiry.json:403, 422 (siirto) — "lämpöä kuituun syntyy" and "Lämpöä syntyy vähiten" say heat is created in the body (guardrail: heat is energy in transfer). — fix: "kuinka suuri lämpöteho kuidusta on vähintään siirrettävä pois".
- inquiry.json ennuste-1, third option feedback — "Ylätilassa on koko ajan vain $55\,\%$" is true only above the threshold. — fix: add "kynnyksen yläpuolella".
- glossary.json "populaatioinversio" — "ainakin kolme energiatasoa" leaves out semiconductor lasers, which the lesson describes. — fix: start the sentence with "atomi- ja ionilasereissa".
- lesson.md:222 — "kaivon paksuus valitsee aallonpituuden": the material also sets it. — fix: "säätää".

## Checked
- I recomputed every number in lesson-answers.py in one script with my own formulas and all agree. This covers the graph rates, the worked example (3,2·10¹⁵ 1/s, 633 nm), the quantum-dot energies, the CdSe bulk gap (713 nm), the pysähdy tasks, the error-spotting task (5 MW check), tarkistus-2 (532, 397, 228) and siirto (96,3; 87,9; 1096).
- Sim model: three levels clamp at 55 % above the 1,22 W threshold, with $P_\text{ulos}$ 12,5, 35, 80 and 170 mW. Two levels give 33,3, 40,0 and 45,5 %. Without mirrors the inversion forms but no beam comes out. The code, sim-spec, the calc box and the feedback all agree.
- Experiments: the medium and the mirrors are locked and only P varies; simState gives n2, inv and Pout.
- Predictions: each has exactly one correct option, and every distractor's feedback is right.
- Laser physics is correct with its conditions stated: two-level saturation, three-level ruby (metastable level of a few ms, 694 nm), the mirror threshold and laser-diode facets.
- Figures: the rate graph is to scale, the dot radii are proportional to d, the inversion figure shows 7 against 4 atoms, and the process diagram is correct.
- Tunnelling and the Nobel facts are correct.
- Scope is within FY8; quantum-dot sizes stay qualitative and the example data is labelled invented.
- The worked example is symbolic first and complete in seven stages; its significant figures are justified.
