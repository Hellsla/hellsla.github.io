VERDICT: PASS
CONTENT-HASH: f2ebc501cb688934

## Blocking

## Polish
- lesson.md "Sinkki tarvitsee lyhytaaltoista ultraviolettia", "Pinnan oksidikerros ja lika" — fi-easy: "oksidikerros" is not explained. Fix: "Pinnan oksidikerros eli metallin ja ilman reaktiosta syntynyt ohut kerros sekä lika heikentävät ilmiötä."
- lesson.md same section — "vain, jos fotonin energia on suurempi kuin sinkin irrotustyö" contradicts the rule "hf ≥ W" used elsewhere. Fix: "vähintään yhtä suuri kuin".
- inquiry.json "siirto" — the transfer task is the same one-step calculation as koe-3's question and the example (λ0 = hc/W) with new numbers. The context (photomultiplier) is new, but little is transferred. Fix: ask for something to reason about, for example whether the tube detects 700 nm light, or change the quantity asked.
- inquiry.json "tarkistus-3" criterion 4 ("nopeampia elektroneja saadaan lyhyemmällä aallonpituudella") — the question asks what intensity changes and what it does not, so this criterion goes beyond it. Fix: mark it as an extra or drop it.
- exit-ticket.json Q2 answer, last sentence — "kun elektroneja irtoaa" is clumsy. Fix: "Saman värin kirkastaminen lisää irtoavien elektronien määrää vain silloin, kun elektroneja ylipäätään irtoaa."

## Checked
- Learning path: the opening question (UV-C versus red) is answered by photon energy against W. The slot's goals (quantisation, the photon, E = hf, the photoelectric effect) are covered and nothing is added. Prerequisites (v = fλ, energy conservation) are enough.
- Prediction 1 can be refuted: at 650 nm, n is 0 at every intensity (koe-1). Prediction 2 is refuted or confirmed by n 8 → 16 and a constant Ek,max (koe-2). Wrong options' feedback repairs the misconception (wave model, accumulation delay, "brighter means faster").
- Variable control: koe-1 and koe-2 lock λ and the metal and vary I; koe-3 locks I and the metal and varies λ, with a numeric limit read from the table and then checked by calculation. Nothing is disclosed before the student commits. The theory comes after the experiments, and the hero figure only shows the phenomenon.
- The sim (capture #3, #43) is a model, not an arithmetic readout: photons and electrons are drawn, and the bar chart to scale shows hf = W + Ek,max. The labels are LaTeX. The text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys. The model's simplifications are named (a probability of 1, no energy loss at the surface).
- Layout: 390 px captures show nothing clipped. At 1280 px the sim sits beside the experiments. The workload is one lesson (2 predictions, 2 core experiments, koe-3 in the optional box).
- The worked example has seven stages and shows conversions, the result and a reasonableness check. The "pysähdy" items stop the student at the right points (the wave-model time of 1.9 h, Ek not doubling).
- Tarkista: tarkistus-1 has misconception-based distractors (power versus photon energy, accumulation). tarkistus-2 is a calculation with a J versus eV mistake. tarkistus-3 has observable criteria. The exit ticket tests the core idea (frequency decides, brightness does not).
- Finnish and reading level are mostly clear; "kvantittunut", "irrotustyö" and "interferenssi" are explained on first use. Glossary terms are used consistently.
- Not judged: the exercises (their own review). The hash was unchanged at the end.
