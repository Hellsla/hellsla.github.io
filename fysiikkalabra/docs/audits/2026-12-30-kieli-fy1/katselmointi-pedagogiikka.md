VERDICT: PASS

# FY1 language edit: delta pedagogy review

## Read
- All of `vanha-uusi.md` (fy1-1…fy1-8, example exam, Sovella, routine exercises, the shared reason_prompt, Selkeä suomi, English).
- The source around the passages that raised a question (inquiry, lesson, slides, exercises, solutions, Sovella), and `docs/EDITORIAL_QUALITY_STANDARD.md` §9.
- Not done: a line-by-line read of the whole `git diff`, and no preview pages opened. Rows waiting for the teacher were not judged.

No pair changes a number, an answer or the physics in a way that would mislead or block a learner. No option set reveals its answer through wording and no hint gives it away. "Miten päättelit vastauksesi?" fits where it was checked (fy1-2-L2-09, fy1-5-L2-09). All findings are Minor.

## Findings (all Minor; paths under `content/fi/FY1/` unless noted)

1. **fy1-1/13**, `fy1-1/inquiry.json:259`. "Laskit keskiarvon metreinä ilmoitetuista koista…": "koista" reads as "from moths".
   Replace with: "Laskit keskiarvon suoraan metreinä ilmoitetuista luvuista, mikä antaa suunnilleen puolet maailmankaikkeuden koosta."
2. **fy1-1/14**, `fy1-1/inquiry.json:271`. "Yhtäkään simulaation kokoa ei ole saatu pelkästään mittanauhalla." This now claims something stronger than VANHA, and a student can object that a human is measured with a tape.
   Replace with: "Simulaation kokoja ei voi mitata yhdellä mittanauhalla."
3. **fy1-1/21**, `fy1-1/inquiry.json:426`. "…toisen mittaajan kohdalla suoraan pään päällä, mutta toisen mittaajan…": both can be read as the same person.
   Replace with: "Keskipäivällä Aurinko on ensimmäisen mittaajan kohdalla suoraan pään päällä, mutta toisen mittaajan pystysuora tikku heittää varjon, …" (rest unchanged).
4. **fy1-2/7**, `fy1-2/inquiry.json:115`. "…hiiren pyörällä tai nuolinäppäimillä (…) tai nuolipainikkeilla": double "tai".
   Replace with: "Vieritä kuvaa vetämällä, hiiren pyörällä, nuolinäppäimillä (Shift suurentaa askelta) tai nuolipainikkeilla: …"
5. **fy1-3/13**, `fy1-3/inquiry.json:279`. "Kuinka moninkertainen satunnaisvirheellä … saatu … satunnaisvirheellä … saatuun verrattuna?" is much heavier than needed.
   Replace with: "Kuinka monta kertaa niin suuri vaihteluvälin puolikas on satunnaisvirheellä $0{,}30\,\text{s}$ kuin satunnaisvirheellä $0{,}05\,\text{s}$?"
6. **fy1-3/47**, `fy1-3/exercises/solutions.md:117`. "…on vain 250. osa tästä": the ordinal full stop looks like the end of the sentence.
   Replace with: "joten pinoa mitattaessa suhteellinen epävarmuus on vain $\frac{1}{250}$ tästä."
7. **fy1-4/39**, `fy1-4/exercises/exercises.json:509`. The question is hard to parse in one reading.
   Replace the question sentence with: "Kuinka monta kertaa niin suuri kulmakertoimen suhteellinen epävarmuus on, kun pisteet ovat lähekkäin, kuin silloin, kun ne ovat kaukana toisistaan?"
8. **fy1-4/40**, `fy1-4/exercises/exercises.json:520` and `content/fi-easy/FY1/fy1-4/exercises/exercises.json:502`. "kuorman massan vaihteluvälillä" uses fy1-3's term *vaihteluväli* (spread of results) in another sense, and it is harder than before in Selkeä suomi.
   Replace with (both): "Millä kuorman massan arvoilla lineaarinen malli pätee?"
9. **fy1-5/9**, `fy1-5/inquiry.json:174` (the same wording matches in `content/fi-easy/FY1/fy1-5/inquiry.json:174`). "Laske joka riville sekä paikka että matka jaettuna ajalla $t$" can be read as "calculate the position, and also the distance divided by time".
   Replace with: "Jaa joka rivillä sekä paikka $s$ että matka $\Delta s$ ajalla $t$."
