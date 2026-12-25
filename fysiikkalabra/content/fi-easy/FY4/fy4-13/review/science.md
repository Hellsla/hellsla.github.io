VERDICT: PASS
CONTENT-HASH: 32f4e88510087e50

## Blocking

## Polish
- inquiry.json:113 (sim `howto`) — "Voimakuviot ja lukemat näkyvät heti, myös ennen käynnistystä": before the start the cart is still held, and the lesson itself says T = m₂g then ("kun kärryä pidetään paikallaan"), yet the sim shows T = 3,27 N < 4,91 N at t = 0,00 s — add that they are the values after release.
- lesson.md:14, figure `tilanne` — measured on the capture, G₁ : G₂ : T ≈ 69 : 47 : 24. The cart's diagram gives a ≈ 0,35g and the weight's a ≈ 0,49g. The order of lengths is right and no scale is claimed — lengthen T₁ and T₂ to about 28 (or shorten G₂).
- inquiry.json:428, check-1, option "Kummankin kiihtyvyys on g" — "kokonaisvoima on paino miinus jännitysvoima" fits the heavier body only as a magnitude; the lighter one's net force is T − G₁ upwards — name both.
- inquiry.json:414, lesson.md:299 — "Kiihtyvyydet ovat yhtä suuret", "saman kiihtyvyyden": the two hanging bodies accelerate in opposite directions — "kiihtyvyyksien suuruus on sama", as the feedback already says.
- inquiry.json:113 — the text names the button *Alusta*, but on this page the button reads "Aloita alusta" — use the button's name.

## Checked
- Hash 32f4e88510087e50 at the start and the end.
- All numbers of the worked example, experiments, data task, transfer and checks recomputed by solving the two equations of motion as a linear system: all agree with the text and lesson-answers.py.
- Common-mistake values recomputed (1,63; 0,2446; 0,2032; 7,85; 5,61; 4,48): each matches the error its feedback names.
- Formulas, signs and conditions (light inextensible string, light frictionless fixed pulley, no friction or air resistance) are stated where used; scope is FY4.
- T₁ and T₂ are never called a third-law pair; the true reaction (cart on string) is right in theory, retrieval task and exit ticket.
- Force diagrams: forces, directions, points and names right in tilanne, atwood, pulkat and esimerkki; pulkat (T/F = 3/8) and esimerkki (12 units/N) are to scale.
- Etsi virhe figure: exactly one error, G₂ drawn on the cart.
- Every choice has exactly one correct option, and every distractor is wrong.
- sim.js: physics() implements the lesson's model in both situations; experiments lock `tapa` and `m2`, vary only `m1`, and all listed masses exist in the menus.
- Solutions: symbols first; rounding reasons sound.
