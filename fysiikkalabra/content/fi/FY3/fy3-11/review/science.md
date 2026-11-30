VERDICT: PASS
CONTENT-HASH: 510f01b807962dbd

## Blocking

## Polish
- lesson.md:33 — "lämpötilaero kuuman lähteen lämpötilaan nähden" is a ratio, so it holds only with absolute temperatures. Fix: add "(kelvineinä)" after "lämpötilaan".
- inquiry.json:80 (sim `text`, `model`) — the text says "kaksi punnusta" hold 200 kPa, but in return mode A the canvas draws a single block (`hLow = P1*bpk`). Fix: draw two blocks in A as well, or say "punnukset".
- lesson.md:82 — the kaavat name "kaasuun tehty puristustyö :: W = p ΔV" sits next to ΔU = Q + W, where W is the work done on the gas (−pΔV). The text says "suuruus", but the formula name alone can mislead. Fix: "puristustyön suuruus" in the name, if the MAFY name list allows it.
- inquiry.json:323 (suunnittele) — the CHP plant's electricity share (45 %) is larger than the condensing plant's (40 %), but lesson.md:56 says CHP electricity is "yleensä pienempi". The task's fuel note explains the difference, but only at the very end. Fix: say "maakaasua polttava" in the CHP bullet itself.
- lesson.md:35 (heat-engine figure) — the labels Q₁, W and Q₂ are energies, but the legend says the arrow width shows power. Fix: "nuolen leveys kuvaa energiaa" or label the arrows with powers. Style only.

## Checked
- One script recomputed every number: kertaus 250 J; pred-1 300 J (Q = 750 J); exp-1 ΔV 2,00 l, W 400 J, ΔU 600 J; exp-2 A: Q₁ = Q₂ = 500 J, W = 0; exp-2 B: 650/550/100 J, η 15,4 %; virhe 360 J; worked example 0,380 / 310 MW / 0,880 / 60 MW; suunnittele 2000 / 1250 / 800 MW, mistakes 941 and 667; siirto 22,5 MW and 2,57; check-2 450 J; exit ticket 100 J, 18 kW, 42 kW; lesson-answers.py. All agree with the lesson.
- Sim physics: monatomic ideal gas, every phase's heat and work correct, Q₁ − Q₂ = W = (p₁ − p₂)ΔV equals the lift of the moved weight, ΔU over a cycle 0. Checked in Playwright through `simDebug.finish()`: `simState` gives Q₁, Q₂, W, η, dV and dU as above for Q = 500 and 1000 J in both modes, and gives η only for a finished cycle.
- Experiments: exp-1 varies only Q and locks the return mode; exp-2 locks Q and p₂ and varies the return mode. The measured keys exist at those values.
- Exactly one correct option in each choice item. Every distractor's feedback is right, and the numbers in the feedback match the model values.
- First-law sign convention (W = work done on the gas) is consistent with the prerequisite chapter in the theory, summary, kertaus, virhe and the sim's calc box.
- Efficiency guardrails: electrical efficiency and total efficiency are kept apart, the heat pump's lämpökerroin is not called an efficiency, the resistance heater is practically 100 %, and no "lämmöksi" except in a wrong option.
- Second law stated qualitatively, and cycles are said not to be calculated in this course. This is within the slot's thematic note.
- Worked example: symbolic first, all seven stages, significant figures justified, and the CHP mechanism (higher condensing temperature) is correct.
- Figures: heat-engine arrows 60 = 24 + 36 (40 %) and heat-pump arrows 20 + 40 = 60, both look to scale. The piston and pV figures are marked as schematic.
- Real-world magnitudes (40 % / 35 % / 30 %, CHP 85–90 %) are plausible.
