VERDICT: FAIL
CONTENT-HASH: 097b6275db3d0571

## Blocking
- inquiry.json:681 (`siirto` prompt) — **A, Major.** The coil cancels Earth's field so that a beam "kulkee pitkän käämin akselilla" can be studied without that field, and the axis is parallel to Earth's field. A beam moving along $\overline{B}$ feels no magnetic force ($F = qvB\sin\alpha$, $\alpha = 0$; chapter *Varatun hiukkasen liike sähkö- ja magneettikentässä*), so the premise is wrong and contradicts that chapter. — Fix: keep the numbers and change only the purpose, e.g. "halutaan käämin sisälle lähes magneettikentätön tila herkän magneettikenttäanturin nollaamista varten". The hints, mistakes and solution then stand.

## Polish
- inquiry.json:389 (`ennuste-1` correct feedback) — "tuottavat lähinnä lähimmät kierrokset" can be read as "only the nearest turns". Safer: "suurimman osan tuottavat lähellä olevat kierrokset".
- inquiry.json:340 (`hook`) — "lähes poikittain" at 3 A holds because Earth's horizontal component is about $15\,\mu\text{T}$ and the wire is within about 1 cm. Optionally state the distance.

## Checked
- One script recomputed every number with my own formulas. Wire figure 200/100/50 µT; Pysähdy 2,51 mT; example 12,6 mT, ×251; sim load 1,232 vs 1,257 mT. koe-1 4,67/2,46/1,66/1,25 mT; koe-2 2,46/2,41/1,25/0,363 mT. Least-squares fit A = 2,465, B₀ = 0,035, ΔA = 0,012; μ₀ 1,233·10⁻⁶ (mistakes 123/1233); 1,74 % → 1,7 %; finite factor 0,983 → 1,254. siirto 0,265 A (26,5/3,33); check 2 1,5 mT (0,015/9,42); error spotting 5,03 mT. All agree with lesson-answers.py and the text.
- The invented data fit a 1,5 cm radius coil (expected slope 2,470 mT/A), so the systematic-error explanation is sound.
- sim.js uses the correct finite-solenoid axis formula. dir = 1 puts N on the right, and the outside lines run N→S.
- koe-1 isolates l and koe-2 isolates x; simState gives B and n.
- Right-hand rule: the figure (counter-clockwise, compass N tangent), Pysähdy items, tarkistus-1 and exit ticket 2 are correct and consistent.
- Conditions are stated: long wire, long air-core coil away from its ends, ends about half, compasses only when the wire's field ≫ Earth's.
- One correct option per choice task; every distractor's feedback is right.
- The fit sentence follows the guardrail ("yleensä").
- Within FY7 scope; the electromagnet is explained through domains.
- The wire graph is to scale (pixel check).

## Scores
- Dimension 1 (physics correctness): 4. Physics and numbers are right except the siirto premise.
- Dimension 6, physics (consistency): 5. Theory, inquiry, sim, figures and exit ticket agree.
- Severities: siirto A/Major; the Polish items are Minor.
