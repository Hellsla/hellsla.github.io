VERDICT: FAIL
CONTENT-HASH: 00837cb641ddebd6

Full review (round 1): unit.json, unit.md, inquiry.json, teacher.md, sovella/tasks.json, solutions.md, answers.py, figures.py; the diff since d9905d1974ec269d judged with it.

## Blocking
1. **A, definition (unit.json `key_concepts`, potentiaali).** "Kertoo, kuinka paljon sähköenergiaa varauksella on yhtä varausyksikköä kohti: $E_\text{p} = qV$" names the wrong quantity. Potential is the charge's electric *potential* energy per unit charge. In this unit "sähköenergia" is current-delivered or capacitor-stored energy (the new kondensaattori card). unit.md itself calls $E_\text{p}$ "sähköinen potentiaalienergia", and the new Ydinajatus introduces the word "potentiaalienergia". So the card now contradicts the theory (guardrail 6). The passed version was correct. Fix: "Kertoo, kuinka paljon sähköistä potentiaalienergiaa varauksella on yhtä varausyksikköä kohti: …"

## Polish
1. The kartta figure, row "kondensaattorin energia", writes $E = \tfrac12 CU^2$. The formula section uses $W$, and $E$ is the field strength three rows above. Use $W$.
2. s4 b: $12\,\text{kV}$ is an RMS value. The peak, about $16\,\text{kV}$, gives about $5\,\text{mm}$ in the uniform-field model. The solution already says arcs jump longer gaps; one clause naming the RMS value would do.
3. In Ydinajatus, "Kapasitanssi kertoo … Siksi varausta on vain noin $0{,}9\,\mu\text{C}$": the new definition sentence now sits between the cause (a small kondensaattori) and "Siksi". Optional: "Koska kapasitanssi on pieni, varausta on vain …".

## Checked
- I recomputed every number with my own formulas in one script (80 values). That covers the unit text's spark numbers, every inquiry answer and mistake value, the teacher's $0{,}71\,\text{mm}$, and every Sovella answer and intermediate value, including s1 d exact $6{,}354\,\text{cm}$, s3 least-squares fit 353,7 pF·mm and 22,2 pF, and s6 $F = 2P/v$ and the alternative from forces between the grids. All agree within 0,1 % (rounded quotes within 2 %).
- Every choice item has exactly one correct option, and every distractor's feedback is right (lt-1…6, virhe-etuvastus, lue-kuvaaja, öljypisara, turvallisuus, tarkistus-1).
- Rubrics: criteria sum to the points of each part. The tasks total $8$ tasks, $125$ points, as in teacher.md. Each criterion asks only for what its task gives.
- s1 force diagram: three right forces and directions; exaggerated angle stated.
- Sig figs and safe-side rounding: s8 c is rounded up to $130\,\Omega$.
- Other changed text is correct or a fair simplification: kapasitanssi "siirtyy levyille", kondensaattori, eriste, $\varepsilon_\text{r}$, maksimitehopiste, kynnysjännite, kosketusjännite, and the seven rewritten misconceptions.
- Scope is FY4 and FY6 content. "Sisäenergiaksi" is used correctly, and nothing says "lämmöksi".
