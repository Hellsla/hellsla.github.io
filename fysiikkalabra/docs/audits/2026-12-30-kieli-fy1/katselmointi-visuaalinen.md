VERDICT: PASS

First batch: FAIL (findings below), all four fixed and confirmed in the second batch. Second and third batch: PASS. Overall verdict: PASS.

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

## Second batch

VERDICT: PASS

Range `git diff 499d09f4 HEAD -- content lessons`, pages rebuilt from HEAD.

**First-batch findings, all fixed and confirmed**
1. fy1-1 feedback now reads "ilmoitetuista luvuista" (confirmed on the page's text).
2. The fy1-1 worked example asks "Kuinka moninkertainen …" (390 px).
3. The fy1-6 criterion has the new wording (confirmed in `inquiry.json:562`; no separate capture of that row).
4. The fy1-4 prediction 2 feedback has no parentheses and wraps cleanly at 390 px.

**New text looked at** (own captures, one at a time)
- fy1-3 slide `toistettavuus`, fi, en and en-fi, at 1920x1080 and in 390 px reading mode: all four labels fit under their targets, no overlap or clipping.
- fy1-1 check-c2 options (fi, fi-easy), fy1-6 exit ticket and fy1-3 self-assessment list (past tense, fi) at 390 px.
- fy1-3 Teoria "Toistettavuus ja oikeellisuus", its "Pysähdy ja mieti" and Tiivistelmä at 390 px; opening question and learning goals at 390 and 1280 px.
- fy1-2 "Selitä ja sovella": it shows as "5. Selitystehtävä: Selitä ja sovella" (the data title "4. Selitä ja sovella" is not what the page prints) and wraps to two lines without trouble.
- Samples of "Opiskelija / Opiskelijat" task texts in fy1-2, 3, 7 and 8 at 390 px.
- The added Finnish and fi-easy text of the diff was read once as changed segments (word diff): no spelling or typing errors seen.

No new findings. Layout checks over the pages were not repeated.

## Third batch

VERDICT: PASS

Range `git diff --word-diff d1f0595d HEAD -- content` (HEAD 27d30054). Every changed Finnish, fi-easy and English sentence was read: no spelling, inflection or typography errors.

**Looked at** (own captures, 390 px unless said): fi-easy fy1-1 check-c2 options; the fy1-3 question "Mihin keskiarvo asettuu …"; the fy1-6 Teoria definition of acceleration; fy1-8 exit ticket, the Teoria question "Kuinka pitkä mitattavan ajan …" and the opened "poiketa keskiarvosta" feedback (fi and en); the past-tense lists in fy1-2 and fy1-7; both changed FY1-sovella passages; the changed fy1-8 slide at 1920x1080 and in 390 px reading mode. All wrap cleanly, with no clipping or overlap. Nothing seen on fy1-7 or en/fy1-8 (a look at the changed blocks, not a layout check).

**Optional (Minor, wording older than this batch, does not block)**
- `content/fi-easy/FY1/fy1-7/exercises/solutions.md:125`: "alumiinia on kaksi kertaa niin paljon tilavuutena" is stiff. Fix: "alumiinin tilavuus on kaksi kertaa niin suuri kuin raudan".

## Fourth batch (B 1220)

VERDICT: PASS

Range `git show --word-diff 0cab0fa468 -- content lessons`. The changed sentences in fi, fi-easy and en were read: no language or typography errors, so no change to the approved Finnish is proposed.

**Looked at** (built previews, 390 px, fi, fi-easy and en): the fy1-1-L1-11 solution (row 2), the fy1-3-L2-07 model answer (row 4), the fy1-4 conclusion question with $d$ (row 5), the fy1-5 feedback with the two points (row 6), the fy1-8 feedback with $\text{s}^2/\text{m}$ (row 7), the fy1-8 book-length task, and the fy1-1 theory paragraph (fi, fi-easy). The maths wraps cleanly, with no clipping, horizontal overflow or KaTeX error. Row 3 (figure aria-label) was read in source only.

**Optional (Minor, does not block)**
- `content/en/FY1/fy1-5/inquiry.json`, row 6 feedback, `preview/en/fy1-5.html` at 390 px: "$s$-axis" breaks after the hyphen. Possible fix: replace "the line cuts the $s$-axis at about $0.4\,\text{m}$" with "the line cuts the vertical axis at about $0.4\,\text{m}$".
