VERDICT: PASS
CONTENT-HASH: 8c950558e4f8652d

## Blocking

## Polish
- lesson.md:346 (Berkeley cyclotron caption) — Minor, B. The text just above says that in a ring accelerator "magneettikenttää vahvistetaan, jotta radan säde … pysyy samana". The caption under the cyclotron photo says the magnet bends the particles "ympyräradalle" and the field accelerates them "joka kierroksella". In a cyclotron B stays constant, the radius grows (the path is a spiral), and the gap accelerates the particle twice per turn. A student can read the photo as an example of the B-ramping ring. Fix: "… taivuttaa hiukkaset kierre­radalle, jonka säde kasvaa vauhdin mukana; kenttä pysyy samana, ja sähkökenttä kiihdyttää niitä kahdesti kierroksella."
- lesson.md:220 (aurora caption) — Minor, C/B. "Auringosta tulevat varatut hiukkaset … kulkevat niitä pitkin napa-alueille" and "happi- ja typpiatomeihin". The auroral electrons mostly come from the magnetosphere, energised by the solar wind, and the nitrogen is mainly N₂ molecules. This is acceptable at this level. If it is edited, write "aurinkotuulen energisoimat varatut hiukkaset" and "happiatomeihin ja typpimolekyyleihin".
- lesson.md:117 (hero) — Minor. The display shows the ¹⁴C peak at about a quarter of the ¹²C peak, while the text says the ratio is 1 : 10¹². The figure is not claimed to be to scale, so nothing is wrong. Adding "ei mittakaavassa" to the aria-label would keep anyone from reading the peaks as a ratio.

## Checked
- I recomputed every number in one script and all of them agree: Ydinajatus F = 3,20·10⁻¹⁴ N, r = 5,22 cm, mg = 1,64·10⁻²⁶ N (ratio 2·10¹²); r-graph points (proton 5,22/10,44 cm, deuteron 10,44/20,87 cm; the pixel positions 230,7/175,3/64,7 match the drawn ones); example v = 3,00·10⁵ m/s, m = 3,324·10⁻²⁶ kg = 20,01 u, Ne-22 at d = 27,4 cm; mp/me = 1837; LHC 1,09·10⁻⁶ J; the four options of kertaus; virhe 4,38/6,19·10⁵ m/s and 4,57/6,46 cm; siirto 0,2252 T with the mistakes 0,159 and 0,00712; tarkistus-3 6,22 cm (mistake 12,4 cm); exit ticket 3,0·10⁵ m/s.
- Directions: force-dir (B into the page, + up, − down), circle-path (B out of the page, + clockwise, forces point to the centre), track-sign (curving down means negative) and the spectrometer selector (E up, B out, F_s up, F_m down) all agree with q v×B. The sim uses the same sign convention.
- The sim implements m dv/dt = q(E + v×B) with the Boris method, which keeps the speed exactly when E = 0 and gives the exact E×B drift. d, y and vLoppu come from the integration, not from the formula. At v ≤ 2,0 Mm/s every hit fits on the 22 cm detector. The model box states the limits: vacuum, no gravity, v < 1 % of c.
- koe-1 locks hiukkanen, B, suunta and E and varies only v. koe-2 locks v, B, suunta and E and varies only the particle, at E/B = 1,0·10⁶ m/s. Both measure keys (d, vLoppu, poikkeama, Fm15, Fs15) are in simState. Fm15 = 24,03 and 48,06 fN, which matches the model answer.
- Every choice item has exactly one correct option, and each distractor's feedback names the actual error.
- The conditions are stated where the laws are used: from rest, perpendicular, homogeneous field, v ≪ c (with the LHC caveat). The content stays inside the FY7 scope.

## Scores
- Dimension 1 (physics accuracy): 5/5. There are no errors; every number, direction and simulation result is correct.
- Dimension 6, physics consistency: 4/5. The theory, the inquiry, the sim, the summary and the exit ticket agree. The cyclotron caption sits awkwardly next to the ring-accelerator claim.
- Findings: Critical 0, Major 0, Minor 3 (cyclotron caption B; aurora caption C/B; hero peak ratio).
