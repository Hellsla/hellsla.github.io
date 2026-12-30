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
