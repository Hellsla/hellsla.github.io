VERDICT: PASS
CONTENT-HASH: 83530c0cd8777982

(Audit, full science review of FY2 Sovella itsenäisesti. Existing PASS report untouched.)

## Blocking
(none)

## Polish
- [Minor, assessment consistency] solutions.md `fy2-s2` a): the model answer's citation of source 1 leaves out a web address. It reads "Schlömer, S. ym. (2014). Annex III … Cambridge University Press. Luettu (lukupäivä)." The task's own first criterion asks for "tekijä tai julkaisija, otsikko, julkaisuvuosi, verkko-osoite ja lukupäivä". Graded strictly against its own rubric, the model answer would not earn that point. Fix: add the IPCC AR5 WGIII report page address, as is already done for source 2 with "(verkko-osoite)", or a placeholder.

## Checked
- One script recomputed every number of the fy2-s1 solutions from the task data. All agree with the solutions and answers.py:
  - a) $E_1 = 14{,}0\,\text{GWh}$, $N = 27{,}1 \to 28$ ($27 \cdot 14{,}0 = 378\,\text{GWh} < 380$). The common mistake (rated power only) gives 8,7 → 9.
  - b) $3{,}116 \cdot 10^5$, $1{,}862 \cdot 10^5$ and $4{,}18 \cdot 10^3\,\text{t}$; cuts 40,2 % and 98,7 %.
  - c) winter wind 58,1 MW against demand 54,5 MW. In the calm spell under 7 MW, so over 73 MW is needed. Annual means 44,8 and 43,4 MW.
  - d) 9,6 GWh per park and 39,4 → about 40 parks; winter solar about 7,1 MW.
  - e) 252 + 88 + 40 GWh. Biomass capacity factor 0,114 (about one sixth of 0,70; 10,6 % of the energy). Emissions 2775 + 2102 + 9226 = 14 103 t, a 95,5 % cut. Peak 64,5 MW local plus 15,5 MW bought; 55,5 MW without biomass.
  - "Hyväksytään myös": nuclear 473 GWh and 4,6·10³ t; two biomass plants k = 0,54, 8,7·10⁴ t, 72 %.
- The e) mix also balances by season: winter biomass need 15,5 GWh against a possible 86 GWh. The chip-truck figure (about 30 loads per day at 40 MW) is plausible for η ≈ 0,35.
- Emission factors match IPCC AR5 WGIII Annex III medians (onshore wind 11, utility PV 48, nuclear 12, hydro 24, gas 490, coal 820, dedicated biomass 230). Wind range 7–56 g/kWh and 11 g/kWh = 11 t/GWh are correct.
- The biomass factor is stated as an accounting convention, in the task, the source note and the model answer, consistent with the chapter. Invented values are marked "esimerkki". No invented data is presented as measured: source 2 in s2 is explicitly fictional.
- Capacity factor is defined (mean power / rated power). Energy and power are kept apart (E = Pt; mean vs peak). Nuclear is "can be lowered, not raised above rated power". Hydro energy is limited by rainfall. No FY3 content (no Carnot limit, no chain efficiencies).
- Points: s1 3+3+4+3+5 = 18 and s2 3+3+4+4 = 14, each matching its criteria. Every criterion asks only for what the part gives and asks. Other correct choices are accepted ("Hyväksytään myös" in both tasks).
- Significant figures are justified (2 figures from the factors and percentages; the count of plants is an integer, rounded up).

## Scores
1 Physics and mathematical correctness: 5 · 6 (physics: models, data labelling, uncertainty): 5
