VERDICT: PASS
CONTENT-HASH: 5218d1d40f22f48b

## Blocking

## Polish
- inquiry.json:59 (ennuste-1, "Se nousisi" feedback) — "ei lisäisi Auringosta maanpinnalle tulevaa energiaa" is too absolute, since water vapour and clouds also absorb or reflect some sunlight — write "ei juuri lisäisi".
- inquiry.json:383 (perustele model) — "päästöjä syntyy vain valmistuksessa ja rakentamisessa" leaves out transport and dismantling, which the theory and `alkupera` list — add them.
- inquiry.json:357–361 (siirto hint 3 and solution) — the aligned chain breaks inside one product (`· 100 \\ · 10^6 kWh`) — keep the product on one row, as in the perustele model answer.
- lesson.md Esimerkki, Tulos — the two significant figures rest on 490 being a rounded median — add "(pyöristetty mediaani)", as the `aineisto` solution does.

## Checked
- I recomputed all 22 numbers of lesson-answers.py in one script with my own formulas, and all match.
- The table values match IPCC AR5 WG III Annex III medians. The note that combustion CO₂ of biomass is counted as zero is consistent across the theory, summary, ennuste-2, check-c2 and kuljetus.
- The bar chart is to scale (0,44 px per g/kWh, every bar within 0,5 px).
- Sim levels: 14 + 3·log₂(420/280) ≈ 15,8, shown as +16 °C settled. It starts from the measured +15 °C, and 560 ppm gives +17 °C (ECS 3 °C). The halving time of 2,1 s matches "noin kahdessa sekunnissa". The model box says the temperatures are source values, that −18 °C is the effective radiating temperature, and that the absorbed share is exaggerated.
- The sim.js change is drawing only. step(), LEV and simState are unchanged. The 1280 px capture shows the thermometer ticks at the right values and a readout that matches Teq.
- koe-1: Teq equals the source value at each select value, speed does not affect Teq, and at 0 ppm water vapour is removed too, as the intro says.
- Every choice item has exactly one correct option, and the distractor feedback is right. Wood does emit at least as much CO₂ per unit of energy as coal.
- The greenhouse mechanism is described the same way throughout the lesson.
- Scope: no radiative-balance calculation (that is FY3), and "lämpöenergia" is allowed in FY2.
