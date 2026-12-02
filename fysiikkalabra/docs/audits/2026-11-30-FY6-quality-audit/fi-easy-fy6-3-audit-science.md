VERDICT: PASS
CONTENT-HASH: 9fa6f1be9fd74951

## Blocking

## Polish
- inquiry.json:477 (tarkistus-3 model; criterion 3) — "Johtimen resistanssin pitää olla pieni, jotta johdin ei lämpene vaarallisesti. Silloin jännite jää laitteelle eikä johtoon." The split makes the voltage drop sound like a consequence of not heating, and heating per metre ($I^2\rho : A$) does not grow with the cord's length; the length-dependent reason is the voltage drop (also in fi and en). B, **Minor**. — Fix: "Pitkässä johdossa resistanssi kasvaa, joten johtoon jää enemmän jännitettä ja laitteelle vähemmän. Siksi pitkässä johdossa tarvitaan suurempi poikkipinta-ala."
- lesson.md:204 — "Jännitehäviö tarkoittaa, että jännitettä jää johtoon eikä se ehdi laitteelle." *Ehdi* ("has no time to reach") suggests a delay, not a split of the voltage. C/B, **Minor**. — Fix: "…että osa jännitteestä jää johtoon, ja laitteelle jää vähemmän jännitettä."
- lesson.md:87 — "Silloin vastuksen ominaiskäyrä on suora … Vastuksen pitää noudattaa Ohmin lakia." The condition comes after the claim as a separate demand, so an S2 reader may miss that it is the condition. **Minor**, language only. — Fix: "Jos vastus noudattaa Ohmin lakia, sen ominaiskäyrä on suora, joka kulkee origon kautta."
- exit-ticket.json:8 — "Puolet pienempi pituus" (as in fi) is a loose comparison that is hard for an S2 reader. **Minor**, language only. — Fix: "Kun pituus puolittuu, resistanssi puolittuu."
- lesson.md (Mistä resistanssi tulee) — "elektroni törmää matkallaan useammin": the number of collisions grows, not how often they happen (as in fi). **Minor**. — Fix: "törmää matkallaan useamman kerran".

## Checked
- Every number in inquiry.json, exit-ticket.json and the worked example is identical to the Finnish original, and my own recomputation gives the same results: lamp 0.182→0.250 A (×1.38), 8.26/12.0 Ω, tangent 26.7 Ω, 4.8 m, 0.408 Ω and its mistake values, best line through the origin 22.0 Ω, 150 Ω, ¼.
- Guardrail P1: energy becomes "sisäenergiaksi" in the theory, the photo caption, the misconception and the ennuste-1 feedback ("valoksi ja hehkulangan sisäenergiaksi"); there is no "lämmöksi".
- The splitting into shorter sentences kept every condition: Ohm's law "kun lämpötila pysyy samana", the uniform conductor of one material for $R = \rho l : A$, the "mallin arvoja" remarks.
- Each choice item has exactly one correct option, and every distractor's feedback is right.
- The key_concepts (5 of them) agree with the glossary and the theory (NOTES §12).
- The sim and figures are the same as in fi and en (checked in the en audit: scale, the circuit, the models).

## Scores
- Dimension 1 (physics correctness): 5 — no errors; all numbers and conditions preserved.
- Dimension 6 (internal consistency, physics): 4 — consistent with fi; a few simplifications weaken a causal link (heating vs. voltage drop).
- Findings: 0 Critical, 0 Major, 5 Minor.
