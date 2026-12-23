VERDICT: PASS
CONTENT-HASH: bec137c43837b8eb

## Blocking

## Polish
- lesson.md nodes figure — 2s nodal sphere drawn at ~1/3 of the outer radius (model ~1/5); caption says not to scale, so optional.
- inquiry.json johtopaatos model — "most common distance about 0.2–0.3 nm" for n = 2: the model values are 0.27–0.29 nm (2s) and 0.23 nm (2p) in 0.02 nm bins.

## Checked
- Recomputed in one script. Worked example: ΔE = 1.8889 eV = 3.0260·10⁻¹⁹ J, hc = 1.98647·10⁻²⁵ J m, λ = 656.47 nm, given as 656 nm (3 s.f. from 13.6 eV). tarkistus-3: 10.2 eV; ratios 3.1 and 6.4 to visible photons.
- 1s 90 % radius is 2.66 a0 = 0.141 nm. Cloud figure to scale: circle 58.55 px at 415 px/nm = 0.141 nm; 902 blue and 98 grey of 1000 dots; the N = 1 dot is at 0.053 nm.
- 2s and 2p 90 % boundaries (my own grid in r and cos θ): R = 0.483 nm both; the 2s gap is 0.096–0.118 nm. Most probable radii: a0, (3+√5)a0 = 0.277 nm, 4a0 = 0.212 nm.
- sim.js: the densities 1s e^(−2r), 2s (2−r)²e^(−r), 2p r²cos²θ e^(−r) are correct. The samplers are right: Gamma(3, ½) for 1s, Gamma(5, 1) for 2p, μ = ∛(2u−1) for 2p, inverse CDF for 2s. Normalisations 1/4, 8 and 24 are right. Inside means density > threshold; the extent is along the z axis.
- I ran the sim's own functions in node. Seeds 1–4: N = 10 gives 8, 9, 9, 10 inside; N = 1000 gives 918, 901, 908, 903 (82 outside in the first series). Matches the prediction 1 feedback. For seeds 1–3 the 1s histogram peak is 0.05 nm and the greatest distance is 0.31–0.39 nm (prediction 2 feedback "over 0.2 nm").
- Prediction 1: binomial P(8–10 of 10) = 0.93 and SD 0.95 points at N = 1000; exactly one option is correct. Prediction 2: the four option curves match their texts; only the hump at 0.05 nm is right.
- Experiments: koe-1 locks orb and p and varies N; koe-2 locks N and p and varies orb. simState gives k, out, frac, rpeak and R.
- Siirto: 0.90 · 6000 / 2 = 2700; SD of the upper-lobe count is 38, which matches "a few tens".
- Levels figure to scale: −13.6, −3.40 and −1.51 eV at y = 360, 120 and 75.5. Shell table: n², 2n²; virhe gives 18; exit ticket N gives 1s²2s²2p³.
- Nodes: n − 1 total; energy rises with nodes in hydrogen, and with many electrons only for the same shape, which the text states. The probability interpretation and the 90 % boundary are worded the same way in the theory, summary, checks, model answers and sim boxes. Scope: no Schrödinger equation; E_n is given as data.
