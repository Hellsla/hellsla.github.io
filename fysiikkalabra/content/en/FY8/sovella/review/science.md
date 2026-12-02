VERDICT: PASS
CONTENT-HASH: 216bb159e1ef640d

## Blocking

## Polish
- s3 b: the `graph_read` detail ("from the fitted line") and Hyväksytään myös (two distant data points, $1.27\,\text{cm}$) should say the same. Add the data-point route to the criterion.
- Carried from earlier rounds: s2 c "hundreds of millions of kilograms" (the actual figure is $1.8 \cdot 10^{8}\,\text{kg}$); s3 d's $36\,\text{cm}$ is extrapolated.

## Checked
- The hash was 216bb159e1ef640d at the start and at the end. Full review (round 2). The only content change since round 1 is the s3 Common mistakes line.
- **The round-1 finding is fixed.** "the points $r = 5.0\,\text{cm}$ and $6.0\,\text{cm}$ give $d \approx 2.3\,\text{cm}$" is right. From the task data, $1/\sqrt{R} = 3.609$ and $4.101 \cdot 10^{-2}\,\sqrt{\text{min}}$ give $d = 2.34\,\text{cm}$, against the fitted $1.31\,\text{cm}$. It is the same pair as fi.
- A script compared the numbers of tasks.json and solutions.md, task by task, with the Finnish version. They are identical. I recomputed the Finnish numbers from the task data with my own formulas in one script: s1 a–d, s2 a–e, s3 a–d (least squares and the solution's line), s4 a–d and s5 a–d. All of them agree with answers.py.
- The physics is the same as in round 1:
  - Transitions and lifetimes, and intensity as the number of photons.
  - $Q$ from atomic masses, $P = AQ$, $A = \lambda N$, and the dose chain.
  - $\sqrt{N}$ statistics, $d \to u$ by the weak interaction, and the moderator feedback at Oklo.
  - Energy becomes internal energy.
- Units, rounding reasons and the accepted methods are as in the Finnish set. The rubric totals 84 points (practice.py check OK).
