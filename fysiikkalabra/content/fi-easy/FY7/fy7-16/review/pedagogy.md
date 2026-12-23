VERDICT: PASS
CONTENT-HASH: 551414415ce340e8

## Blocking

## Polish
- content/fi-easy/FY7/fy7-16/inquiry.json (simulaatio, howto): kokeessa 1 lukemia on nyt kaksi. NYT: "Lukemissa näet kolme asiaa." -> UUSI: "Lukemissa näet seuraavat asiat (kokeessa 1 lasket prosenttiosuuden itse)."
- content/fi-easy/FY7/fy7-16/lesson.md:56: NYT: "Pohjaan ei kuitenkaan synny yhtä tavallisen käämin kierrosta. Muuttuva magneettikenttä synnyttää pohjaan monta pyörrevirtojen reittiä." -> UUSI: "Pohja ei kuitenkaan ole tavallinen käämi, jossa on selvät kierrokset. Pyörrevirrat voivat kulkea pohjassa monta reittiä."
- content/fi-easy/FY7/fy7-16/lesson.md:24: NYT: "...piirretty tummemmin. Siksi laturin ja puhelimen väli on vain muutamia millimetrejä." -> UUSI: siirrä "Siksi"-lause edellisen kappaleen loppuun.
- content/fi-easy/FY7/fy7-16/lesson.md:80: NYT: "nopeasti samalla kelan virralla" -> UUSI: "nopeasti, vaikka kelan virta on sama".
- content/fi-easy/FY7/fy7-16/inquiry.json (ennuste-kuitu): neljä ennustetta on paljon yhteen tuntiin. NYT: pakollinen -> UUSI: "optional": true.

## Checked
- Full read (earlier round) + delta f60eb315eb..HEAD: column "osuus (%)" removed from koe-1, one sentence removed from its solution, sim.js hides the share readout while R1 is locked.
- Earlier blocking finding is fixed: in Playwright at 390 px koe-1 shows no share in the readout or table, also at z = 20 mm; koe-2 shows it again; no page errors.
- Solution still follows step by step; value 19,74 % unchanged (computed in the earlier round).
- The free simulation, before an experiment's start state is set, still shows the share; accepted, not blocking.
