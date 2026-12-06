VERDICT: PASS
CONTENT-HASH: 8e2845a086eb9910

## Blocking

## Polish
- inquiry.json pred-3, feedback of the "kaarevalla radalla" option — "Pidempi rinne on myös loivempi": the 21 m arc starts at about 58° at h = 10 m, which is steeper than the 45° ramp. It is gentler only on average (10 m over 21,4 m of track). — write "keskimäärin loivempi".
- lesson.md:259 — "kokonaisvoiman työ on $\Sigma F\, s$" gives no sign convention here. It is right only when $\Sigma F$ is the component in the direction of motion, as in the $W = F s$ definition above. — add "(liikkeen suuntainen komponentti)" or refer back to it.
- lesson.md:349 — the reasonableness check brings in a 24 m slope length that the task does not give. The check is correct as a hypothetical, but a student may read it as task data. — keep the "Jos" wording visible, or put the length into the task statement.

## Checked
- I recomputed every number in one script with my own formulas: the worked example (924,16 J; 1569,6 J; −645,44 J; 9,90 m/s; 41 %; 27 N), the cart (36 J, 6,0 m/s), the swing (4,852 m/s and its 3 mistakes), check-2 (14,69 m/s and its 3 mistakes), Etsi virhe (6,4 / 4,2 / 5,4 m/s) and the hook (28,0 m/s). All agree with lesson-answers.py, and the rounding is justified by the limiting data.
- I solved the sim's curved-track case analytically, from $mgh_1 - F(L_1+6+L_2) = mgh_2$ with $L = R\arccos(1-h/R)$: F = 100 N gives h₂ 8,79 m, s 47,4 m, ΔE −4,74 kJ, and F = 200 N gives 7,66 m, 45,9 m, −9,19 kJ. These match the RK4 port and every feedback and model answer. v_pohja is 14,0 m/s for all masses and both tracks, and h₂ = 10,0 m without resistance.
- sim.js: Newton's 2nd law along the arc length, energies computed from the state and W = −F s from its definition, so the energy principle comes out as a result rather than being built in. The port in lesson-answers.py is line-for-line equivalent. simState gives vpohja, h2, s and dEm.
- Experiments: each locks the other three parameters and varies one (m, F, rata). The initial values match the intros.
- Predictions, Etsi virhe and the checks each have exactly one correct option, and every distractor's feedback gives the right reason.
- Theory: W = Fs (component along the motion, signed); the derivation of work–kinetic energy from a = (v₂−v₁)/t and Δx = (v₁+v₂)t/2 is correct; W_G = −ΔE_p; the energy principle and the conservation law are stated with their conditions (only the weight does work; the ground or air is at rest).
- The normal force and chain tension do no work, which is justified. Losses are described as conversion to internal energy (no "lämmöksi"), and the total energy is conserved.
- Figures: in "palkit" (said to be to scale) 160 − 64 = 96 px, which matches. "laakso" splits the energy into halves at half height, and its velocity arrows have the ratio 1/√2.
- The misconception section states its condition ("vastusvoima yhtä suuri").
- Scope: FY4 central content "mekaanisen energian säilyminen ja mekaniikan energiaperiaate"; nothing from later courses.