10. **fy1-6/19**, `fy1-6/lesson.md:43`. "massan merkityksettömyys" is noun style and sounds like "the meaninglessness of mass".
    Replace with: "Tässä luvussa se, ettei massa vaikuta, on koetulos, jonka tutkit itse."
11. **fy1-7/39**, `fy1-7/exercises/solutions.md:117`. "kummallakin aineella on yhtä suuri paino": in physics *paino* reads as weight.
    Replace with: "Tavallisessa keskiarvossa kumpikin aine vaikuttaa yhtä paljon, mutta alumiinin tilavuus on kaksinkertainen raudan tilavuuteen verrattuna."
12. **fy1-8/51**, `fy1-8/exercises/solutions.md:173`. "Kokeen ei pidä väittää todistavan hypoteesia": an experiment does not claim anything.
    Replace with: "Pohdinnassa ei pidä väittää, että koe todistaa hypoteesin, ja väite ”virheitä oli vähän” pitää perustella luvuilla."
13. **fy1-8/54**, `fy1-8/exercises/solutions.md:192`. "kaikissa astioissa on joko kansi tai ei missään" is ungrammatical.
    Replace with: "Lisäksi kansi on joko kaikissa astioissa tai ei missään niistä."
14. **fy1-8/55**, `fy1-8/exercises/solutions.md:194`. "niistä verrataan alun kulmakertoimia" and "ensimmäisen $20\,\text{K}$:n aikana" (the word for the drop is missing).
    Replace with: "Käyrät piirretään samaan kuvaajaan, ja niiden alun kulmakertoimia eli laskunopeuksia verrataan yhtä suuren lämpötilan laskun $T_\text{lasku}$ ajalta, esimerkiksi ensimmäisten $20\,\text{K}$:n laskun ajalta. Epävarmuus otetaan vertailussa huomioon."
15. **sovella/3**, `sovella/solutions.md:81`. "viimeinen numero ($0{,}1\,\text{mm}$)" suggests the digit is 0.1 mm.
    Replace the start of the sentence with: "Sovelluksen näyttämät millimetrin kymmenesosat syntyvät laskennasta, kun kuvapisteet muunnetaan millimetreiksi, eivätkä ne kerro mitään mittauksen tarkkuudesta: …"

## Second batch

VERDICT: PASS

### Read
- `git diff 499d09f4 HEAD -- content lessons` (HEAD d1f0595d), as changed phrases (pure oppilas -> opiskelija swaps filtered out and checked separately; identical fi / fi-easy phrases read once), with source context where needed.
- The before/after picture of the fy1-3 slide figure.

No change misleads or blocks a learner. The 15 first-batch findings are fixed; the alternative wordings for fy1-3/47, fy1-5/9 and fy1-6/19 work, fy1-8/55 and sovella/3 need one more touch (3, 4). The past-tense inquiry criteria work as a list ticked after writing. The slide labels are parallel and clear. "Selitä ja sovella" fits. No oppilas -> opiskelija sentence became odd.

### Findings (all Minor)

1. `content/fi-easy/FY1/fy1-1/inquiry.json:489–505` (check-c2) and `:515` (check-2). "Kuinka moninkertainen … verrattuna", "-kertainen" and "satamiljardikertainen" are harder than the "kuinka monta kertaa niin suuri" used elsewhere in the Selkeä suomi chapter, including check-2's own hint and solution.
   - :489 "Kuinka moninkertainen … tarkkuudella?" -> "Kuinka monta kertaa niin suuri kohteen $\text{B}$ koko on kuin kohteen $\text{A}$ koko suuruusluokan tarkkuudella?"
   - options -> "Noin $5$ kertaa niin suuri"; "Noin $10^{5}$ eli satatuhatta kertaa niin suuri"; "Noin $10^{11}$ eli sata miljardia kertaa niin suuri"; "Noin $8/3 \approx 2{,}7$ eli lähes kolme kertaa niin suuri"
   - :515 question -> "Kuinka monta kertaa niin suuri Auringon halkaisija on kuin neutronitähden halkaisija?"
   - :531 feedback, "kuinka monta kertaa Aurinko on suurempi" -> "kuinka monta kertaa niin suuri Auringon halkaisija on"
   If the teacher approved the fi-easy options word for word, leave them and tell the teacher.
