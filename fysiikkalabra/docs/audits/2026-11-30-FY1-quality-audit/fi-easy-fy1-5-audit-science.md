VERDICT: PASS
CONTENT-HASH: 1d7c1d40a93f5836

Quality audit (science, full) of the Selkeä suomi lesson, not a gate. Focus: does the simplified text keep the physics of the Finnish source (numbers, units, conditions)? Hash checked at start and end, unchanged.

## Findings
1. **Minor (source-level, same in fi, en and fi-easy): the Voyager 2 data don't match the course scope note.** Evidence: lesson.md, Esimerkki: "$s_0 = 119{,}0\,\text{AU}$ (Burlaga ym. 2019)" and "Luotaimen nopeus Aurinkoon nähden oli silloin $v = 15{,}341\,\text{km/s}$ (NASA/JPL)". The scope note gives "119,7 AU (NASA/JPL)" and calls 15,341 km/s the JPL mission-status speed. The Periaate step says the speed fell by about 0,1 km/s over 2018–2026, which suggests 15,341 km/s is not the speed "silloin" (at the crossing). The lesson is consistent with itself (142,6 AU vs 143,05 AU). Fix: have the teacher pick one source pair, or drop "silloin" from the speed.

No Critical or Major findings. The splitting into short sentences never drops a condition. For example, "Oletetaan, että tasainen liike alkaa nollakohdasta. Silloin … Paikka ja aika $t$ ovat suoraan verrannollisia" still puts the condition first. "Silloin vain matka $\Delta s$ on suoraan verrannollinen aikaan. Paikka $s$ ei ole." keeps the $s_0 \neq 0$ case. The sim box keeps "Kitkaa ei ole, kiihtyvyyttä ei ole".

## Translation fidelity (evidence)
- A script counted every number in fi and fi-easy (lesson.md, inquiry.json, exit-ticket.json). They match except for one "8": "joten 8 vuodessa" became "Kahdeksassa vuodessa", which is the same value written as a word.
- All three inline SVGs have the same geometry in fi and fi-easy.
- In inquiry.json, all 19 activities keep the same correct options, answers, tolerances, mistakes, experiment initial/locked/vary/measure values and hint and criteria counts.
- The meta.json `key_concepts` are right: tasainen liike = suoraa pitkin, nopeus pysyy samana; suoraan verrannollisuus = kaksinkertaistuu yhdessä.

## Recomputed (one script, own formulas)
Esimerkki: 2922 vrk, 0,0088602 AU/vrk, 144,89 AU ≈ 2,17·10¹⁰ km, and 15.2.2026 gives 142,56 AU. Siirto 390 m (mistakes 1092 and 270). Tarkistus 4,0 m (mistakes 7 and 3). Ennuste 2 gives 14 m. Virhe 23 m. Exit ticket 30 km and 10 m. The quotients are 5,0 and 3,5 m/s. All match.

## Scores
- **1 Physics and mathematical correctness: 4.** The physics is right and the same as the source. Only the shared source-labelling imprecision keeps it from 5.
- **6 Experimental reasoning and data analysis (physics): 4.** The experiments lock s₀ and v and vary t, and model values are labelled. Uncertainty appears only in the Voyager–JPL comparison.
