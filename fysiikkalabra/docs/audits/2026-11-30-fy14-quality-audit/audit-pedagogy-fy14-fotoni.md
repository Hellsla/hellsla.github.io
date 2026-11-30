VERDICT: PASS
CONTENT-HASH: 45015eceb9a26a91

Auditointi (pedagogiikka, täysi katselmus), yksikkö fy14-fotoni (en). Hash tarkistettu `units.py hash`: täsmää. Huomio: pakettiin ei kuulu `sovella/tasks.json` (deterministinen tarkistus: "No such file"), joten arvioin yksikön oman Sovella-vaiheen (stage `sovella` inquiry.json:ssa) ja koko tehtäväjoukon yhdessä; itsenäistä moduulin lopun tehtäväsarjaa ei ole arvioitavana. Kyseessä on laboratorioyksikkö (150 min kahdessa 75 min:n tunnissa).

## Critical
- Ei löytynyt.

## Major
- [Major] inquiry.json `own-data` (Sovella) + unit.md "Worked example": tehtävä "Analyse your own photoelectric data" sallii vaihtoehdon "or the example table above, if your group did not do this station". Silloin oppilas analysoi täsmälleen työstetyn esimerkin taulukon, ja mallivastaus toistaa esimerkin luvut ("These are the numbers of the example table"). Itsenäistä soveltamista ei ole: vastaus on jo sivulla. Korjaus: anna varalle toinen, erillinen aineisto (eri LEDit tai muu Δy-aineisto) tai ohjaa Planck-aseman puuttuessa e/m-pisteiden sovitukseen (2U vs B²r², origon kautta), jolloin sovitus on uusi.
- [Major] inquiry.json `pred-peak` (Ennusta 4): "Where is the peak of the spectrum?" Oikea vastaus ("stays in the infrared") ei ole johdettavissa ennen todistetta: Wienin vakiota ja volframin sulamispistettä (3695 K) ei anna tehtävä, ne ovat vasta palautteessa ("a peak at 700 nm would need about 4100 K ... tungsten melts at 3695 K"). Oppilas ei voi perustella valintaansa, joten ennuste on arvaus. Korjaus: anna tehtävässä Wienin laki ja tieto, että hehkulankojen materiaali sulaa noin 3700 K:ssa, tai kysy vain suunta (lyhyempi/pidempi) ja siirrä "pysyy infrapunassa" jälkikäteiseen havaintoon.
- [Major] unit.md Worked example, "Reasonableness": "The accepted value ... lies inside (6.1 to 6.7)·10⁻³⁴ ... so the result agrees". Laskettu väli on 6,351 ± 0,246 eli 6,105–6,597, ja hyväksytty 6,626 jää sen ulkopuolelle; vasta ylöspäin pyöristetty ±0,3 vie sen sisään. Esimerkki ja check-1 opettavat, että yhteensopivuus syntyy pyöristyksestä, ja `k_max`/`k_min` ovat päätepistesuorien (keskiarvo 4,04) eivätkä sovitetun suoran (3,96) ympärillä. Korjaus: sano ääneen, että päätepistemenetelmä on karkea ja väli epäsymmetrinen, tai käytä pyöristämätöntä lukua ja toteaa, että ero on "juuri uncertaintyn rajalla".

## Minor
- [Minor] inquiry.json `em-task`, `slit-task`: molemmat valinnaisia, ja `slit-task` antaa kaavan tehtävätekstissä ("Δy = λL/d"), joten se on vain sijoitus. e/m-asemalla (kaksi asemaa, kuusi mittausriviä) ei ole oppilaan omaa sovitustehtävää, vain yhden pisteen laskenta; sovitus on vain extension-ideana teacher.md:ssä.
- [Minor] Työmäärä: tunti 2 (75 min) sisältää sovituksen, esimerkin, modernin fysiikan selityksen, raporttijärjestyksen, discussion-kirjoituksen, kolme tarkistusta, selitystehtävän, tiivistelmän ja ranskalaisen nurkan. teacher.md tunnistaa tämän ("Running out of time"), mutta sivulla ei ole merkintää siitä, mikä on ydintä.
- [Minor] Ennusteiden 1–4 palaute avautuu vasta käynnin jälkeen (`reveal` laatikkoon "Lesson 2: after visit"); tämä on perusteltu (ei paljasta ennen toimintaa), mutta oppilas pitää neljää sitoutumista auki viikkoja ilman palautetta. Ennuste 4 on `optional`, hyvä.
- [Minor] Millikan-asemalla ei ole ennustetta, tehtävää eikä tarkistusta; vain havainnointitaulukko ja Evidence-kappale.

## Vahvuudet
- Työarkki: yksiköt, Δx ja "where does it come from" -sarakkeet pakottavat epävarmuuden ajattelun; havaintotaulukot ennen mittausta.
- Ennusteet 1–3 ovat argumentoitavia ja vääriä vaihtoehtoja korjaa palaute (esim. "electrons collect energy over time" = klassinen aaltokäsitys).
- check-3 (toistettu laskenta, ±16 vs ±0,1) ja check-explain (epävarmuus vs virhe) testaavat harhakäsitystä; kriteerit havaittavia.
- Kielituki (wordbank, sentence starters) ja pariohjeet sopivat CLIL-käyttöön.

## Scores
2 Conceptual clarity: 4
3 Pedagogical effectiveness: 4
4 Exercise quality and variety: 3
5 YO examination readiness: 3
6 Experimental reasoning and data analysis: 4
10 Accessibility and phone use of tasks (pedagogy part): 4

Context: arviolta noin 75 k tokenia.
