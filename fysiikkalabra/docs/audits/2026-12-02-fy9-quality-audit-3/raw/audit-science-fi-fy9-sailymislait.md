VERDICT: PASS
CONTENT-HASH: a309dc117dbd635f

## Blocking
None. No Critical or Major finding.

## Polish (all Minor)
1. **Minor, tasks.json s7/s8 tolerances.** `practice.py` line 338 reads `tolerance` as relative (`tol * abs(v)`), but these values look like absolute ones: s8c `Ek` 33.91 with tol 1.0 (±100 %), s7b `W` −15 with 0.5 (±50 %), s8d `W` −6.49 with 0.5, s8b 12.558 with 0.4 (±40 %), s8c `h` 0.3. So the check against answers.py accepts almost anything here. Students see no change, because tol > 0.05 means no answer field. Fix: relative values (0.02–0.06; ≤0.05 where a field is wanted).
2. **Minor (B in a summary), unit.md Yleisiä virheitä.** "Kaksinkertainen nopeus nelinkertaistaa liike-energian ja jarrutusmatkan, ja tuulen teho kasvaa kahdeksankertaiseksi" gives no conditions. The text states them elsewhere (lt-1: same deceleration; lt-6 and the derivation: η constant, below rated power). Fix: "…jarrutusmatkan samalla hidastuvuudella, ja tuulen teho (alle nimellistehon) kasvaa kahdeksankertaiseksi."
3. **Minor, teacher.md Tutki line.** "tarranauhassa katoaa lähes $m_\text{B} : (m_\text{A}+m_\text{B})$": energy described as disappearing (guardrail). Fix: "liike-energiasta muuttuu sisäenergiaksi lähes …".
4. **Minor, teacher.md fast-group question.** It gives the "reaktiomatka noin 19 m" without a reaction time. It implies $t_\text{r}\approx0{,}86\,\text{s}$ (my figure: 22.2·0.86 = 19.1 m). Fix: add "(reaktioaika 0,86 s kuten tehtävässä *Jarrutuskoe*)".

## Checked
- I recomputed every number in one script, from the task data with my own formulas. Everything agrees with the solutions and answers.py.
  - Unit text and inquiry: wagon 41 → 20 kJ; air track KE loss 1.7 / 25.1 / 41.66 %, momentum within 2 %, every mistake value; 13.48 m/s; 3.302 MW; 6.481 kN; 1.182 m/s; 53.56 %; 53 / 84 m; −1.8 kg·m/s; 252 m.
  - s1–s8: s3 least-squares gives $k=0{,}0799$, $t_\text{r}=0{,}864\,\text{s}$, $a=6{,}26$. In s5 the implied deceleration is a constant 0.010 m/s² across all four runs, so the systematic-friction explanation is consistent. s6 force 915.9 kN, ΔT 7.14 K. s7 μ = 0.135, s7d mass cancels. s8 5.4 N s, 12.56 m/s, 8.04 m. With a drag model and Cd ≈ 0.5, the football reaches 6.7 m, so the 6.5 m is plausible.
- Rubrics: every part's criteria sum to its points, and the total is 124 as teacher.md says. Criteria ask only what the task gives. Accepted alternatives are correct.
- Figures (from the catalog): pysaytys is 80 N / 0.039 s against 20 N / 0.157 s with equal areas, which matches the choice feedback. palkit-asteikko is 40 / 25 J (green/blue). tarkistus-kolmio is 900 N, 12 ms, 27 grid squares. The tormays figure is to scale (arrows 160/80 px, bars 160/160 and 160/80).
- Every choice item has exactly one correct option, and each distractor's feedback is right.
- Scope stays within FY4, with FY3 (Q = cmΔT) and FY2 links. Data are labelled as invented.
- "Putkessa potentiaalienergia muuttuu liike-energiaksi" (s4b) is the same simplification FY4 makes, with its caveat (C), so it is not a finding.
- The unit hash is the same at start and end.

## Scores
| Dimension | Score |
|---|---|
| 1 Physics and mathematical correctness | 4 |
| 6 Experimental reasoning (physics: models, uncertainty) | 5 |
