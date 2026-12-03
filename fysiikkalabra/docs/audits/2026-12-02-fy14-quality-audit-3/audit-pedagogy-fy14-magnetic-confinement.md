# Pedagoginen auditointi: fy14-magnetic-confinement (en), kierros 1

Yksikön hash: 0fb5ed28dd755d9a (sama alussa ja lopussa). Arvioitu pakettitekstistä: unit.md, inquiry.json ja teacher.md. En avannut kuvakaappauksia, kuvia enkä simulaatiota. Kuvien luettavuus, kuvan vastaus-paljastus ja simulaation käytettävyys jäävät siksi arvioimatta. Pakettiin ei tullut tasks.json-tiedostoa (deterministisen tarkistuksen virhe "No such file"), joten yksikön Sovella-tehtäväjoukkoa ei ole. Arvio perustuu inquiry.jsonin sovella- ja tarkista-vaiheisiin.

## Critical

Ei löytynyt.

## Major

**M1. Väite "magneettikenttä ei voi pysäyttää liikettä kenttäviivan suuntaan lainkaan" on ristiriidassa peilin kanssa.**
- Kohde: unit.md, *Common misconception*: "A magnetic field cannot stop motion *along* the field lines at all".
- Todiste: osa *Along the field* ja ennuste 2 näyttävät, että peili kääntää liikkeen kenttäviivan suuntaan (v∥ pienenee nollaan). Opiskelija, joka on juuri nähnyt hiukkasen kääntyvän, lukee, ettei se ole mahdollista.
- Korjaus: "A *uniform* field cannot stop motion along the field lines; only a field that gets stronger (a mirror) can turn it back, and not every particle."

**M2. Lauseenaloitus "The period did not depend on …" ei perustu mihinkään opiskelijan aineistoon.**
- Kohde: inquiry.json, `lang-conclusion` (sentence starters) ja kokeen 1 mittaus.
- Todiste: kokeessa 1 v on lukittu ja vain B vaihtuu. Jaksonajan riippumattomuus nopeudesta (unit.md "independent of the speed") ei siis näy missään taulukossa. Pelkän B:n vaihtelu näyttää, että T riippuu B:stä. Opiskelija ei voi täyttää aloitusta datalla.
- Korjaus: poista aloitus tai muuta se muotoon "When we doubled the field, the period …". Vaihtoehtoisesti lisää valinnainen koe, jossa vain v vaihtuu (r kasvaa, T ei), jolloin teoria saa havaintotuen.

**M3. Peilin ja ajautumisen mekanismi väitetään, ei selitetä.**
- Kohde: unit.md *Mirror* ja *Torus*.
- Todiste: "more of its motion turns into circling" ei kerro, miksi (liike-energia säilyy, mutta mikä pakottaa v⊥:n kasvamaan?). Toruksessa kerrotaan vain, että varaukset erottuvat, sähkökenttä syntyy ja plasma ajautuu ulos. Miksi ionit ja elektronit ajautuvat eri suuntiin ja miksi sähkökenttä työntää ulos, jää vaille perustetta. Simulaation E-kenttäruutu näyttää ajautumisen, mutta yksikössä ei ole sitä käyttävää tehtävää (vain howto ja opettajan lisätehtävä). Opiskelija voi toistaa ketjun (order-ring), mutta ei sen välikohtia.
- Korjaus: yksi virke kummallekin. Peilissä: kenttäviivat tihenevät, joten voimalla on komponentti taaksepäin. Toruksessa: gradienttiajautuminen ja varauksen merkki, sitten E×B-ajautuminen samaan suuntaan kummallekin merkille (opettajan ohjeessa tämä on jo). Lisäksi sim-tehtävä: "Tick Electric field: which way does the centre drift for a proton and for an electron?"

**M4. Tehtävävalikoima on kapea ja Sovella on yhden laskun varassa.**
- Kohde: sovella-vaihe: `alpha-task` (numeerinen), `find-error` (valinnainen, monivalinta).
- Todiste: yksikön ainoa pakollinen laskutehtävä käyttää vain r = mv/(|q|B), samaa kaavaa kuin työstetty esimerkki. Peilin ehtoa sin²θ ≥ B0/Bmax, jaksonaikaa tai helikaalia ei lasketa missään. Kaikki kolme Tarkista-tehtävää ovat monivalintoja, ja tason 3 päättely on vain `check-explain`. Kuvaaja- tai aineistotehtävää ei ole, vaikka kokeet tuottavat taulukkoja.
- Korjaus: lisää ensin yksi peilitehtävä (esim. "How large is the loss cone for B_max/B0 = 9? Does a 25° proton escape?"), jonka vastaus voidaan verrata kokeen taulukkoon. Lisää sitten aineistotehtävä, jossa r ja B annetaan taulukkona ja niistä päätellään suhde (r ∝ 1/B ja m/q). Tämä korvaa korkeintaan optionaalisen tehtävän, ei lisää työmäärää.

