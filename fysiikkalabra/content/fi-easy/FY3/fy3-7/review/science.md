VERDICT: PASS
CONTENT-HASH: 1dfb1a574333e934

## Blocking

## Polish
- lesson.md:102 (heating-curve figure): the slopes are to scale (ice/water 2,0 and steam/water 2,0 drawn, 2,0 and 2,1 real), but the plateaus are not. Melting is drawn at 0,3 times the 0→100 °C warming (real value 0,80) and boiling at 1,55 times (real value 5,4). Only the aria-label says the plateaus are not to scale. The figure therefore seems to contradict lesson.md "Yleinen virhekäsitys" (melting = warming 0→80 °C) and the "yli viisi kertaa" sentence. Fix: say in the visible text that the plateau lengths are not to scale, or lengthen the boiling plateau. The simulation's own curve is to scale, so the reader is not left with a wrong picture.
- lesson.md:10: "Kaasussa hiukkaset … törmäilevät vain harvoin". Gas molecules collide very often (about 10⁹ times per second at room conditions). They are far apart and move freely between collisions. Fix: "ovat kaukana toisistaan ja liikkuvat vapaasti törmäysten välillä".
- inquiry.json check-2 solution, Järkevyys: 180 kJ would warm 0,54 kg from 20 °C, but 0,597 kg boiled away, so the starting temperature must have been about 28 °C. The check works only as an order-of-magnitude estimate. Fix: drop the assumed 20 °C or say "noin".
- sim-spec.md names the reset button "Nollaa", but sim.js uses "Alusta". This is a spec mismatch, not physics.

## Checked
- All numbers recomputed in one script with my own formulas. They agree: kertaus 20,95 s / 0,048 s; durations 1130/565/83,5/167 s, ratio 6,77; r/(c·100 K) = 5,39; c·80 K = 335 kJ ≈ s; example r = 2,34 MJ/kg, deviation 3,7 %, 133 g; virhe 66,8 kJ; siirto 188 W (mistakes 27,8 and 11 300 W); check-2 0,597 kg (mistakes 0,677 and 4,04 kg); check-3 264 J and ratio about 9,6.
- Worked example: symbolic first (Q_kuum = Q_h → r = Pt/Δm). The 3 significant figures come from 128 g, the five-minute time span counts as exact, and the loss argument gives the right direction (r too large).
- Guardrails: the wording about interactions between particles and their interaction energy is used everywhere. Molecules stay intact, and the work of expansion is a small part (pV/m ≈ 7,6 % of r). "Puhdas aine, vakiopaine" is stated in the theory, summary, contribution and goals. Freezing and condensation release energy.
- Phase diagram: the solid–liquid line has a negative slope, which is right for water. On the mountain, the boiling point is lower at lower pressure. The pressure cooker claim is right.
- Simulation: stateAt is a correct piecewise Q(T) model with the stated c, s, r values. The plateaus last sm/P and rm/P. The piston keeps the pressure at 101 kPa and its limits are stated in `model`. The sliders are locked while heating, so Q = Pt holds.
- exp-1 holds m fixed and varies P. exp-2 holds P fixed and varies m. tMelt and tBoil are in simState. Both start values can be reached with the slider steps. The exp-1 intro says honestly that the durations are model values (t = Q/P), and the pred-3 feedback says the same.
- Predictions, Etsi virhe, checks 1–2: each has exactly one correct option. Every distractor's feedback names the right mechanism.
- Exit ticket, johtopäätös and check-3 model answers agree with the theory.
- Scope: within the FY3 central content "olomuodon muutokset". No FY4 physics is used.
- Hash 1dfb1a574333e934 at the start and at the end.
