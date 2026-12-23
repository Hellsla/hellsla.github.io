VERDICT: PASS
CONTENT-HASH: 44eccf3e187c0c98

## Blocking
- none

## Polish
- solutions.md:253 and 262 (fy2-k4 e) — practice.py check FY2/koe now FAILS for fi-easy ('formulas differ from Finnish'): the display equations end in full stops, the Finnish ones in commas — restore the commas (or change fi the same way); not a pedagogy fault, but it must be fixed before merge, and the reports then need the new hash.
- tasks.json fy2-k7-d — 'koko ketju' (2 p) and 'tuotantotapa ratkaisee päästöt' (1 p) reward nearly the same thing; merge or separate them.
- tasks.json fy2-k2-d — a point is tied to the figure $4{,}3\,\text{kWh}$, which the question does not ask; award it for heat in the charger, cables and battery.

## Checked
- Delta: 'väli, jolla oikea arvo todennäköisesti on' is a better account of an uncertainty interval than 'johon oikea arvo kuuluu', and matches in rubric and model answer.
- The k4 e conclusion (overlapping intervals, difference not certain) still follows step by step.
- No other content change in this exam since the last committed passed state; tasks, keys, levels and workload not re-read.
