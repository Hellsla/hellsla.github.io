VERDICT: PASS
CONTENT-HASH: d199700f0e0aeb44

## Blocking

## Polish
- s3 b tick 4 detail still describes only the fitted line. Add the ratio of two distant points, which the tick now accepts.
- Sentences that name a less fitting tick: s1 $hc = 1240\,\text{eV}\cdot\text{nm}$ (the unit tick fits, since its detail otherwise expects joules); s4 c $135$–$140\,\text{s}$ (add the unit and rounding tick); s5 a $3.7\,\%$ (add the rounding tick).

## Checked
- Round 5 judged only commit dd6763ee. The reworded s5 a answer says the same as before, and $3.7\,\%$ is right (recomputed 3.67 %). The shortened quotation in s1 still names a single tick, s1 a tick 1.
- Round 4 judged only s3 b tick 4 (commit acad6c87). **The net-rate finding is fixed:** the tick now says net count rates, and the ratio at 2.0 and 20 cm gives $d \approx 1.27\,\text{cm}$, inside the accepted range.
- Round 3 judged only commit 7c942cdc. s1 a tick 1 is right: the level gaps 2.22 and 1.97 eV give 559 and 629 nm. s3 b tick 4 now covers both accepted methods. The naming sentences match the new ticks.
- Round 2 judged only the fixes. **The s3 d finding is fixed:** the dose-rate sentence now names only the calculation tick, which $0.27\,\mu\text{Sv/h}$ satisfies.
- Delta review of the rubric change (criteria to ticks, and the tick sentences in Hyväksytään myös). The hash above is that of the fixed content.
- One script recomputed the numbers in the ticks and details from the task data:
  - s1: 2.22 and 1.97 eV, 296 nm, 1193, 1107 nm, 0.83 eV; 559 and 629 nm.
  - s2: 0.006005 u, 5.59 MeV, 2.23e15 Bq, 3.52 kg, 4.23 kg, 83.3 %, 0.160, 5.1e7, 1791 W, 98.5 W, 2.83e-4 J, 0.566 mSv (0.556 with 5.5 MeV).
  - s3: d = 1.31 cm, r = 36.3 cm, 0.23 and 0.27 µSv/h, 13.5–14 %, 1.8 %, 6 %.
  - s4: 0.782 MeV, 7.16, 0.8575, 135 s, 0.735, 271 s.
  - s5: 7.16, 1.36, 3.67 %, 1 : 26, 3.49 a, 43 000, 83 000 half-lives.
- Each tick was compared with its old criterion and the task text: none asks for more than before, and the points are unchanged. The physics of the ticks is right.
- Compared with fi: the ticks and details have the same content in en and fi-easy.
