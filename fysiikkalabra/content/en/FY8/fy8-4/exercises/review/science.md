VERDICT: FAIL
CONTENT-HASH: 09ef458f69263387

## Blocking
- solutions.md:520 (L1-11, reasonableness) — **A**: "That is why the momentum of light shows only in single events such as the Compton effect" is false, and it now contradicts the lesson. The new subsection says light pushes every surface it strikes, with F = P/c. L1-08 in this set says the push on a mirror can be measured. The small momentum of one photon does not mean that only single events show it: the push of very many photons is measurable and moves a solar sail. — Fix: "That is why the momentum of one photon goes unnoticed in everyday life. The push of light shows only with very many photons and a sensitive measurement."

## Polish
- Packet, not content: the exercise brief is empty in the en packet (review_packet.py finds no sections under the English headings). I took the new subsection from the lesson packet's diff.

## Checked
- Hash the same at the start and at the end. The set itself is unchanged since my last PASS; the lesson it rests on gained the radiation-pressure subsection, so I judged the set against it. My earlier PASS did not flag the sentence above.
- Recomputed all 21 numeric answers with my own formulas in one script; all agree within tolerance.
- L2-03 (mirror): states perpendicular incidence and reflection straight back; 2h/λ = 8.55·10⁻²⁸ kg·m/s, consistent with the new subsection.
- L1-08 (mirror): the correct option and the feedback agree with the new subsection.
- L1-11 comparison: 1.2·10⁻²⁷ / 2·10⁻⁶ = 6·10⁻²², about 10⁻²¹. The number is right; only the conclusion drawn from it is wrong.
- L2-06: my fit gives a slope of 2.43 pm and 4.86 pm at 180°. L3-05: p_e = 1.57·10⁻²³ kg·m/s; the two kinetic energies, 850 and 854 eV, agree.
