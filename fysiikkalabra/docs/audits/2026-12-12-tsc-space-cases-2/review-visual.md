# Visual review 2 (390 and 1280 px, Chromium)
No horizontal scroll (scrollWidth = viewport). No raw $ in cases. Heading hierarchy h2 in all, same size and spacing as iceye/spacex/spinlaunch/isar/varda.
## P0
- none in the three new cases.
## P1
- case-varda (existing): two red KaTeX errors "ParseError: Got group of unknown type: 'internal'" on `20\,^{\circ}\text{C}` and `100\,^{\circ}\text{C}` (the earlier degree-sign finding is NOT fixed; it shows raw source text in red). Fix: `20\,^\circ\mathrm{C}` or `20\,\text{°C}` (check the KaTeX build used by the site).
- case-rocketlab (a): plain-text units "in MJ and in kWh", and case-kuva "1 MB" is LaTeX but "MJ/kWh" are not. Fix: "Give it in $\text{MJ}$ and in $\text{kWh}$". Also Kuva "$2$ bytes", "$10^6$ bytes" ok.
- Source lines (astroscale): "The 15 m approach" plain unit. Fix: "The $15\,\text{m}$ approach". (Varda "1 kg" in (a) likewise: "$1\,\text{kg}$".)
## P2
- Rocket Lab (a) is split into two paragraphs ("Part 2: ..." starts its own <p>), while Astroscale and Kuva keep parts 1-3 in one paragraph. Make consistent (one paragraph, or all parts split).
- Rocket Lab (a): "each of the two motors gives" vs facts "together generate"; wording "gives" -> "delivers". Source-sentence "Each engine has two small motors that together generate $37\,\text{kW}$ (the source does not say ...)" is fine.
- Quotes in source lines are straight ' ' (same as existing cases); dates: "23 May 2024" body vs "2026-12-12" in source lines, same pattern as existing cases, consistent.
- "Kuva ... bands beyond visible light" fine; "6U CubeSat (units of $10\,\text{cm}$ cubes)" ok.
## Checked
case-rocketlab, case-astroscale, case-kuva at 390 px; rocketlab at 1280; computed styles of all cases; katex-error scan of whole page.
