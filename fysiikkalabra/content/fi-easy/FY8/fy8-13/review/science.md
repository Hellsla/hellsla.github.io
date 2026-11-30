VERDICT: FAIL
CONTENT-HASH: 014baea53512adef

## Blocking
- inquiry.json:309 (siirto, solution "Vastaus") — A: the rounding reason is wrong. The task gives $1{,}0\,\text{m}$, $3{,}0\,\text{m}$, $12\,\text{mm}$ and $6{,}0\,\text{mm}$, all with two significant figures. They are data, not exact numbers, so the claim "Etäisyyksien ja paksuuksien suhteet ovat tarkkoja lukuja" has no basis and the answer has two figures. A student who rounds to the data's precision gives $13\,\mu\text{Sv}$. That is 4 % off, outside `tolerance` 0.02 (house rule). — Fix: write the data with three figures ($1{,}00\,\text{m}$, $3{,}00\,\text{m}$, $12{,}0\,\text{mm}$, $6{,}00\,\text{mm}$) and give the rounding reason from them. Or keep the data and answer $13\,\mu\text{Sv}$ (two figures), with a tolerance that accepts both 12,5 and 13.

## Polish
- inquiry.json:309 (siirto, Järkevyys) — "alle sadasosa säteilytyöntekijän vuosirajasta" is true but weak: $12{,}5\,\mu\text{Sv}$ is about $0{,}06\,\%$ of $20\,\text{mSv}$, so under one thousandth. — Write "alle tuhannesosa".
- assets/sims/fy8/fy8-13/sim.js:143 — The photons fly in a flat fan with a fixed ±11 px window, so the window's flash rate falls roughly as $1/r$ (about 2,4× from 1 m to 2 m), not as $1/r^2$. The readout and the Mallin oletukset box are right ("lukemat on laskettu"), but a student who watches the flashes sees the wrong law. — Add to `model` that the picture is flat and does not show the square law, or thin the emission with $1/r^2$.

## Checked
- Recomputed every number in one script (koe 1 and 2 values, example 4,0 mSv, Etsi virhe 1,2 mSv, siirto 12,5 µSv and its mistakes 37,5/25/50/750, tarkistus-2 5,0 cm); all agree with lesson-answers.py.
- sim.js gives $\dot{H} = 40 (1/r)^2 (1/2)^{x/6}$; `Hdot` at the experiments' initial values; the locks isolate r and x; the stated assumptions match the code.
- ICRP 103 factors ($w_\text{T}$ sum 1); STUK-A263 breakdown; radon 94, 300 and 200 Bq/m³; dose limits 20 and 1 mSv.
- Cs-137 half-value layers (NIST, narrow beam): lead 5,5 mm, concrete 3,9 cm, as the text says.
- Figures lahteet and suoja to scale; vaimennus reads 80 → 40 at 5 cm; the photo reads 4,45 CPS.
- Exactly one correct option in each choice task; all feedback, the model answers and the exit ticket are right.
- The conditions of the inverse-square law and of the half-value layer are stated where each is used.
