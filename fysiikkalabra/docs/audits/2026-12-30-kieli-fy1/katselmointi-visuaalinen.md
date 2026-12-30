VERDICT: FAIL

Visual and editorial delta review of the FY1 language edit (`git diff f127a512 HEAD`), from the built preview pages.

## Findings

1. **Blocking.** `content/fi/FY1/fy1-1/inquiry.json:259` (exp-3, mistake 2 feedback; `preview/fy1-1.html`, all widths). New text has a spelling error: "metreinä ilmoitetuista koista". "koista" is not the elative plural of "koko" (that is "ko'oista"). Exact fix, which also avoids the rare form: "Laskit metreinä ilmoitettujen kokojen keskiarvon, mikä antaa suunnilleen maailmankaikkeuden koon puolikkaan. Suuruusluokilla keskikohta lasketaan eksponenttien keskiarvona."
2. **Minor.** `content/fi/FY1/fy1-1/lesson.md:353` against `:366` (worked example) and slide `fy1-1` `esim1`. The question asks "Kuinka monta kertaa niin suuri vetyatomi on kuin protoni", but the principle quotes ”kuinka moninkertainen” and the slide asks "Kuinka moninkertainen …". Fix line 353: "Kuinka moninkertainen vetyatomin halkaisija on protonin halkaisijaan verrattuna, ja kuinka monta kymmenpotenssia niiden suuruusluokkien välillä on?"
3. **Minor.** `content/fi/FY1/fy1-6/inquiry.json:562`. "Sanon, että samanmuotoisista ja samankokoisista kappaleista ilmanvastus hidastaa samalla nopeudella kevyttä …" is heavy to read aloud. Fix, matching the slide: "Sanon, että ilmanvastus hidastaa samanmuotoisista ja samankokoisista kappaleista kevyttä enemmän kuin raskasta, kun nopeus on sama, ja että höyhenellä on suuri pinta ja pieni massa, joten se putoaa ilmassa hitaammin."
4. **Minor.** `preview/fy1-4.html`, 390 px (`inquiry.json`, ennuste-2 feedback, "Kohdassa $V = 0$ …"). The opening parenthesis is left alone at the end of a line and its formula starts the next. Fix: "Kohdassa $V = 0$ massa on siis nesteen massan verran pienempi. Nesteen massa on $20\,\text{ml} \cdot 0{,}80\,\text{g/ml} = 16\,\text{g}$, joten saadaan $78{,}5\,\text{g} - 16\,\text{g}$ eli noin $61$–$63\,\text{g}$."

No other findings in the changed regions: no clipped or overlapping text, no overlong heading or button, no unrendered markdown or KaTeX error, no number separated from its unit. The two changed figure labels (fy1-1 `ladder`, fy1-2 `prefixes`) render cleanly, fit the figure and agree with the text beside them. The changed slides show no overflow.

## Looked at (own captures, device scale 1)

- fy1-1…fy1-8 at 390 and 1280 px, details, hints, solutions, steps and feedback forced open, KaTeX re-run: crops of the blocks matched to changed text. Some 1280 sheets were viewed at half size (layout only).
- Both before/after sheets; `ladder` and `prefixes` on the built pages at 390 px.
- All changed slides (8 chapters) at 1920x1080, all steps shown.
- `FY1-koe` and `FY1-sovella` changed blocks at 390 px; `FY1-rutiinit` first view at 390 px. The changed routine sentences (ratkaise, sijoitus, sn) are not on that page: read in the source diff only.
- Samples of changed text at 390 px: fi-easy fy1-1, 2, 3, 4, 6, 7; English fy1-2, 3, 8.
- The Finnish changed strings were also read in `vanha-uusi.md` (new side, changed words with context). Matching by text missed a few blocks per page (formula-split sentences, slide and figure strings); those were read in the source.
- Not judged: B rows and fy1-1 `check-c2` (waiting for the teacher), the old 390 px reading-mode errors of the slides, text alternatives (not visible). Layout check at four widths not repeated.
