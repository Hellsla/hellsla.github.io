VERDICT: PASS
CONTENT-HASH: 19f85a8670d93559

## Blocking

## Polish
- inquiry.json:103, `simulaatio` howto — the pendulum's orange arrow is the total acceleration (with the centripetal part), so it points along the string at the lowest point, while `calc` names only the tangential acceleration — add "for the pendulum the orange arrow is the total acceleration".
- inquiry.json:464, `mittaus` text — "a weight" is the hung body here ("the weight passed the equilibrium position"), but in this chapter weight is the force G — use "bob".
- lesson.md:63, Foucault caption — "acceleration due to gravity", elsewhere "acceleration of free fall" — use one term.
- lesson.md:70, "Mass on a spring" — T = 2π√(m/k) assumes a spring much lighter than the body; this is said only in the optional open task — add it.

## Checked
- English compared with the Finnish text: the same claims, conditions, signs, units and numbers in lesson.md, inquiry.json and the exit ticket (numbers also compared by script).
- Recomputed with own formulas: k = 24.67 N/m, mean 20.04 s, g = 9.830 (9.64–10.03) m/s², astronaut 73.76 kg, graph 61.69 N/m; every listed mistake value.
- Large angles by quadrature of the exact integral: 1.002, 1.008, 1.031 and 1.073; the small-angle limit is stated with the formula.
- Circular-motion derivation, hanging spring and small-angle pendulum are correct.
- Pendulum figure: only G and S as forces, S = G_n at the extreme position, components dashed; spring and energy figures agree with the text.
- Damping: mechanical energy becomes internal energy; the clock text is right.
- Simulation run in the English preview in six settings: T, v_max and E match theory and the feedback; E_k + E_p stays at E; T comes from the integrated motion.
- Experiments 1–5 vary one parameter and lock the rest; the measured keys exist.
- Timing uncertainty 0.2 s → 0.02 s per period; half the range is called scatter only.
- Each choice has one correct option; hash the same at the start and the end.
