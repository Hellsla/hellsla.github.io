VERDICT: PASS
CONTENT-HASH: aed13b1f449e045e

## Blocking
None.

## Polish
- [Minor] [fixed in aed13b1f449e045e] fi-easy `question_intro`: "kuinka nopeasti veden määrä virtaa" is wrong Finnish (an amount does not flow). Write "Tilavuusvirta kertoo, kuinka paljon vettä virtaa minuutissa."
- [Minor] [fixed in aed13b1f449e045e] fi `model`, last paragraph: the comma-chained elliptical list is hard to parse. Write "Nopeus kertoo, paljonko paikka muuttuu sekunnissa; teho, paljonko energiaa siirtyy sekunnissa; virta, paljonko varausta kulkee sekunnissa; ja liikkeen suuntainen voima, paljonko työtä se tekee metriä kohti ($\text{N} = \text{J/m}$)."
- [Minor] [fixed in aed13b1f449e045e] `questions` d, all languages: "Toisessa kuvaajassa" sounds as if a second graph is shown. fi: "Ajattele sitten toista kuvaajaa, jossa on auton paikka $x$ (m) ajan $t$ (s) funktiona." fi-easy: "Ajattele toista kuvaajaa. Siinä on auton paikka $x$ (m) ajan $t$ (s) funktiona." en: "Now think of another graph that shows …".
- [Minor] [fixed in aed13b1f449e045e] fi-easy `criteria`, last item: it switches to "kerroit … Käytit", unlike the other four. Write "d: pinta-alalla on merkitys, kun pystyakselin suure kertoo toisen suureen muutoksen. Esimerkkinä on ainakin yksi neljästä tehtävästä."
- [Minor] [fixed in aed13b1f449e045e] figure polku-tank: no "0" at the origin, unlike the four task graphs, and some empty space below the plot. Label the origin 0 and reduce the height from 330 to about 310 in `figures.py`.

## Checked
- sivu-fi-390, sivu-fi-1280, sivu-en-390, sivu-en-1280, sivu-fi-easy-390.
- malli-{fi,en,fi-easy}-{390,1280}: lower part with the calculation, explanation and self-assessment (fi-easy, en, fi).
- fy9-390, fy9-1280: the "Teemapolut" box is compact and legible.
- Figures: the four chapter-card graphs and polku-tank; its aria label (fi, en).
- Sources: three page.json, figures.py, figures.json, polku.py, the new CSS.

## Delta (1f0bb40dc5ad9f69 to aed13b1f449e045e)
- All five Polish items are fixed; no new findings.
- polku-tank (sivu-{fi,en,fi-easy}-{390,1280}): origin "0" is clear, no label collision or clipping at height 310.
- Text: question_intro and d read in those six captures; model and criteria in malli-{fi,fi-easy}-390; diff read for all.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
