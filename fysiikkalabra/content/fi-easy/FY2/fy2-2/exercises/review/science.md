VERDICT: PASS
CONTENT-HASH: 7d6056c4e601e793

## Blocking

## Polish
- solutions.md (fy2-2-L3, tea-water reasonableness check) — "vaatii noin $90\,\text{kJ}$" does not say what temperature the water starts at. 0,25 kg heated from 15 °C gives 89 kJ, from 10 °C 94 kJ and from 20 °C 84 kJ, so the number is right for tap water. The calculation itself, $Q = cm\Delta T$, is FY3 and is correctly left out here. — Fix: write "hanaveden lämpötilasta kiehumispisteeseen".
- solutions.md:235 (body-fat task) — this repeats my earlier polish point, which has not been fixed. $H$ is the symbol for a fuel's heating value (lämpöarvo, $E = Hm$). Here it stands for the chemical energy of 1 kg of fat, and the guardrails keep food energy and heating value apart. — Fix: use $E_\text{kg} = 37\,\text{MJ/kg}$ instead.

## Checked
- exercises.json fy2-2-L3-05: the new wording "Yhdessä kilossa puhdasta rasvaa on kemiallista energiaa $37\,\text{MJ}$" is more accurate than before. Body fat tissue holds about 30 MJ/kg, because it is not pure fat. The data value and the answer are unchanged. I recomputed the food energy as 10,35 MJ and the use as $10{,}2 + 5{,}0 \cdot 0{,}250 = 11{,}45\,\text{MJ}$, so the deficit is $1{,}10\,\text{MJ}$ a day. Over 30 days that is $33\,\text{MJ}$, and $33 : 37 = 0{,}892 \approx 0{,}89\,\text{kg}$.
- solutions.md:105 (Olkiluoto 3 units): the added sentence says that six units are enough only on average, and that peak demand and maintenance outages would need more. That is physically right. It is a stated condition (a B-type addition), not a new claim that needs data. The numbers are unchanged: $790 : 140 = 5{,}64$, so 6 units.
- solutions.md:266 (tea water): the new check, 0,25 kg of water needing about 90 kJ to reach boiling, is correct and supports the answer of about 100 kJ as an order of magnitude. The old kettle argument used $P = E : t$, which comes in the next chapter. Removing it also removes that forward reference.
- The diff changes no answer, unit or tolerance in exercises.json, and no line of answers.py.
- The hash was 7d6056c4e601e793 at the start and at the end (`--exercises --lang fi-easy`).
