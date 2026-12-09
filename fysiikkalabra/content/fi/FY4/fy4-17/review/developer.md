VERDICT: DONE

Fix, round 1.

- sim.js: a run that settles (or times out) now puts a floating cube exactly at ρ_k L/ρ_n, so F_noste = G in the settled values (pine 45,0 %, ice 91,7 %, steel in mercury 57,6 %). The depth slider's label shows its value in LaTeX (`Syvyys $12\,\text{cm}$`, lang `sims.fy4-17.syvyys`).
- tests/sims/fy4-17.json: the floating-share, V_syrj and F_noste/G assertions are tightened to 0,05 % (ice in sea water 89,902). A new assertion checks the slider label.
- inquiry.json: the ice is 9,00 N. Fixed "upposi" and "elohopean pinnan alla". The hook now says "kymmeniä tuhansia tonneja", as the Miksi question does. exp-2 `min` 3, to match the conclusion's criteria. The F_p column label is `$F_\text{p}$ (N)`, and the sign convention moved to the exp-1 intro. The model box says the settling motion is illustrative.
- figures.py and lesson.md: in `ydin` the sinking body is aluminium, with F_noste/G = 37/100 to scale; "a = 0" moved clear of the G label. `esimerkki` is now the force diagram only. The new `esimerkki-tulos` (cube 64,0 % submerged, h) sits at the Tulos stage. Järkevyys uses colon divisions. Tiivistelmä adds "kun kappale on kokonaan nesteessä".
- exit-ticket.json: "nosteen".
- exercises L3-05 (json, solutions): "ympäröivän veden liike jätetään huomiotta".
- lesson-answers.py: comment 9,00 N.
