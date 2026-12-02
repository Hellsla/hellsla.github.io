VERDICT: PASS
CONTENT-HASH: 8a50689e9b0b7df1

## Blocking
None.

## Polish
- s7 a, b, d, e: "$2{,}05\,\text{MJ}$ on laserien polttoaineeseen tuoma energia". The article (fetched 2.12.2026) says only "Kokeeseen kului energiaa 2,05 megajoulea". Physically it is laser energy delivered to the target (kohtio), and the fuel absorbed only a small part of it. Suggested wording: "laserien kohtioon tuoma energia".
- teacher.md: "Kaikki aineistot ovat keksittyjä esimerkkejä" is false for s7, whose data are real. "hajoamislaki ja gammasäteilyn vaimeneminen ovat sama laki": the two have the same mathematical form; they are not the same law.
- Figure `fotonit`: the 60 keV X-ray point sits inside the bracket "ytimen tasot". The tungsten K lines (about 59 keV) are electron transitions. Name the left bracket "uloimpien elektronien tasot".
- s6 d, hint 1: "lämpöenergiaa … polttaa". Suggested wording: "polttoaineen energiaa".

## Checked
- The hash was 8a50689e9b0b7df1 at the start and at the end. Full review. `practice.py check`: OK, 136 points, as teacher.md says.
- One script recomputed every number from the task data with my own formulas, and all agree with the texts and answers.py:
  - Inquiry: 1,88 eV; 10,2 and 12,1 eV; $d_{1/2}$ 5,79 mm, with mistakes 4,09 and 6,17. Al gamma loss 5,9 %, so 5,51 mm after correction. 1,34·10¹⁶ s⁻¹; 0,79 MeV; 0,01908 nm; 2701 a; 3,270 MeV; 16,0 µSv/h; 57,79 ng; every mistake value.
  - s1: 1,873 pm, 1047,6, 0,0681 mSv, 0,3265 ng.
  - s2: 656,47 nm, 7080 km/s, 101,1 Mpc, 497,58 nm.
  - s3: the least-squares line passes through (0; −2,24) and (8,0; 1,06); $h$ = 6,61·10⁻³⁴; $f_0$ = 5,43·10¹⁴ Hz.
  - s5: fit 153,1 s, raw fit 157,1 s, two-point 150,8 s.
  - s6: 1,342·10²⁰, 1653 kg, 1,51 kg, 58 581 kg/s, 5,26·10⁶ t.
  - s7: 1,537 and 9,40 kg. s8: 0,1386 per cm, 6,60, 2,18 mSv, 23,6 cm. s9: 72, 116,7 Mpc, 1,358·10¹⁰ a.
- The referenced figures carry the same data: fy8-13/vaimennus is 80·0,5^{d/5}, and fy8-16/hubble-t passes through (250; 18 000).
- Every prediction has exactly one correct option, and every distractor and its feedback is right.
- Conditions are stated where they are used: one photon to one electron, a large set of nuclei, no new nuclei, a point source, small z, and the s8 limit rounded up.
- s7 matches the article and its correction note. Scope is FY8 plus FY1–FY3; "lämmöksi" is not used.
