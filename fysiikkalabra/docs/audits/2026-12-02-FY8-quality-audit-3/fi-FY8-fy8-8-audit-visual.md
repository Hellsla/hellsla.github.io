# Visual audit: fi FY8 fy8-8 (lesson and exercise set), round 1

Hash 048c15375d56ceaf (captures current). Quality audit, not a gate: no PASS/FAIL.

## Critical
None.

## Major
None.

## Minor

Lesson
1. `lesson.md`, "Ytimen energiatasot ja gammaspektri": "Ero on mittakaavassa." Evidence: sentence after "jokainen piikki kertoo yhden tasoparin erotuksen". The referent ("ero" between what?) is unclear and "on mittakaavassa" is odd Finnish. Fix: "Ytimen ja atomin siirtymien energiat ovat eri mittakaavassa." or "Energioiden suuruusluokka on aivan eri."
2. `lesson.md`, Esimerkki stage 6 (capture `example-390-2`): "Aallonpituus on [display block] neljä merkitsevää numeroa kuten energiassa". The display break cuts the sentence, and the tail has no subject. Fix: end the sentence with the value and write a new one: "Tulos on annettu neljällä merkitsevällä numerolla kuten energia $661{,}7\,\text{keV}$." (This stays one inline chain.)
3. `lesson.md`, "Kaava: Hajoamisyhtälöt" (capture `theory-1280-3`): the three decay formulas have name rows, the gamma formula (```latex fence) has none, and the sentence is split into four fragments around the boxes ("beeta miinus -hajoaminen", "ja gammahajoaminen"). Fix: give the gamma formula its own `kaavat` row "gammahajoaminen", or leave as is; the fragment lead-ins are acceptable.
4. Figure `shifts` (`fig-7-390`, `theory-1280-3`): the axes have no ticks or numbers, although the description says one cell is one unit; the γ label sits on the orange loop and the β labels are about 10 px at 390 px. Fix: move the γ label clear of the loop; add "1 ruutu = 1" or a small scale as a LaTeX label.
5. Figure `chart` (`fig-4-390`) and `spectrum` (`fig-2-390`, task 8-23 at 1280): tick and peak labels are small (about 9–10 px); in 8-23 the spectrum is shrunk beside the table and "1200"/"1600" are tight. The spectrum is schematic, which the description says, but not the figure itself; the y-axis is "fotonien määrä" without "kaavamainen". Fix: widen the figure in 8-23, add a short "kaavamainen" label or let the caption say it.
6. `lesson.md`, "Ydin koostuu nukleoneista": "Tietty ydinlajin nimi on nuklidi." introduces the term in passing, unbolded, and without a glossary mark; the chart text uses "nuklidikartta" earlier than the term is settled. Fix: bold **nuklidi** at its definition, or move the sentence before the isotope sentence.
7. Example stage 4: `E_\gamma = 661{,}7 \cdot 1000 \cdot 1{,}602 \cdot 10^{-19}\,\text{J}` omits the intermediate units (keV, eV), so the factors read as bare numbers. Fix: `661{,}7\,\text{keV} = 661{,}7 \cdot 1000\,\text{eV}` as the first rows.

Exercises
8. `solutions.md` fy8-8-L2-01: the last paragraph ("Se on vähän pienempi kuin toisen fotonin …") sits after a blank line, outside the Järkevyys line, and "Se" has no clear referent. Fix: join it to Järkevyys and start "Fotonin energia $1173{,}3\,\text{keV}$ on vähän pienempi …". Likewise L1-06: the closing sentence "Gammahajoamisessa ytimestä lähtee vain energiaa…" is a detached paragraph after Mallivastaus.
9. Task 8-21 (capture `open-exercises-L3-1280-4`): the table's title "Uraanisarjan jäseniä järjestyksessä" is cramped (two lines squeezed against the header row) and the table is narrow while the text column is wide. Fix: give the caption normal line height and leave as is otherwise.

## What is good (evidence, not findings)
Figures are legible, in the palette (force/velocity/acceleration colours not misused), the chart, decays, levels and shifts figures are physically consistent (β+ arrow down-right, β- up-left, α two cells diagonally; level energies to scale). Worked example reads well at 390 px (aligned rows, answer set apart). Units and decimal commas in fi are correct in the built page (captures `example-390`, `open-exercises-L2-1280-1`). The simulation is clear at 390 and 1280 px; hidden boxes sit under it. No overflow or clipped formula seen.

## Captures opened
fig-1 to fig-7 at 390; sim-390, sim-1280; example-390-1, -2; intro-1280; theory-1280-1, -3; stage-exercises-390-1; open-exercises-1280-3; open-exercises-L2-1280-1; open-exercises-L3-1280-4, -8. Not opened: contact sheets, exp-koe, ennusta, tarkista, exit, remaining L1/L2/L3 captures, theory-1280-2/4, fig-row, lab (covered by source reading and the checks). Exercise statements and solutions read from the packet source.

## Scores
Lesson: illustrations 4 · typography 4 · Finnish 4 · accessibility 4
Exercises: illustrations 4 (spectrum small in 8-23) · typography 4 · Finnish 4 · accessibility 4
