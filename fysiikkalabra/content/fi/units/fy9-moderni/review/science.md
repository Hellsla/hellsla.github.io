VERDICT: PASS
CONTENT-HASH: 130521c173e235d4

## Blocking
None.

## Polish
- s4 b, the round 2 change is correct. Rn-222's mean life is $T_{1/2}/\ln 2 = 3{,}82\,\text{d}/0{,}693 \approx 5{,}5\,\text{d}$. Typical ventilation exchanges about $0{,}5$ air volumes per hour, while decay removes about $0{,}0076$ per hour. So ventilation, not decay, sets the steady-state concentration, and the s4 b criteria (inflow through the foundations, only the initial nuclei follow the law) still match the solution.
- Still open from round 1, none blocking:
  - s7 a, b, d and its rubric say "laserien polttoaineeseen tuoma energia". Physically, 2,05 MJ is the laser energy delivered to the target; suggested wording: "kohtioon".
  - teacher.md says "Kaikki aineistot ovat keksittyjä", which is false for s7. It also calls decay and gamma attenuation "sama laki"; they only have the same mathematical form.
  - Figure `fotonit`: the 60 keV X-ray point sits under the bracket "ytimen tasot", but the tungsten K lines are electron transitions.
  - s6 d, hint: "lämpöenergiaa … polttaa"; suggested wording: "polttoaineen energiaa".
- tarkistus-2: the answer is 57,81 ng, while unrounded data give 57,79 ng. The difference is well inside the 2 % tolerance.

## Checked
- Unit hash 130521c173e235d4 at the start and at the end. Full review (round 2). `practice.py check`: OK.
- One script recomputed every number from the task data with my own formulas, and all agree with the texts and answers.py:
  - Inquiry: 1,88 eV; $d_{1/2}$ 5,79 mm, with mistakes 4,09 and 6,17; 1,34·10¹⁶ s⁻¹; 0,01908 nm; 2701 a, with mistakes 3192 and 10 470; 3,270 MeV; 16,0 µSv/h; Q 0,79 MeV; 57,79 ng, with mistake 115,3.
  - s1: 1,873 pm, 1047,6, 0,0681 mSv, 1,436·10¹², 0,327 ng.
  - s2: 656,5 nm, z 0,02362, 7080 km/s, 101 Mpc, 497,58 nm, Hβ 486,3 nm.
  - s3: least-squares k 4,127·10⁻¹⁵ V s and b −2,243 V; the read-off h is 6,608·10⁻³⁴; f₀ 5,43·10¹⁴ Hz; 552 nm; 590 nm gives 2,10 eV; residuals ≤ 0,015 V.
  - s4: 7,89 half-lives; 0,42 % left.
  - s5: fit 153,1 s through (0; 5,993) and (300; 4,635); raw 157 s; end points 151 s; group 166 s.
  - s6: 37,2 %, 1,342·10²⁰, 1653 kg, 1,51 kg, 58 581 kg/s, 5,26·10⁶ t.
  - s7: 1,537; 9,40 kg; 35 ng; 1 %, 0,7 %, 0,35 %.
  - s8: 0,1386 per cm, 6,60 µSv/h, 2,18 mSv, 23,6 cm. Rounding up to 24 cm is right: 23 cm gives 3,30 and 24 cm gives 2,87 µSv/h.
  - s9: 72, 116,7 Mpc, 1,358·10¹⁰ a.
- Every prediction and choice has exactly one correct option, and the distractor feedback is right. Rubric criteria ask only what the tasks give. Conditions are stated where used: one photon to one electron, a large set of nuclei, a point source, small z, constant expansion rate in s9 c.
- Scope is FY8 plus FY1–FY3; "lämmöksi" is not used.
