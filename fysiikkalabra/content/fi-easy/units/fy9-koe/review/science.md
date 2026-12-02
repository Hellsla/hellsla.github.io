VERDICT: PASS
CONTENT-HASH: a17583bef5e19653

This is the full review for round 2 of the fi-easy unit and its task set. The hash was a17583bef5e19653 at the start and at the end.

## Blocking
None.

## Polish
These items from round 1 are still open. None of them is an error in the physics.
- **s1 c and s3 c, "Hyväksytään myös":** both still give the precision point for a reason that is wrong. In s1 c the reason is a-kohdan tulos, but $18\,\text{N}$ is the value that limits the answer. In s3 c the reason is $15{,}0\,\text{K}$, but $0{,}50\,\text{kg}$ limits the answer.
- **s3 c Vastaus:** it names "ajassa $6{,}0\,\text{h}$" as a value that limits the answer. The task sets this time, so it is exact.
- **s4 a:** the plan heats the water to $90\,{}^\circ\text{C}$, but it reads the end temperature "kun keitin on sammunut".
- **testi-16, option 4 feedback:** it gives where the meters are connected as the reason they barely change the circuit. The real reason is their resistances.
- **pred-2:** the prompt does not say the sled starts from rest (category C).

## Checked
- **The fix in "Vastauksen tarkkuus".** The text now says "kaavan kokonaislukukertoimet, kuten $2$ kaavassa $a = \tfrac{2s}{t^2}$". This is correct, and the formula it cites appears earlier in the same section. The rule now agrees with every precision statement in the unit:
  - $145\,\text{kg}$ gives three significant figures (Esimerkki);
  - $18\,\text{N}$ gives two (s1 c and s1 d);
  - $120\,\Omega$ and $315\,\text{kPa}$ give three (kertaustesti).
- **Recomputation.** One script of my own recomputed every number. The results are printed next to the text's values, and all agree within rounding:
  - the fall example: $9{,}9\,\text{m/s}$, which is $36\,\text{km/h}$;
  - the time budget: $310 + 50 = 360\,\text{min}$;
  - the graph figure: slope $0{,}62\,\text{m/s}$, and both read points lie on the drawn line in SVG coordinates;
  - the bath: $4{,}73\,\text{kWh}$, and more than $2\,\text{h}$ at $2\,\text{kW}$;
  - the hook and Tutki A/B: $71\,\text{N}$, $7{,}1\,\text{N}$ and $0{,}11\,\text{m/s}^2$;
  - pred-1, pred-3, pred-4 and pred-6;
  - all 12 numeric answers of the kertaustesti, every `mistakes` value and every reasonableness figure (for example $38\,\text{kPa}$, $1{,}68$, $3{,}2\,\text{s}$, $30\,\text{g}$ and $1{,}89\,\text{eV}$);
  - check-2: $0{,}44\,\text{m/s}^2$, and mistakes $1{,}6$ and $900$;
  - Sovella s1: $36{,}2\,\text{kJ}$, $134\,\text{W}$, $214\,\text{W}$, $80\,\text{W}$, $263\,\text{kJ}$, $12\,\%$, about 8 climbs and $320\,\text{kJ}$;
  - Sovella s2: fit $k = 2{,}49\,\Omega/\text{m}$ and $b = 0{,}41\,\Omega$, line values $0{,}91$ and $2{,}90\,\Omega$, $\rho = 4{,}89\cdot10^{-7}\,\Omega\,\text{m}$, single-point value $8{,}9\cdot10^{-7}$, copper $0{,}02$–$0{,}1\,\Omega$, ratio about 30;
  - Sovella s3: $31\,425\,\text{J}$, $1{,}45\,\text{W}$, and more than $5000\,\text{W}$ for the hours mistake;
  - Sovella s4: $86\,\%$, $97\,\text{s}$ and $1{,}9\,\%$.
- **answers.py and figures.py** match the task data.
- **Choice items.** Every choice item has exactly one correct option, and every distractor's feedback is correct. The ice–water, 3 dB, induction, photoelectric and line-spectrum items follow the guardrails, and energy goes to "sisäenergiaksi".
- **Rubrics.** They total 15, 16, 14 and 16 points. Each criterion asks only for what its task gives.
- **Data.** Every Sovella data set is marked "source: example". The exam structure is internally consistent: 1 + 4 + 2 = 7 answers, and 20 + 60 + 40 = 120 points.
