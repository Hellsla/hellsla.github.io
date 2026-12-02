VERDICT: FAIL
CONTENT-HASH: a762564c544f5387

## Blocking
- inquiry.json:559 (siirto, prompt) — "vaa'at eivät toimi, koska kaikki on painotonta" gives the wrong cause. In this lesson paino is the gravitational force $G = mg$ (tarkistus-1: "paino on Kuussa pienempi"; the pendulum's restoring force is "osa painoa"). On the station that force is still about $0{,}9\,mg$. A scale reads zero because the station and everything in it are in free fall, so there is no support force. — B, Minor. Fix: "…koska asema ja kaikki sen sisällä ovat vapaassa pudotuksessa (painottomuus), eikä mikään paina vaakaa."
- inquiry.json:496 (epavarmuus, the "2 s" distractor) — the feedback opens with "Epävarmuus ei kasva, kun mitataan vähemmän jaksoja", which contradicts the correct option. That option says the period's uncertainty grows tenfold when only one period is timed. What stays the same is the timing uncertainty, not the period's. — A, Minor (internal consistency). Fix: "Ajanoton epävarmuus ei kasva, kun mitataan vähemmän jaksoja."

## Polish
- lesson.md:10 — "Tasapainoasema on kohta, jossa … jousi ei vedä eikä työnnä" holds only for a horizontal spring. The kertaus item and l. 82 ("Paino siirtää vain tasapainoasemaa") use a vertical spring, where the equilibrium is where the net force is zero. Suggest: "kohta, jossa kappaleeseen vaikuttava kokonaisvoima on nolla".
- inquiry.json:550 — "tehtävän heiluri heilahtaa tavallisesti": the virhe prompt never says the swings are small. Add "pienin heilahduksin" to the prompt.

## Checked
- All lesson and inquiry numbers recomputed independently: the koe 1–5 tables, the T/T₀ table (AGM and series), the pysähdy items, the worked example, mittaus, g ± range, virhe, siirto, tarkistus-2 and every mistake value. All agree with lesson-answers.py.
- sim.js re-implemented in Python: velocity Verlet with the measured period (half-cycle then release-side turning point). It gives T = 0,9935 s / 2,0099 s, and simState returns T, vmax and E at every experiment's initial values.
- Each experiment's locked and varied parameters isolate the variable. The slider ranges and steps reach every requested value.
- Pendulum force figure: S = Gₙ = G cos 35° and Gₜ = G sin 35° are to length. Gₜ is tangent towards equilibrium, there is no centripetal term at the extreme, and no velocity or acceleration is drawn as a force.
- Energy figure is to scale (0,10 J; 0,025 J at 5 cm). The x(t) figure has 2,5 periods with T between peaks. The kuvaaja-k data has peaks at 0, 0,40 and 0,80 s.
- The pendulum arrows in the sim: tangential −g sin α and inward lω². The spring's arrows are ∝ −x.
- The circle-projection derivation, the small-angle step and the sin α < α argument for large angles are correct.
- Uncertainty wording follows the guardrails (hand timing 0,2 s; half range called scatter).
- Exactly one correct option in every choice item. The exit ticket and model answers agree with the theory.
- Hash was the same at start and end.

## Scores
- Dimension 1 (physics correctness): 4. The model, numbers, figures and simulation are right. Two Minor wording slips remain (one wrong cause, one self-contradicting feedback).
- Dimension 6, physics (internal consistency): 4. Theory, summary, sim boxes and checks agree. Only the epavarmuus feedback and the horizontal-only equilibrium definition break it.
- Findings: siirto cause = Minor (B); epavarmuus feedback = Minor (A); tasapainoasema definition = Minor (Polish); virhe prompt = Minor (Polish).
