VERDICT: FAIL
CONTENT-HASH: 7852e2c382acc868

## Blocking
- lesson.md:235 (Esimerkki, Tulos) — A: wrong rounding. The energy depends only on $C = 150\,\mu\text{F}$ and $U = 300\,\text{V}$, and each has three significant figures (guardrails P7: trailing zeros of a rated value count). So $W = 6{,}75\,\text{J}$ keeps three figures. Only $P$ is limited by $t = 1{,}0\,\text{ms}$ (two figures, so $6{,}8\,\text{kW}$). The text rounds $W$ to $6{,}8\,\text{J}$ and says "Tuloksissa on kaksi merkitsevää numeroa". The reason it gives ("Energia W saadaan kapasitanssista ja jännitteestä") points at three figures, not two. — Fix: give $W \approx 6{,}75\,\text{J}$ with three figures (C and U have three) and $P \approx 6{,}8\,\text{kW}$ with two (limited by $t$).

## Polish
- inquiry.json:33 (kertaus, all three feedbacks) — the energy is written $E = Pt$, but the lesson says energy is $W$ in this chapter because $E$ is the field strength (lesson.md:172). — Write $W = Pt$.
- inquiry.json ennuste-2, last option's feedback — "$5{,}6$-kertaisesti pienempi" is awkward. — "$5{,}6$ kertaa pienempi (lasin $\varepsilon_\text{r} = 5{,}6$)".
- sim.js field-line and charge spacing grow as $1/\sqrt{E}$ and $1/\sqrt{\sigma}$, so the density is only qualitative. That suits the level (C), and howto says "kuvaa" rather than "on verrannollinen". Leave the wording as it is.

## Checked
- Recomputed every number in one script with my own formulas: experiments 1–5, sim on load, worked example, pysähdy (2,0 mJ, 160 V), virhe (0,034 J; 67 680; 2820), siirto (190,35 µJ; mistakes 380,7, 0, 42,3), tarkistus-3 (11,98 J), exit ticket (1,2 mC), kertaus (4,0 J). All agree with lesson-answers.py and the texts.
- Predictions: exactly one correct option in each. Each distractor's feedback is right and uses model values (11→44 µJ, 44→89 nC, 1,0→0,18 kV).
- Playwright on the preview, through simAdapter: koe-3 after a connected-glass state gives Q = 88,5 nC at every dielectric (U 1,00/0,476/0,270/0,179 kV, W 44,3/21,1/12,0/7,9 µJ), because onSource recomputes Qheld on change. Koe-4 glass gives 495,8 nC and 247,9 µJ. Koe-5 breaks down at 3,1 kV (just above 3 MV/m, not at 3,0 kV). Disconnecting at breakdown empties the capacitor, and reconnecting restores it.
- Experiments: locked parameters isolate the varied one. simState carries every measured key (C, Q, U, E, W, lapilyonti).
- sim.js implements C = ε0εrA/d, Q = CU0 or Qheld, U = Q/C, E = U/d, W = ½QU. Its limits are stated in the model box and in the readout at breakdown. The removed legend paragraph touched no physics.
- Conditions are stated: plate-capacitor formula (small gap, filled gap); "half to internal energy" (constant-voltage source with resistance, not general); the table of ε_r and E_max values is approximate.
- Mechanisms: charging moves electrons (charge ±Q, total zero); polarisation weakens the field; the lowest-to-highest voltage argument explains ½. Heat wording follows P1.
- Figures: the energia bars and U/2 line match the line U = Q/C. In the lataus graph the charging and discharging current are opposite in sign and both decay to zero.
- Scope: charging only qualitatively, no capacitor connections, breakdown strength included.
- Hash identical at start and end.