## Minor

- **m1. Ennakkopaljastus koukussa.** `hook` päättyy "Charged particles feel magnetic forces." Heti sen jälkeen `review` kysyy, miksi plasma reagoi magneettikenttiin, ja oikea vastaus on lähes sama virke. Poista koukun viimeinen virke tai muotoile se kysymykseksi.
- **m2. Ennuste 2 nojaa arvaukseen.** Kehotteessa ei sanota mitään siitä, mitä kenttä tekee kenttäviivan suuntaiselle liikkeelle (se selviää vasta teoriassa). Perusteleminen (`justify`) jää arvailuksi. Korjaus: lisää kehotteeseen yksi tosiseikka, esim. "A charge moving exactly along B feels no force." Tämä ei paljasta vastausta.
- **m3. Peilin kynnys jää kokeessa ratkaisematta.** Ehdotetut kulmat 10°, 20°, 40°, 60°, 80° ohittavat kynnyksen 30°. Mallivastaus ja palaute väittävät kynnyksen olevan 30°, mutta opiskelija ei näe sitä. Lisää 30° ehdotettuihin kulmiin ja pyydä vertaamaan kaavaan sin²30° = 1/4 = B0/Bmax.
- **m4. Ristiriitainen koko.** Työstetyssä esimerkissä "a plasma about 2 m across", alfatehtävässä "about 4 m across". ITER-lähteen pieni säde on 2,0 m, joten halkaisija on noin 4 m. Yhtenäistä (tarkista tämä tieteen arvioijalla).
- **m5. Yksikkövaihe.** "kg · (m/s) : (C · T) = m" käyttää kaksoispistettä jakomerkkinä. Käytä murtolukua LaTeXissa.
- **m6. Työmäärä.** Aikataulu on 75 min, ja viimeinen osuus (62–75 min) sisältää kolme tarkistusta, selitystehtävän, tiivistelmän ja ranskankulman. Esimerkki, alfatehtävä ja virhekäsitys 12 minuutissa on tiukka. Opettajan ohje jo siirtää osan kotitehtäväksi, hyvä. Varmista, että ranskankulma on ohjeessa merkitty valinnaiseksi.

## Hyvää

- Ennuste 1 ja 2 lukitaan ennen koetta, ja kokeet voivat kumota ne (10° ja 20° pakenevat). Kokeen muuttujat on lukittu oikein (vain B tai vain θ).
- Monivalintojen harhaluuloihin perustuvat vaihtoehdot (voima kasvaa B², "magneetti vain elektroneille", "voima nopeuttaa") ja palaute korjaavat käsitteen eikä toista vastausta.
- check-2 (elektronin voiman suunta) on oikein: ylös liikkuva positiivinen varaus ulos osoittavassa kentässä saa voiman oikealle, elektroni vasemmalle.
- Alfatehtävän arvot (5,08 cm, v = 1,30·10⁷ m/s) ja virhepalautteet (q = e, metrit) täsmäävät. Työstetty esimerkki on vaiheistettu ja sisältää järkevyystarkistuksen.
- Mallivastaukset ja kriteerit ovat havaittavia ja vastaavat kysymystä. Sim-teksti on laatikoissa howto/model/calc.

## Scores

| Dimensio | Pisteet | Perustelu |
|---|---|---|
| 2 Käsitteellinen selkeys | 3 | Ydinidea (ympyrä, helix, rengas) on selitetty ja kuvitettu, mutta peilin ja ajautumisen mekanismi on väitetty (M3), ja virheellinen sanamuoto ristiriidassa peilin kanssa (M1). |
| 3 Pedagoginen tehokkuus | 4 | Ennusta, tutki ja teoria toimivat, kokeet voivat kumota ennusteet. Heikompaa: sanaston aloitus ilman dataa (M2), ennuste 2 arvailuna (m2), tiukka aikataulu. |
| 4 Tehtävien laatu ja vaihtelu | 3 | Yksi pakollinen laskutehtävä, yksi valinnainen virheenetsintä, kolme monivalintaa; ei peili-, kuvaaja- tai aineistotehtävää (M4). |
| 5 YO-valmius | 3 | Alfatehtävä ja selitystehtävä vaativat soveltamista, mutta data/kuvaaja ja monivaiheinen päättely puuttuvat; Sovella-joukkoa ei ole pakettina. |
| 6 Kokeellinen päättely | 4 | Muuttujat kontrolloitu, mallin arvot nimetty malliarvoiksi, havainto ja päätelmä erotettu. Ohut: v:n riippumattomuutta ei tutkita (M2), kynnyskulmaa ei testata (m3). |
