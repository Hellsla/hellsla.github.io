VERDICT: PASS
CONTENT-HASH: de592b8af351e9f4

(Audit, full science review of the FY2 Esimerkkikoe. Existing PASS report untouched.)

## Blocking
(none)

## Polish
- [Minor, assessment consistency] `fy2-k5` a): the rubric and the model answer give different final values.
  - The `units_precision` detail says "noin $175\,\text{GWh}$", and `answer` is 175,2 GWh with ±2 %.
  - solutions.md gives "Vastaus: … noin $180\,\text{GWh}$ (laskettu arvo $175\,\text{GWh}$ pyöristettynä kahteen merkitsevään numeroon kuten teho)". 180 is 2,7 % from 175,2, so it falls outside its own tolerance.

  A grader cannot tell which form earns the point. Fix: in the detail, accept both ("$\approx 175\,\text{GWh} \approx 1{,}8 \cdot 10^{2}\,\text{GWh}$"), or make the solution's stated answer the calculated 175 GWh, as the c) part already uses.
- [Minor, consistency with the chapter] `fy2-k1` j):
  - The correct option says the greenhouse gases let sunlight through "lähes esteettä". The chapter *Energiantuotanto, ympäristö ja ilmastonmuutos* says "suurelta osin": water vapour absorbs a noticeable part of the incoming near-infrared.
  - The solution says of the −18 °C / +15 °C gap "Ero johtuu luonnollisesta kasvihuoneilmiöstä". The chapter deliberately says the gap only "havainnollistaa", because −18 °C is not a prediction.

  The option stays the only correct one. Fix: "suurelta osin" in the option and "havainnollistaa" in the solution.
- [Minor, data labelling] Real values are given without a named source and year, which the FY2 scope note asks for:
  - `fy2-k3`: "Lämpöarvot ovat tyypillisiä taulukkoarvoja" (17 and 42,7 MJ/kg).
  - `fy2-k6`: "pyöristettyjä suuruusluokka-arvioita vuoden 2025 tilanteesta" (9000 MW wind, 4400 MW nuclear, about 30 % and 90 %).

  The values themselves are right in magnitude. Fix: name the sources (MAFY or Motiva for the heating values; Fingrid or Energiateollisuus 2025 for the capacities).

## Checked
- Recomputed every number in one script; all agree with the solutions and answers.py:
  - k1: 54 kJ; 50 vs 60 Wh; 70 %; 12,5 MW. Exactly one correct option in each of a–j, and the distractor rationales are right (OL3 1,6 GW; world electricity about 3 TW).
  - k2: 38,4 and 42,7 kWh; 3,88 h ≈ 3 h 53 min; 5,12 €; loss 4,3 kWh.
  - k3: 4484 and 1686 kg. The mass ratio 2,66 = heating-value ratio 2,51 × efficiency ratio 1,06. IPCC 112 vs 74 g/MJ is correct, and the hedged carbon-origin argument agrees with the chapter.
  - k4: 5325 kWh, 35,5 %, 0,61 kW, 10,1 %. 887 kWh/kWp is plausible for southern Finland.
  - k5: 8176 → about 8200 homes; 14 MW recovered.
  - k6: production 13 700 / 12 300 / 11 600 MW; net −3500 / +500 / +1900 MW. Shares 40,9 % and 7,8 %; consumption variant 55 % and 7 %. 69,6 GWh and 4640 homes; 23,7 and 34,7 TWh. Hydro ×2,2.
  - k7: 2,16 MJ and 4,8 bananas; 2,67 h (3,3 h without η); 500 Wh = 1,8 MJ; energy ratio 0,31.
- Energy versus power is kept apart throughout (k2, k4 c, k6 d). Efficiency is divided, not multiplied. Energy is conserved, with losses going to the surroundings as heat ("lämmöksi" and "lämpöenergia" are allowed in FY2).
- Scope: E = Hm, P = E/t, a single efficiency, kWh ↔ MJ. No chain efficiencies, Carnot limit or radiative balance. The k7 c model ("pyöräilijä ei polje") is stated as an assumption.
- Points: each part's criteria sum to its points. Osa 1 20 + Osa 2 2 × 15 + Osa 3 20 = 70 = max_points.
- Every criterion asks only for what its part gives and asks. "Hyväksytään myös" covers the alternative conclusion in k3 c and the share-of-consumption reading in k6 a.

## Scores
1 Physics and mathematical correctness: 4 · 6 (physics: models, data labelling): 4
