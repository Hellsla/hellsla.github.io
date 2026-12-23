VERDICT: PASS
CONTENT-HASH: 50916d77f03ddd03

## Blocking

## Polish
- content/fi/FY3/fy3-1/inquiry.json:193 — the conclusion (johtopaatos) lands in the closed "Lisää tutkittavaa" box, though it is the step that ties both experiments together — add `"core": true`, as on exp-2.
- lessons/FY3/fy3-1/sim.js:64 — the bar scale follows the mass, so in Koe 1 the bars look identical at 10, 20 and 30 kg; only the labels, spring and arrow change — keep the bar scale fixed, or add to the Koe 1 intro (inquiry.json:120) "Vertaa lukuarvoja, sillä pylväiden asteikko muuttuu massan mukana."
- content/fi/FY3/fy3-1/inquiry.json:120 — Koe 1 is visible and says "Testaa ennuste 1", but that prediction is optional and collapsed — make pred-1 non-optional, or write "Tutki, miten paino riippuu massasta."
- content/fi/FY3/fy3-1/lesson.md:99 — a dense paragraph, and "juuri paino antaa sille kiihtyvyyden $g$" treats force as changing motion, which the slot excludes — shorten to "Kerroin on sama luku kuin putoamiskiihtyvyys (FY1). Yhteys perustellaan FY4:ssä." and start a new paragraph there.
- content/fi/FY3/fy3-1/inquiry.json:234 — unclear wording "venymää kohti tulevan luvun" — "Kerroit venymän luvulla, joka kertoo, montako senttimetriä jousi venyy newtonia kohti ($5{,}6 \cdot 1{,}6$), vaikka sillä pitää jakaa."

## Checked
- Path: retrieval, predictions, two one-variable experiments, theory, seven-stage example, checks; the opening question is answered.
- Predictions precede evidence; simulation numbers are labelled as model values.
- Option and check feedback names the specific misconception.
- Theory figures are legible at 390 px and sit sensibly at 1280 px.
- Simulation run at Kuu 1 kg, Maa 30 kg, Jupiter 30 kg: spring, arrow, pointer and bars are consistent with G.
- Locked and varied controls are clear in the experiment captures.
- Exit ticket tests proportionality and mass against weight.
- Workload fits one lesson.
