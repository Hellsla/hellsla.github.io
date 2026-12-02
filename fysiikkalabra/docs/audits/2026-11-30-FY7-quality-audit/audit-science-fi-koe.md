VERDICT: PASS
CONTENT-HASH: addb9d598021ee63

## Blocking

## Polish
- solutions.md fy7-k5 b) Järkevyys and tasks.json k5 b conclusion — Minor (internal consistency). The text says "Kaikki kolme tulosta ovat 0,8 %:n sisällä toisistaan, joten ne sopivat yhteen", and then that $d_2 - d_3 = 0{,}026\,\mu\text{m}$ exceeds the sum of their reading uncertainties, $0{,}018\,\mu\text{m}$. Recomputed: $3{,}347 \pm 0{,}012$ and $3{,}321 \pm 0{,}006\,\mu\text{m}$ do not overlap. The rubric detail also asks for "tulokset sopivat yhteen", so it rewards a claim the data contradict. A best estimate that favours the most reliable $k = 3$ would be $\approx 3{,}32\,\mu\text{m}$ (inside the tolerance). — Fix: in the rubric, write "k = 3 luotettavin; tulokset poikkeavat toisistaan enemmän kuin lukemaepävarmuus, joten mukana on muitakin virheitä"; drop "sopivat yhteen".
- solutions.md fy7-k6 c)/d) — Minor, B. The loss energy is computed as full-load loss × $4000\,\text{h}$ equivalent hours. Because $P_\text{h} \propto P^2$ and $P \le 12\,\text{MW}$, this is an upper bound: the real saving is smaller and the payback longer. Model answer d names the variation but not this direction. — Fix: one sentence in d: "täyden tehon häviö × 4000 h yliarvioi häviöenergian, joten todellinen takaisinmaksuaika on pidempi".
- solutions.md fy7-k3 d) — Minor (guardrail wording): "sauva saisi liike-energiaa ja vastus lämpöä ilman ulkoista työtä". A body does not receive "lämpöä" as a store. — Fix: "ja vastuksen sisäenergia kasvaisi".

## Checked
- I recomputed every number in one independent script and all agree. k1 0,08 V (distractors 0,06 V, 0,12 V and 0,40 mV are real errors), 73,74°, 12 cm and 3,0 m; each item has exactly one correct option, and every distractor's Perustelu is right. k2 e/m = 1,739·10¹¹ C/kg (least squares); both extreme lines stay inside all five bars and give 1,68–1,85, with 1,759 inside. k3 0,30 V, 0,50 A, 0,060 N, 0,15 W = I²R, current up the rod. k4 40 Hz, 12,37 V, 0,0516 T, 2788 turns, 3,72 A. k5 3,327, 3,347 and 3,321 µm, ±27, 12 and 6 nm, k_max = 6. k6 1,728 MW (14,4 %), 57,1 kW, N₁ = 500, 334 200 €/a, 8,98 a (9,7 a with transformer losses). k7 b = 2,758·10⁻³ m·K, 4,8 %, random 2,3–2,6 %, 9,47 µm, 5269 K.
- Physics: the direction of tungsten's emissivity effect on b, transformer flux, the single phase inversion in a soap film, and that the magnetic force does no work are all correct.
- Points: the criteria add up to each part's points; the maximum is 20 + 30 + 20 = 70. Alternatives are listed.
- Scope: FY7 only; polarisation is qualitative. The data are marked `example`.

## Scores
- Dimension 1: 4. Every number reproduces and the physics is right; one internal contradiction in a reliability judgement and one unstated bound.
- Dimension 6, physics: 5. Error bars, extreme lines, random-versus-systematic reasoning and linearisation are all correct, and the data are labelled honestly.
- Findings: Critical 0, Major 0, Minor 3.
