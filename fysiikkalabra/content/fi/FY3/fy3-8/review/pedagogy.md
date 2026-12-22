VERDICT: FAIL
CONTENT-HASH: 82008afbd59c8a22

## Blocking
1. content/fi/FY3/fy3-8/inquiry.json:123 — Bea's feedback says "Simulaatio ei näytä tätä epäsymmetriaa, sillä se piirtää värähtelyn symmetrisenä", but the simulation now has an asymmetric bond graph with a "keskietäisyys" line. The student is told the evidence in front of them does not exist. — Replace the sentence with: "Mikromallin hila piirtää värähtelyn symmetrisenä, mutta simulaation alin kuvaaja näyttää epäsymmetrian: lämpötilan noustessa hiukkasten keskietäisyys kasvaa."
2. lessons/FY3/fy3-8/sim.js (bond graph) with inquiry.json:140, 148 — Nothing explains how to read the new graph: what the curve, the horizontal line, the moving ball and the unlabelled grey dashed line mean. Potential energy is FY4, lesson.md never mentions the graph, and no activity asks the student to use it, so a FY3 student cannot follow it. — Add a short plain reading guide to the howto (for example: "Alin kuvaaja: pallo on toinen hiukkanen, joka värähtelee naapurinsa suhteen. Vaakaviiva näyttää, kuinka lähelle ja kauas se käy; mitä lämpimämpää, sitä ylempänä ja leveämpi viiva. Punainen katkoviiva on keskietäisyys, harmaa lepoetäisyys."). Also add one sentence to the exp-1 intro: watch how the red line moves between -30 °C and 120 °C.

## Polish
1. inquiry.json:141 — "Kuvaaja" is ambiguous beside the (T, Δl) graph. Write "Alin kuvaaja". Say that it is the same for all materials, so that borosilicate glass and aluminium sharing one curve does not mislead.
2. inquiry.json:180 — Exp-1 records "Δl (m)", while feedback and the model answer use mm. Use mm.
3. inquiry.json:385 — check-c2 repeats the Ydinajatus "Pysähdy" hole question, so it tests recall. A ring or a slit plate would test transfer.
4. inquiry.json (johtopaatos) — Four questions in one prompt are heavy on a phone. Shorten it.
5. Exp-1 computes Δl from the formula, so it cannot refute "alle kaksinkertainen" (linearity is built in). The model note says so. A measured data set would be stronger.

## Checked
- Path, predictions, locked variables, reveal order, optional extras and one-hour workload are sound. Slot goals are met.
- Option feedback repairs named misconceptions, apart from the stale sentence in Blocking 1.
- Theory figures, the hole option figures and the staged example are legible in the captures.
- The simulation fits at 390 and 1280 px, with usage and assumptions behind named boxes. The bond graph's mean distance does rise with T (sim.js).
- Checks, explain criteria and the exit ticket match their questions.
