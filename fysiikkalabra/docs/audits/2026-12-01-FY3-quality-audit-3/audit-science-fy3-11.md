VERDICT: FAIL
CONTENT-HASH: 510f01b807962dbd

## Blocking
- lesson.md:33 — B (Minor). "Mitä suurempi on … lämpötilaero kuuman lähteen lämpötilaan nähden, sitä suuremman osan lämmöstä kone voi muuttaa työksi" holds only for absolute temperatures. In Celsius the ranking can flip: 20 °C/0 °C gives 1,0 but 0,068 in kelvins; 500 °C/100 °C gives 0,8 but 0,52 in kelvins. — Fix: "… kuuman lähteen absoluuttiseen lämpötilaan (kelvineinä) nähden …".

## Polish
- lesson.md:133 — the formula is named "lämpöpumpun suorituskyky", but the text, the glossary and the summary call ε "lämpökerroin". Use the MAFY name if it is "lämpökerroin"; otherwise say once that the two names mean the same thing.
- inquiry.json exp-2 question and johtopäätös — the slot says cycles are not core content. The student works out the cycle's net work (p₁ − p₂)ΔV and η = 100/650. This is acceptable as a model reading (C), but the "Kiertoprosesseja ei tällä kurssilla lasketa" line at lesson.md:33 sits awkwardly beside it. Consider "ei lasketa yleisesti".
- inquiry.json check-2 solution — "450 J, kaksi merkitsevää numeroa" is clearer written as $4{,}5\cdot10^2\,\text{J}$. The same applies to exp-1's "400 J, kolme" ($4{,}00\cdot10^2$).

## Checked
- I recomputed every answer in one script with my own formulas. Results: kertaus 250 J; pred-1 300 J; exp-1 ΔV 2,00 l, W 400 J, ΔU 600 J; distractors 600, 1000 and 4·10⁵; virhe 360 J; suunnittele 2000/1250/800 MW, distractors 941 and 667; siirto 22,5 MW, distractors 31,5 and 2,57; check-2 450 J; exit ticket 100 J, 18 kW and 42 kW; worked example 0,380/310 MW and 0,880/60 MW; lesson-answers.py 2,0 kWh and ε 3,0. All agree.
- The sim's physics (U = 3/2 pV) gives these values for cycle B at Q = 500 J, p₂ = 100 kPa: Q₁ = 650 J, Q₂ = 550 J, W = 100 J, η ≈ 15 %. For A: Q₂ = 500 J, W = 0. The pred-2 and exp-2 feedback and the model answers match.
- exp-1 varies only Qin, and paluu is locked; p₂ has no effect in A. exp-2 locks Qin and p₂ and varies paluu. simState gives dV, dU, Q1, Q2, W and eta, and eta appears only after a finished cycle.
- The net work equals the energy used to lift the upper weight, (p₁ − p₂)A · ΔV/A. That is consistent and stays inside FY3 (W = Fs).
- The sim's assumptions are stated in `model`: frictionless, massless piston, no air above it, hot plate always hotter and water always colder, no heat losses.
- Combined heat and power: electrical efficiency, total efficiency and recovered heat are kept apart, and the text says the electricity share falls. The mechanism (condensing at a higher temperature) is correct.
- The heat pump's lämpökerroin is not called an efficiency. The energy balance Q₁ = Q₂ + W is the same in the theory, the figure (20/40/60), check-c2 and siirto.
- The heat-engine figure's widths (60 = 24 + 36, η 40 %) are to scale as its label says. The piston figure says it is not to scale.
- Sign convention of ΔU = Q + W: the work done on the gas is −pΔV. It is the same in the theory, summary, kertaus, virhe and the sim's calc.
- No "lämmöksi" phrasing. The resistance heater is "practically 100 %", as the guardrails require.

## Scores
- 1 Physics and mathematical correctness: 3. Every number and model is right, with one unstated condition (B, absolute temperature).
- 6 Experimental reasoning (physics of models): 4. The model values are labelled, the assumptions stated and the controls isolated; the data are noise-free model values with no uncertainty, which suits a model investigation.
- Severities: the Blocking item is B/Minor. All Polish items are Minor.