2. `content/fi/FY1/fy1-2/inquiry.json:124` and the fi-easy file, same line. "Vertaa lopuksi rivin $n = 9$ etäisyyden lukuarvoa kolmella esitystavalla: … valon kulkuaikana": a travel time is not a value of the distance.
   "Vertaa lopuksi …" sentence -> "Vertaa lopuksi, millaisilla lukuarvoilla rivin $n = 9$ etäisyys ilmoitetaan kilometreinä, AU:na ja valon kulkuaikana sekunteina."
3. `content/fi/FY1/fy1-8/exercises/solutions.md:194`. "ensimmäisen $20\,\text{K}$:n ajalta": a temperature is not a time.
   -> "esimerkiksi ensimmäisten $20\,\text{K}$:n laskun ajalta" (same formula, so no new one).
4. `content/fi/FY1/sovella/solutions.md:81`. "(tarkkuus $0{,}1\,\text{mm}$)" contradicts the rest of the sentence, which says the digit tells nothing about precision.
   "viimeinen desimaali (tarkkuus $0{,}1\,\text{mm}$)" -> "viimeinen desimaali ($0{,}1\,\text{mm}$:n numero)"
5. `content/fi/FY1/fy1-8/inquiry.json` (criteria of the planning task), optional. "Kysymys on mitattavissa" / "Kysymykseen voi vastata mittaamalla, …" is the one criterion not about what the student did.
   -> "Muotoilin kysymyksen niin, että siihen voi vastata mittaamalla, ja hypoteesistani seuraa ennuste, joka voi osoittautua vääräksi."
6. Outside this delta, for the coordinator: 18 self-assessment bullets per language under *Itsearviointi: Vastauksessani* are still in the present tense (fy1-2 `exercises/solutions.md` lines 164–166, 183–185, 245–247, 276–278; fy1-7 `exercises/solutions.md` lines 106–108, 124–126), while other lists in fy1-7 are in the past. Replacements (the rest of each bullet unchanged):
   - fy1-2: vertaan -> vertasin; saan osuudeksi -> sain osuudeksi; "totean, että väite on väärä, ja selitän" -> "totesin, että väite on väärä, ja selitin"; "lasken … ja saan" -> "laskin … ja sain"; "totean, että väite alle" -> "totesin, että väite alle"; perustelen -> perustelin (lines 185, 247); kerron -> kerroin; selitän -> selitin; muunnan -> muunsin; saan muutokseksi -> sain muutokseksi; "vertaan … ja totean" -> "vertasin … ja totesin".
   - fy1-7: sanon -> sanoin (106, 108, 124, 126); päättelen -> päättelin (107); perustelen -> perustelin (125).

Note: `content/fi/FY1/fy1-7/review/checks.txt` is in the diff and now says the lesson's reviews are stale; check that the change is intended.

## Fourth batch (B 1220)

VERDICT: PASS

### Read
`git show --word-diff 0cab0fa468 -- content lessons` (fi, fi-easy, en, fy1-2 figures.py), rows 1–8 of the approved list, and the source around rows 5, 6 and 8. No preview pages.

### Result
All eight corrections work, the approved Finnish sentences included, and the three languages say the same thing (en fy1-1 lesson.md already said "released").

- Row 5 (fy1-4): the question is clearer than before, and the model answer (k about 0.5 m/s in experiment 1, b about 61 g in experiment 2) and the first criterion answer it directly.
- Row 6 (fy1-5): followable for a student with their own line: "esimerkiksi" marks the two points as one reading, they are read from the line, and 2.5 m / 5.0 s = 0.5 m/s.
- Row 7: the unit s²/m is right, and the two fi-easy sentences are clear.
- Row 4: the fi-easy sentences are clear.
- Row 8: no "pöytä" or "table" (furniture) is left in the exercise or its solution.

### Finding (Minor, optional; fi-easy only)
`content/fi-easy/FY1/fy1-1/exercises/solutions.md:238` (row 2): "Sen paksuus on silti noin $7\cdot10^{5}$ kertaa atomin halkaisija." is heavier for an S2 reader than the "kertaa niin … kuin" form used elsewhere in Selkeä suomi.
Replace with: "Silti se on noin $7\cdot10^{5}$ kertaa niin paksu kuin atomi on leveä."
