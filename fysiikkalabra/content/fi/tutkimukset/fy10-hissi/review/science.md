VERDICT: PASS
CONTENT-HASH: 5665803cb45c82e0

## Blocking
None.

## Polish
- investigation.md, Käsittele tulokset ("Loppulepojakson aikana sarake voi vielä kasvaa …"): with a constant offset δa the column keeps changing during the final rest, but it can also shrink, depending on the sign of δa relative to the motion. A simulated 3-floor trip (true 15,65 m, δa = ±0,02 m/s²) gave 17,90 m or 13,40 m at the stop and 20,48 m or 10,81 m at the end of a 7 s rest. "voi vielä muuttua" would be exact. The rule itself (read at the stop, take |s| on a downward trip) is right.
- Loppunopeus bullet: $\tfrac{1}{2}\delta a\,t_\text{loppu}^2 = \tfrac{1}{2}|v_\text{loppu}|\,t_\text{loppu}$ sets a signed quantity equal to a magnitude, so it is false when $v_\text{loppu}<0$. Put |…| on both sides (error magnitude $\tfrac{1}{2}|\delta a|\,t_\text{loppu}^2$) or say "virheen suuruus". As an uncertainty estimate it is correct.
- "nopeus on palannut nollaan tai tasoittunut": with an offset the computed v drifts linearly (slope δa) during the rest, so it never levels off exactly. The end of the deceleration phase in the (t,a) graph marks the stop more reliably.

## Checked (full, 2026-12-02)
- Hash 5665803cb45c82e0 at start and end.
- Theory: Δv as the (t,a) area, displacement as the (t,v) area, and the condition "same direction → distance". The sensor reading as an offset from the rest value (≈ g or ≈ 0, depending on the app).
- Trapezoid formulas for v_i and s_i, and integral("a","t") / integral("v","t") starting from 0.
- Error growth: δa·t in velocity and ½δa t² in distance. Recomputed in /tmp/hissi/c.py for both directions and both offset signs. The distance error at the stop is 2,25 m, equal to ½|v_loppu|t_loppu in each case.
- Laajennus: subtracting δa = v_loppu/t_loppu brings the corrected v to 0 at the stop and keeps it 0 after the stop. The corrected s equals the true s exactly (±15,645 m). The Vihjeitä text matches. Unequal start and end rest means imply a changed offset: correct.
- Slope of distance against floor count = floor height. The note on overlapping intervals is sound.
- Figures: the phase arrows (up-going lift: a up, 0, down; v up throughout). The model a, v, s shapes. The drift figure.
- teacher.md misconceptions agree with the page.
- No later-course physics. Units are LaTeX with the thin space.
