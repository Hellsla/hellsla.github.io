VERDICT: PASS
CONTENT-HASH: b59961a28d747a85

## Blocking

## Polish
- content/fi/FY5/fy5-3/inquiry.json:20,94 — The hook already says the rim is faster, so Ennuste 2's option "Yhtä suuri" is ruled out before the student chooses. — Reword the question to what is felt and drop "reunalla liikutaan lujempaa": "miksi reunalla tuuli käy kasvoihin ja kaiteesta on pidettävä lujemmin kiinni, ja mihin suuntaan otteensa menettänyt lähtee?"
- assets/sims/fy5/fy5-3/sim.js:196 (with inquiry.json koe-1 intro) — When the puck stops at the boards, the Δv panel goes blank, so "katkeamisen jälkeen Δv = 0" shows only during the short flight; no experiment sends the student to the panel. — Keep v1 = v2 and Δv = 0 drawn in the stopped state, and add to the koe-1 intro: "Katso samalla paneelia Nopeuden muutos ennen ja jälkeen katkeamisen."
- lang/fi.json sims.fy5-3.nopeus — The animation control is labelled "Nopeus" in a lesson about velocity. — "Animaation tahti" (and the same name in howto).
- content/fi/FY5/fy5-3/exit-ticket.json:3-7 — Both questions are about f, T and v ∝ r; neither tests the core idea that velocity changes direction or that the object leaves along the tangent. — Replace the first: "Kappale kiertää ympyrää tasaisella vauhdilla. Miksi sen nopeus silti muuttuu?"
- content/fi/FY5/fy5-3/inquiry.json:113 — Clumsy Finnish in howto. — "... jättää kuvaan kiekon paikat ja nopeudet viimeisen kierroksen ajalta kahdentoista yhtä pitkän aikavälin välein." and "piirtää nopeuden $\overline{v}_1$, joka kiekolla oli kahdestoistaosakierrosta aiemmin, ja ..."

## Checked
- Path runs from phenomenon through predictions, experiments and theory to application; both opening questions are answered; no a_n or angular quantities.
- Both predictions come before the evidence and can be refuted; the option figures have correct geometry and each wrong option has its own repair.
- Release direction follows from the model's built-in assumption; the text calls the values model values.
- Sim run at 1280 px: release works, α = 90,0°, speed unchanged; 390 px capture readable.
- Lesson figures viewed at 390 px: legible, beside their paragraphs.
- Worked example is staged and does not recur in the checks; transfer hints and mistake values are consistent.
- Workload fits one lesson (optional items marked).
