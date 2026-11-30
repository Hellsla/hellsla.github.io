VERDICT: PASS
CONTENT-HASH: 177c0177ea7e581e

## Blocking

## Polish
- inquiry.json:112 (`simulaatio.model`) — the box says that in the see-through view some *grey* points lie in front of or behind the boundary. For 2s, the *blue* hits of the outer shell also show inside the untinted gap ring and over the inner ball, and a student may read that as hits inside the gap. — Add one clause: "tilassa $2\text{s}$ myös ulomman kuoren sinisiä pisteitä näkyy raon ja sisäpallon kohdalla".
- lesson.md:53 — "Amplitudi on aallon suurin poikkeama tasapainosta" defines one amplitude for the whole wave. The next sentence then uses the amplitude at each point ("kunkin kohdan ympärillä"). — Say "kohdan amplitudi" or "aallon suurin poikkeama kussakin kohdassa".
- lesson.md:1191 — "elektronit hylkivät toisiaan. Siksi saman kuoren alikuorilla on eri energiat" leaves out the mechanism: inner electrons screen the nucleus, and an s wave reaches closer to the nucleus than a p wave. This is a fair simplification (C). Optional: add "ja varjostavat ytimen vetoa, jota s-aalto tuntee enemmän".

## Checked
- One script recomputed the following and printed them side by side with the text:
  - The worked example: ΔE = 1,8889 eV and λ = 656,47 nm, so 656 nm. The 3s→2p and 3d→2p transitions are both allowed and give the same line.
  - Numeric answers: tarkistus-3 is 10,2 eV, and its mistake values 17,0 and 3,4 eV are right. siirto is 2700, with mistakes 5400 and 3000. The pysähdy items give 0,20, n = 3 and 6.
  - Shell counts: n² and 2n² are right, and so is the virhe item's 18.
  - The 1s orbital's 90 % radius is 0,1408 nm, i.e. 2,66 a₀. The most probable radii are 0,053 nm for 1s, 0,277 nm for 2s and 0,212 nm for 2p.
  - The 90 % extents of 2s and 2p are both 0,483 nm, from my own grid integration. The 2s gap is 0,096–0,118 nm, which matches sim-spec.
- Simulation (sim.js):
  - The densities for 1s, 2s and 2p_z are correct.
  - Sampling is correct: Gamma(3, ½) for 1s, inverse CDF for 2s, Gamma(5) with μ = ∛(2u−1) for 2p.
  - Each boundary is a constant-density surface enclosing p, and the extent and gap bisections stay valid for p = 50–95 %. The histogram's normalisations are 1/4, 8 and 24.
  - I ported mulberry32 to Python. For N = 10, seeds 1–4 put 8, 9, 9 and 10 hits inside. For N = 1000 they put 918, 901, 908 and 903 inside, with 82 outside in the first series. These match ennuste-1's feedback exactly, and the 1280 px capture shows 918 and 82.
- Experiments:
  - koe-1 varies N with the state and p locked. koe-2 varies the state with N and p locked.
  - simState provides k, out, frac, rpeak and R. The model answer's 0,05 nm, 0,14 nm, 0,2–0,3 nm and 0,48 nm agree with the model.
- Figures:
  - cloud: its scale is right (415,9 px/nm for the circle, 415 px/nm for the scale bar). 902 of its 1000 hits are inside, and 95 % project inside the circle, which matches the 3D expectation of 94,8 %.
  - levels: drawn to scale at 23,5 px/eV.
  - nodes: labelled as not to scale, and its node descriptions are correct.
- Predictions and checks: each has exactly one correct option, and every distractor's feedback is right. The exit ticket (N: 1s² 2s² 2p³) and the explain model answers agree with the theory.
- Scope: the model is qualitative wave mechanics, uses no Schrödinger equation and gives E_n as data. This is within FY8.
