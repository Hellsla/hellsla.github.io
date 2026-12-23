VERDICT: FAIL
CONTENT-HASH: a870fabdd2784e55

## Blocking
- [Major] solutions.md s1 a, Mallivastaus. The list renders as literal "- Jotta…", "- Nopeus…" inside running text (no blank line before it). NYT: "…osoittaa ylöspäin.\n- Jotta ioni kulkisi…" -> UUSI: "…osoittaa ylöspäin.\n\n- Jotta ioni kulkisi…".
- [Major] solutions.md, eight Vastaus blocks. The page boxes the first formula, so the answer continues as a capitalised fragment. Start each with words:
  - s1 d NYT: "$B \approx …$ ja $\Delta x …$" ("Ja Δx…") -> UUSI: "Kentän on oltava $B \approx …$, ja $\Delta x …$"
  - s2 a ("Ja U…") -> "Taajuus on $f \approx 33\,\text{Hz}$ ja tehollinen arvo $U \approx 9{,}9\,\text{V}$, …"
  - s3 a ("Eli noin 14 %…") -> "Häviöteho on $P_\text{h} \approx 850\,\text{kW}$ eli …"
  - s3 b ("Eli noin 0,5 %…") -> "Häviöteho on $P_\text{h} \approx 28\,\text{kW}$ eli …"
  - s3 c ("Mikä on noin 14 %…") -> "Kaivokselle jää jännite $U_\text{k} \approx 17{,}2\,\text{kV}$, mikä …"
  - s4 a ("Eli t…") -> "Aihion lämpötila on $T \approx 1450\,\text{K}$ eli …"
  - s4 c ("Ja θ…") -> "Rajakulma on $\alpha_\text{r} \approx 80{,}4^\circ$ ja suurin tulokulma $\theta \approx 13{,}8^\circ$, …"
  - s5 b ("Joten hilassa…") -> "Hilavakio on $d \approx 1{,}67\,\mu\text{m}$, joten …"

## Polish
- [Minor] fy7-s1-implanter: the label $\overline{B}$ touches the chamber frame -> move it about 8 px inward.
- [Minor] s5 d. NYT: "Kulmina ero on vain $20{,}64^\circ$ ja $20{,}70^\circ$ eli noin $0{,}05^\circ$" -> UUSI: "Maksimit ovat kulmissa $20{,}64^\circ$ ja $20{,}70^\circ$, joten eroa on vain noin $0{,}05^\circ$".
- [Minor] s4 e. NYT: "kumpikin kääntää aallon" -> UUSI: "kumpikin kääntää aallon vaiheen".
- [Minor] s2 a. NYT: "palaa nollaan samaan suuntaan muuttuen kohdissa" -> UUSI: "on jälleen nolla ja kasvamassa kohdissa".
- [Minor] s3 a, s3 e, s5 d: a comma or full stop after a `$$` block sits inside the formula box ("9,40 Ω,") -> remove it.

## Checked
- Read in full: packet (tasks.json and solutions.md, s1–s5).
- site/FY7-sovella.html, own captures: whole page at 390 px with every Mallivastaus open (61 tiles, all viewed); 6 figures at 390 and 1280; 1280 top and reduced-scale full page (layout only, column partly cropped).
- No KaTeX errors, raw $ or page overflow.
- Not viewed: closed state, menus, read-aloud; screenshot.py not run (it reads preview/ only and builds).
- Values not recomputed (science role).

## Scores
illustrations 4 · typography 4 · Finnish 3 · accessibility 4
