VERDICT: FAIL
CONTENT-HASH: 23ca61e4623cbca8

Audit of `fy9-koe` (fi-easy) with its Sovella set, against current main. Counts: Critical 0, Major 3, Minor 5.

## Findings

### Major
1. **Hook discloses its own answer** (inherited from fi audit; present word for word in fi-easy). Target: `inquiry.json` activity `hook`. Evidence: "Eetu kirjoittaa, mitä tiedetään ja mikä laki pätee. Hän kertoo myös, miksi laki pätee. Sitten hän ratkaisee kaavan, sijoittaa arvot yksiköineen ja vertaa tulosta pyöräilijän painoon. Arvioija antaa Eetulle selvästi enemmän pisteitä." comes before "Mitä fysiikan vastauksessa pitää olla oikean luvun lisäksi? Miksi?" Fix: show only that both get 71 and the scores differ, or make the hook the scooter task of Tutki.
2. **Hook contradicts the Tutki task** (inherited from fi audit). Evidence: hook "Kumpikin saa vastaukseksi luvun $71$"; Tutki Vastaus A "71{,}04", Vastaus B "7{,}1\,\text{N}" (wrong), model: "B saa enemmän pisteitä, vaikka A:n luku on lähempänä". Fix: the same situation in both (fixes 1 and 2 together).
3. **Slope figure and text** (inherited from fi audit, not re-opened here): text defines $\Delta y$, $\Delta x$ as vertical and horizontal differences; the figure labels the legs $\Delta x$ and $\Delta t$. Confirm in the fi-easy figure and align.

### Minor
4. **Unexplained words (NOTES.md §12 rule 3), verified in the text**: "sovite" is used six times in `unit.md` ("Sovite kulkee pisteiden välistä. … Kulmakerroin luetaan sovitteelta.") and never glossed in the theory (only the key concept: "sovitteelta eli sovitetulta suoralta", a clumsy gloss). Also unglossed: "kaavaeditori", "kuvakaappaus", "Graphical Analysis", "aineisto" ("Tehtävissä on aineisto"), "virhelähde" (task s4 c), "oletus" (Tehtäväsanat "arvioi: perustellut oletukset"), "muuttuja" (table "suunnittele"). Fix: "sovite eli mittauspisteisiin sovitettu suora tai käyrä"; "aineisto eli taulukko tai kuvaaja, jonka tietoja käytät".
5. **Key concepts**: 5 (ok), 9–18 words each (ok). Rendered (`fi-easy-fy9-koe-kasitteet-390.png`): legible; the heading is hidden under the sticky bar in the capture (scroll offset). Content: "yksikkö — Kertoo, millä mitalla suure mitataan" is an odd phrase for S2 readers ("mitalla"); "kulmakerroin … sovitteelta eli sovitetulta suoralta" as above; "merkitsevä numero … epätarkimmassa lähtöarvossa" is dense. Fix: "Yksikkö kertoo, mihin verrataan, kun suure mitataan, esimerkiksi kilogramma tai sekunti."; "Se lasketaan suoralta, joka on sovitettu mittauspisteisiin."
6. **Long sentences** (script, 20+ words outside formulas): only two, both lists: "**Periaate** on vaihe 2, **Kaava** vaihe 3, … ja **Järkevyys** vaihe 7." (20) and the Tutki "Pisteytysohje" (33 words, one sentence listing six marked items). Fix: a numbered list of the six points. Otherwise sentences are short, instructions concrete ("Lue ensin kokeen ohjeet… Katso sitten…").
7. **Wording**: Tutki "Ne kerrataan Teoriatiivistelmässä" names a stage the page calls "Teoria" (CLAUDE.md "Lesson page" 5; stage name check). Fix: "Teoriassa".
8. **Inherited from fi audit**: `fy9-koe-s2` duplicates `fy9-aallot-s3` (pendulum, same data pattern) (inherited from fi audit); s2 b rubric gives no credit for a (√L, T) graph that aallot-s3 accepts (inherited from fi audit).

## Checked
Read unit.md, the whole of inquiry.json activities (hook, pred-1…6, vastaukset, checks), tasks s1–s4 text and parts, key-concept captures. Strengths: staged seven-step worked example with the Finnish step names mapped to the headings; the Tehtäväsanat table is concrete; time budget adds up (60 + 4·35 + 2·55 + 50 = 360 min; 20 + 4·15 + 2·20 = 120 p); tasks s1–s4 are authentic (hill ride, thermos, kettle) and cover math, concept, experiment; s4 asks for design and error analysis. Prose sentences short, one action per instruction. Not opened: figures at full size.

## Scores
2 Conceptual clarity 4 · 3 Pedagogical effectiveness 3 (hook discloses and contradicts) · 4 Exercise quality and variety 4 · 5 YO readiness 4 · 6 Experimental reasoning 5 · Selkeä suomi (§12) 4.
