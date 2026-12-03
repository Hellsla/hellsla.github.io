VERDICT: PASS
CONTENT-HASH: 280dc3278a9b06cd

## Blocking

## Polish
- solutions.md L3-04 Järkevyys — "kymmeniä megawatteja (enintään noin 200 MW)" fits Finland (largest single plant Imatra about 190 MW) but the sentence does not say Finland; "Suomessa yksittäisen vesivoimalan teho…" would make the bound exact (C).

## Checked
- Hash 280dc3278a9b06cd at the start and the end.
- L2-09 → L3-06: level and id change only; the physics, answer $-40\,\text{snt}$, unit and tolerance unchanged; levels now 10/8/6, all above the 5/4/3 minimum.
- Recomputed in one script: $E = 2{,}0\,\text{kW} \cdot 4\,\text{h} = 8{,}0\,\text{kWh}$; $C = -5{,}0 \cdot 8{,}0 = -40\,\text{snt}$; at $+15\,\text{snt/kWh}$ $120\,\text{snt}$, difference $160\,\text{snt}$; Vaasan sähkö margin $0{,}41 \cdot 8{,}0 = 3{,}28\,\text{snt}$; answers.py gives $-40$ under the new id.
- Added data checked against the Yle article (fetched): Oomi $0{,}25$, Vattenfall $0{,}50$, Vaasan sähkö $0{,}41\,\text{snt/kWh}$, published 16.8.2023: real values, source named; the solution's c) uses the same three.
- L1-10 Järkevyys: $500\,\text{W}$ for a small heater is realistic (a microwave oven draws about $1\,\text{kW}$, so the change is a correction).
- L3-04: $800\,\text{MW}$ as several hydro plants' combined power still follows from the new single-plant range.
- L3-06 d): "lämpöenergia(ksi)" is the FY2 wording the guardrails keep; no "lämmöksi"; no FY3 content enters.
- The added self-assessment sentence asks nothing beyond the parts' own questions.
