VERDICT: FAIL
CONTENT-HASH: f57bbaca235a7064

## Blocking
- **A, solutions.md fy8-s3 Yleisiä virheitä (new line):** "the points $r = 2.0\,\text{cm}$ and $3.0\,\text{cm}$ give $d \approx 2.4\,\text{cm}$" is wrong. From the task data, $1/\sqrt{R} = 1.818$ and $2.368 \cdot 10^{-2}\,\sqrt{\text{min}}$ give $d = 1.31\,\text{cm}$, the right value by chance. The neighbouring pairs give 1.31, 1.07, 0.47, 2.34 (5–6 cm), 2.11, −0.85 (8–10 cm), 1.68 and 3.37 cm. Use e.g. 8.0 and 10.0 cm ($d \approx -0.9\,\text{cm}$) or 5.0 and 6.0 cm ($d \approx 2.3\,\text{cm}$), the same pair as the fi version.

## Polish
- s3 b: the `graph_read` detail ("from the fitted line") and Hyväksytään myös (two distant data points, which give $1.27\,\text{cm}$) should say the same. Add the data-point route to the criterion.
- Carried from earlier rounds: s2 c "hundreds of millions of kilograms" (the actual figure is $1.8 \cdot 10^{8}\,\text{kg}$); s3 d's $36\,\text{cm}$ is extrapolated.

## Checked
- The hash was f57bbaca235a7064 at the start and at the end. Full review. Since the last PASS, commit b45c3420cc changed the s3 b `graph_read` detail (correct: points at the ends of the fitted line, 2.0 and 20 cm) and added the Yleisiä virheitä line above.
- A script compared every number of tasks.json and solutions.md, part by part, with the Finnish version. The multisets are identical. The Finnish numbers I recomputed from the task data in one script (s1 a–d, s2 a–e, s3 a–d with the least-squares and the solution's line, s4 a–d, s5 a–d). All of them agree with answers.py.
- I read the whole English solutions.md. The physics matches the Finnish version:
  - Transitions and lifetimes, the photon-number argument for intensity, and $Q$ from atomic masses with the electrons cancelling.
  - $P = AQ$, $A = \lambda N$ and the dose chain $D$, $H_\text{T}$, $H_\text{E}$.
  - $\sqrt{N}$ statistics, $d \to u$ by the weak interaction, conservation of nucleon number in s4 c, and the moderator feedback at Oklo.
  - Energy becomes internal energy, never "heat" as a noun of state.
- Units, rounding reasons and the accepted alternatives are as in the Finnish set.
