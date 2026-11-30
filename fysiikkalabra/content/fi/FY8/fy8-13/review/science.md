VERDICT: PASS
CONTENT-HASH: f962c7362a12d05a

## Blocking

## Polish
- inquiry.json:726 (siirto, Vastaus) — the answer gets three significant figures "kuten 1,80 mSv/h" and the solution calls $\tfrac{1}{9}$ and $\tfrac{1}{4}$ exact, but $1{,}0$ m, $3{,}0$ m and $6{,}0$ mm are given to two figures. A student who rounds to two figures ($13\,\mu\text{Sv}$, 4 % off) lands outside the 2 % tolerance — give $r$ and $d_{1/2}$ to three figures ($3{,}00$ m, $6{,}00$ mm) or say that the geometry is taken as exact.
- inquiry.json:781 (tarkistus-2, Järkevyys) — "Kuvaajan säteily on siis hieman suurempienergistä" follows only if the concrete has the same density. A half-value layer of $5$ cm can also come from lighter concrete — write "todennäköisesti" or name the condition.
- sim.js:1035 (meter) — the window (xm − 26 px) sits about $0{,}2$ m nearer the source than the $r$ mark and the dashed line, so at $r = 1{,}0$ m the window is drawn near $0{,}8$ m on the scale. Picture only; move the line or the label to the window.

## Checked
- One script recomputed every number in lesson-answers.py with my own formulas: sim model 40/10/4,44/2,50 and 40/20/10/5,00/1,25 µSv/h; 1 Gy → 0,00024 K; 5,9 mSv, natural 86 %, radon 68 %; example 1,67 mGy → 33,3 mSv → 4,0 mSv; virhe 1,2 mSv; siirto 12,5 µSv and mistakes 37,5/25/50/750; Σw_T = 1. All agree.
- Radon fraction per breath: about $1\cdot10^{-5}$, as the pysähdy box says.
- Half-value layers for Cs-137 checked from μ/ρ: lead ≈ 5,5 mm, concrete ≈ 3,9 cm. The text's values and the model's 6,0 mm are fair. The narrow-beam and no-build-up limits are stated.
- Scale of the figures: the lahteet bars (63,5 px/mSv) are 4,0/1,1/0,8. The suoja curve gives 20/10/5 at 6/12/18 mm. In vaimennus, 40 µSv/h is at 5 cm, 20 at 10 cm and about 2,5 at 25 cm.
- ICRP 103 w_R and w_T tables, and the limits 20 mSv and 1 mSv (859/2018). Radon reference levels 300/200 Bq/m³ (1044/2018), mean 94 Bq/m³ and about 300 lung cancers a year match their sources.
- The inverse-square law's conditions are stated where it is used, and so are the limits of the effective dose.
- sim.js: Hdot = 40/r²·(1/2)^(x/6), H = Hdot·t/60. The sig() display matches the feedback values. simState carries Hdot. The slider steps (0,5 m, 3 mm) reach every value an experiment asks for.
- koe-1 and koe-2 each vary one parameter with the other two locked, from r = 1, x = 0, t = 0.
- Each choice item has exactly one correct option, and every distractor's feedback gives the right reason. ennuste-2's "heikot fotonit" distractor is answered for a single-energy source, as the model is.
- The explain model answers and criteria, the exit ticket, the summary and the glossary say the same thing as the theory.
