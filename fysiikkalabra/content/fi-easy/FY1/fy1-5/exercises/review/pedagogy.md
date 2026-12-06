VERDICT: FAIL
CONTENT-HASH: 7ae2c6e27a01a6ef

## Blocking
- exercises.json fy1-5-L2-09, option 10^7 s feedback — round 1 fix is only half right: $36\cdot3600\cdot60\approx7{,}8\cdot10^{6}\,\text{s}$ does give 10^7, but "vauhdin vain noin 0,03 km/h" is wrong: $180\,\text{km}/(2160\,\text{h})=0{,}083\,\text{km/h}$. Fix: "noin 0,08 km/h".
- Same exercise, reason 4 ("5 m/s") feedback — says the reasoning "johtaisi vaihtoehtoon 10^4" with $t=3{,}6\cdot10^{4}\,\text{s}$. Mantissa 3,6 is over 3, so it rounds to 10^5, the correct option; the stated link is false. Fix: "Silloin $t=180\,000\,\text{m}/5\,\text{m/s}=3{,}6\cdot10^{4}\,\text{s}$, ja vauhti 5 m/s on 18 km/h, pyöräilyvauhti, ei kävelyä"; drop the option claim.

## Polish
- Option 10^3 feedback now names the minute conversion; add $36\cdot60=2160\,\text{s}$ explicitly (it says "36·60 ≈ 2·10^3", fine, but the unit of 2160 is minutes, not seconds: "tunnit minuiteiksi").
- Reason 4 can be answered correctly with option 10^5 (a wrong reason with the right answer): intended, but the feedback should say so.

## Checked
- Round 1: "etanan vauhti" removed; 10^4 (50 km/h gives 1,3·10^4 s) and 10^3 (about 650 km/h) verified.
- R1: reference mantissa 1,3; R2: 4…6 km/h gives 1,1…1,6·10^5 s.
- Level 2, kinds mixed, solution has seven steps; options short for 360 px.
