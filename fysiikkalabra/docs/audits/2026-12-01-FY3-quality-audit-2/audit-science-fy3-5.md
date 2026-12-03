VERDICT: PASS
CONTENT-HASH: a8031a30849ae43f

## Blocking

## Polish
- inquiry.json pred-2 (correct option and option 3 feedback), johtopaatos model — Minor, B-type in tone: "nopeaan mäntään hiukkaset osuvat suuremmalla suhteellisella nopeudella … työ kasvaa" is true only when the piston moves at a sizeable fraction of molecular speed. The condition is stated only in the closed *Mallin oletukset* box, while check-3 then says fast and slow pumping do about the same work. Add half a sentence at the point of use: "oikeassa pumpussa mäntä on niin hidas, että ero syntyy lähinnä lämmön siirtymisestä".
- inquiry.json kokeile.model — "Pieni ero johtuu lähinnä siitä, että hiukkasia on vain 40". Over 60 seeds the median work is 13,2 J, above the adiabatic 12,8 J. Part of the 1 K difference is systematic, because u/v̄ ≈ 1/50 is not fully quasi-static. Better: "johtuu hiukkasten pienestä määrästä ja siitä, ettei hidaskaan työntö ole täysin hidas".
- lesson.md:193 — the worked example's Periaate gives the reason as a "selvästi rajattu systeemi" but leaves out the condition that the kinetic and potential energy stay unchanged. Line 144 states it, so this is consistency only.
- inquiry.json check-2 solution — "30 J, kaksi merkitsevää numeroa" is justified by whole joules, which is decimal places. Say "kokonaisina jouleina" only.
- lessons/FY3/fy3-5/lesson-answers.py — it computes only the retrieval item. The example (110 J), pysähdy (−30 J), virhe (160 J), siirto (5,4 J and its mistakes 6,6 and 599,4), check-2 (30 J and its mistakes 230 and 10) and the exit ticket (180 J) are not computed. All are right by my recomputation.

## Checked
- All inquiry, example, pysähdy and exit-ticket numbers and every numeric mistake value, recomputed in one script.
- Sim ported to Node with the same seeded PRNG. Slow push: W 13,14 J, T 329,7 K, ΔT 36,6 K. Fast push: 19,06 J, ΔT 53,1 K. ΔT/W 2,79 K/J. Conducting wall: W 12,38 J, Q → −12,38 J, p 1,333 p₀. All match the texts.
- Model checks: adiabatic T₂ = 328,9 K, W = CΔT = 12,8 J, isothermal limit 12,1 J. Seeds 1–60 give W 11,2–15,6 J ("noin 11–15 J" holds). Speed ratios 53 and 3,5. C = 0,50 g · 718 J/(kg·K) = 0,359 J/K.
- Sim physics: elastic piston reflection gives the work. Diffuse wall re-emission (cosine law, Beta(3/2,3/2) split, Gamma(3/2) internal energy, f = 5, γ = 1,4) is a correct equilibrium. p ∝ T/V.
- koe-1 and koe-2 each lock the other parameter. simState gives W, dU, dT, Q, T and p. Waiting about 5 s returns T to 293 K.
- Every choice item has exactly one correct option, and each distractor's feedback names the right physics.
- Definitions (heat, internal energy, isolated system) and the sign convention agree across theory, figures, summary and glossary. The ΔU = Q + W condition is at line 144. There is no "lämmöksi".
- Fire piston: 5,4 J heats about 6 cm³ of air by about 1000 K, so the reasonableness claim holds.
- The adiabatic formula appears only as a sim note, not as taught content: in scope.

## Scores
- 1 Physics and mathematical correctness: 5. No errors. Every number and the sim reproduce, and the conditions are stated.
- 6 Experimental reasoning (models): 4. The experiments isolate their variables and model values are labelled as such. The real-pump limit of the fast-push result sits only in a closed box.
- Findings: all five Minor; the first is B-type in tone. No Critical or Major findings.
