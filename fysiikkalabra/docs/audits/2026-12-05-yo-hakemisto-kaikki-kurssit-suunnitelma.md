# YO-hakemisto kaikkiin kursseihin ja koko hakemisto FY9:ään: päivitetty suunnitelma

*Suunnittelija-istunto 2026-12-05. Vain suunnitelma: ei toteutusta, ei muutoksia sivustoon, `tyojono.md`:hen eikä `hyvaksynnat.md`:hen. Jatkaa suunnitelmaa `docs/audits/2026-12-04-yo-hakemisto-suunnitelma.md` (B 232–233), jonka päätökset 1–11 pysyvät voimassa. Opettajan toimeksianto (koordinaattorin chat 2026-12-05, sanatarkasti): "haluan siis yo-hakemistot kaikkiin kursseihin ja koko hakemiston fy9". YTL:n aineistoa ei ole kopioitu. Luvut, joiden perässä on **OLETUS**, ovat arvioita, eivät mittauksia.*

**Tila: kaikki kahdeksan kysymystä ratkaistu** (opettaja 2026-12-05, koordinaattorin välittämänä sanatarkasti): kysymykset 1–7 "ok kaikki" = suositus a (B 272); kysymys 8 "luku 2 ja 2b kaikki 17 koetta" = vaihtoehto b. B-kirjaukset tekee koordinaattori. Tekstejä H1–H11 (kohta 6) ei ole hyväksytty; ne hyväksytään PR 3:ssa (H11) ja PR 5:ssä.

## 1. Lähtötila (luettu repositoriosta 2026-12-05)

- Yhdistetty: 47.1 (#1097, tietomuoto ja `scripts/yo_index.py`), 47.2 (#1102, `yo-linkit.yml`), 47.3 (#1101, FY6-pilotti). `yo/tehtavat.json`: 220 riviä = 146 tehtävätason riviä + 74 osariviä 25 FY6-tehtävästä (67:llä FY6-pääluku, 7 kuuluu toiseen kurssiin). **Kaikki 220 ovat `luonnos`; sivulla ei näy mitään.**
- 47.4 (luvun lopun lohko, tekstit T1–T4 hyväksytty) on tekemättä: `build.py` ja `templates/` eivät lue `yo/`-tiedostoja.
- Tehtävätason kurssiehdotus on vain 43 tehtävällä 170:stä (auditin otos). Loput 127 on luokiteltava ennen kuin työ voidaan jakaa kursseille.
- Pilotin rajoitus (#1101:n kuvaus): ehdokkaat valittiin nimen ja avainsanojen perusteella, ei lukemalla jokaista tehtävää, ja toinen lukija puuttui. Pilotin kustannus (noin 2–3 k tokenia per rivi) on siksi **alaraja**, ei malli.
- Kuusi vanhinta koetta (syksy 2018 – kevät 2021, 60 tehtävää) ovat YTL:n sivuilla vain hyvän vastauksen piirteiden PDF:nä: tehtävänantoa ja tehtäväkohtaista ankkuria ei ole (`yo/kerrat.json`, `tyyppi: pdf`). Yksitoista uudempaa (110 tehtävää) ovat HTML-sivuja, joilla on tehtävä ja piirteet.

## 2. Tiedostojako ja rinnakkaisuus

| Tiedosto | Sisältö | Kuka muokkaa |
|---|---|---|
| `yo/kerrat.json` | 17 kertaa (ennallaan) | vain päivitys-PR (47.7) |
| `yo/tehtavat/FY1.json` … `FY8.json` | rivit tehtävistä, joiden **pääkurssi** on tämä kurssi (myös niiden osat, jotka sivuavat toista kurssia) | vain sen kurssin työntekijä |
| `yo/tehtavat/avoin.json` | tehtävätason rivit, joilla ei ole vielä tarkistettua pääkurssia | vain PR 2 |
| `yo/tehtavat/osa1.json` | Osa I:n kohdat 1.1–1.10 (päätös 3a, viimeisenä) | vain Osa I -PR |
| `yo/toinen/FYn.json` | toisen lukijan oma luokitus (rivin id → pääluku, luvut) | vain toinen lukija |

Rivi asuu tehtävänsä pääkurssin tiedostossa, ei päälukunsa kurssin. Näin kaksi kurssia ei koskaan muokkaa samaa tiedostoa, ja kurssien PR:t kulkevat rinnan (juuren `CLAUDE.md` sääntö 3: enintään viisi, eri kurssit). Toisen kurssin puolelle kuuluva osarivi kirjataan `luvut: []`, `kurssi: "FYn"`; sen luvun antaa yksi kokoava PR lopussa (PR 13). `yo_index.py` lukee kaikki tiedostot yhtenä listana; `id`:t eivät muutu. `yo/**` ei vanhenna yhtäkään katselmointia (ei kuulu luvun tiivisteeseen); `ci_scope.py` saa rivin: `yo/tehtavat/FYn.json` → sen kurssin lukusivut ja FY9:n hakemistosivu.

## 3. Rivimäärä ja työmäärä (**OLETUS**, pilotin suhdeluvusta 3 osariviä per tehtävä)

Tehtävät kurssille on laskettu nykyisen piirakan osuuksista 170 tehtävään; tarkka jako syntyy PR 2:ssa.

| Kurssi | Tehtäviä | Osarivejä | Lukuja | 1. lukija | 2. lukija |
|---|---|---|---|---|---|
| FY1 | 5 | 15 | 8 | 60 k | 50 k |
| FY2 | 10 | 30 | 8 | 110 k | 90 k |
| FY3 | 25 | 75 | 16 | 270 k | 220 k |
| FY4 | 27 | 80 | 16 | 290 k | 240 k |
| FY5 | 29 | 87 | 17 | 310 k | 250 k |
| FY6 | 25 (tehty luonnoksena) | 74 | 16 | 100 k (aukkojen luku) | 220 k |
| FY7 | 25 | 75 | 16 | 270 k | 220 k |
| FY8 | 27 | 80 | 16 | 290 k | 240 k |
| Osa II yhteensä | 170 | noin 520 | 113 | noin 1,7 M | noin 1,5 M |
| PR 2: pääkurssi 127 tehtävälle, kaksi lukijaa | | | | 0,4 M | 0,3 M |
| Osa I (kysymys 3) | 17 | 170 | | 0,3 M | 0,3 M |

Peruste: tehtävän ja piirteiden lukeminen tekstinä noin 6–8 k tokenia per tehtävä per lukija, plus istunnon kiinteä osa noin 60 k. **Yhteensä noin 4,5 M tokenia Sonnetilla** (ilman Osa I:tä noin 3,9 M). Jokainen kurssi-PR mittaa todelliset luvut `usage.tsv`-tapaan PR:n kuvaukseen; FY5:n mittaus korjaa loput arviot. Päätös 8b: kaikki 17 koetta menevät myös lukujen listoihin, joten säästöä ei tule. Koordinaattorin puolen luku tulosteista (kohta 5a, seitsemän koetta, kaksi aliagenttia) on arviolta 0,3–0,4 M ja korvaa suunnilleen saman verran kurssien lukijoiden työtä.

Lukujen listoihin (0–6 riviä per luku, päätös 5) mahtuu enintään 113 × 6 = 678 riviä; odotettavissa 250–400 näkyvää riviä, ja osa luvuista jää ilman lohkoa.

## 4. Kurssien järjestys

1. **FY6**: vain toinen lukija ja pilotin aukot (#1101 listaa tehtävät, joita ei luettu). Ensimmäinen näkyvä kurssi, ja sillä testataan lohko 47.4.
2. **Aalto 1 rinnan: FY5, FY4, FY8, FY7** (suurimmat YO-osuudet, 15–17 % kukin). FY6:n kanssa viisi työntekijää = säännön 3 yläraja.
3. **Aalto 2 rinnan: FY3, FY2, FY1.**
4. Kokoava PR (toista kurssia sivuavat osarivit), sitten Osa I ja piirakka.

## 5. Riippumaton toinen lukija

1. **Ensimmäinen lukija** (kurssin työntekijä): lukee jokaisen kurssin tehtävän YTL:n sivulta (ei avainsanahakua), kirjoittaa osarivit: `aihe`, `luvut`, `paaluku`, `tyyppi`. Tila `luonnos`.
2. **Kone:** `yo_index.py check --online` (kerta, numero, nimi, pisteet, ankkuri) ja uusi kopiotarkistus: `aihe` enintään 12 sanaa, ei numeroita, ei YTL:n tehtävännimeä, ei neljän peräkkäisen sanan jaksoa, joka on YTL:n sivun tekstissä.
3. **Toinen lukija:** koordinaattorin erikseen käynnistämä istunto (tuore konteksti, Sonnet), joka saa `yo_index.py blind FYn` -paketin: vain `id`, kerta, numero, osa, linkki ja kaikkien kurssien lukujen nimet. Ei näe aihetta, lukuja eikä tyyppiä. Lukee tehtävän YTL:n sivulta ja kirjoittaa oman pääluvun ja luvut tiedostoon `yo/toinen/FYn.json` samaan haaraan. Vasta sen jälkeen se lukee ensimmäisen lukijan aiherivit ja merkitsee ne, jotka ovat epätarkkoja tai liian lähellä tehtävän sanamuotoa.
4. **Vertailu:** `yo_index.py compare FYn`: sama pääluku ja aiherivi ilman huomautusta → `tarkistettu` (kenttiin toisen lukijan istunto ja päivä). Muut jäävät `luonnos`-tilaan ja listataan taulukkona (id, kaksi ehdotusta, linkki) opettajalle.
5. **Opettaja** (koordinaattorin kautta, B-kirjaus): ratkaisee erimielisyydet ja katsoo 10 %:n satunnaisotoksen per kurssi (`compare --otos`, siemen PR:n numerosta). Jos otoksesta löytyy virhe, koko kurssi palaa lukijoille.

**Julkaisuun riittää (päätös 1a):** kone PASS + kaksi riippumatonta lukijaa samaa mieltä + opettajan ratkaisu erimielisyyksiin ja otos. Yksi lukija ei riitä: pilotti näytti, että yksi lukija jättää tehtäviä lukematta. Kustannus on taulukon sarake "2. lukija", noin 45 % kokonaisuudesta.

## 5a. Seitsemän vanhinta koetta: Ylen tulosteet lähteenä (päätös 8b)

Opettaja antoi koordinaattorille Yle Abitreenien tulosteet kokeista 2018-09-28 … 2021-09-15 (seitsemän PDF:ää; kuudesta vanhimmasta YTL julkaisee vain piirteet). Tulosteet ovat vain koordinaattorin puolella: ei gitiin, PR:ään, pakettiin eikä viestiin.

1. **Ensimmäinen luku:** koordinaattorin aliagentti kirjoittaa tehtävistä 2–11 rivit omin sanoin (koe, numero, osa, aihe, tyyppi, ehdotettu pääkurssi). Rivit ovat **ensimmäisen lukijan luonnoksia**, eivät tarkistus: ne tuodaan PR 2:ssa `luonnos`-tilaan kentällä `lahde: "yle-tuloste"`. `nimi` ja `pisteet` otetaan edelleen YTL:n PDF:stä koneella (`check --online`), ei tulosteesta.
2. **Kopiotarkistus** ajetaan koordinaattorin puolella tulosteen tekstiä vasten ennen kuin rivit lähetetään (istunnot eivät pääse Ylen koesivuille: 403), ja uudelleen YTL:n PDF:ää vasten PR:ssä.
3. **Riippumaton toinen lukija:** toinen, tuore koordinaattorin aliagentti saa samat tulosteet ja vain rivien tunnisteet (koe, numero, osa) sekä lukujen nimet, ei ensimmäisen aihetta, pääkurssia eikä tyyppiä, ja kirjoittaa oman pääkurssin, pääluvun ja luvut (`yo/toinen/`-muoto). Vasta sen jälkeen se saa nähdä aiherivit ja merkitsee epätarkat. Jos sama aliagentti tai istunto, joka näki ensimmäiset rivit, tekisi toisen luvun, riippumattomuus ei säily eikä rivi saa tilaa `tarkistettu`.
4. Kurssin työntekijä ei lue näitä tehtäviä uudelleen: se antaa luvut (`luvut`, `paaluku`) aiheen ja YTL:n piirteiden perusteella, ja `compare` vertaa niitä toisen lukijan lukuihin kuten muissa kokeissa.
5. **Sivulla** kuuden PDF-kokeen rivi saa merkinnän H11 ja linkin YTL:n PDF:ään; Yleen ei linkitetä (vaihtoehtoa d ei valittu). Ohjerivi T2 ei päde näihin riveihin; merkintä H11 kertoo sen rivillä.

**Rivit (2026-12-05).** Koordinaattorin aliagentin 70 riviä (7 koetta × tehtävät 2–11, 14 merkitty epävarmoiksi) ovat tiedostossa `docs/audits/2026-12-05-yo-hakemisto-yle-rivit.jsonl` sellaisinaan, tehtävätasolla (ei osarivejä); koordinaattori ajoi kopiotarkistuksen tulosteiden tekstiä vasten. PR 2:n työntekijä lukee tiedoston ja kopioi aiheen, pääkurssin ja tyypin `yo/tehtavat/*.json`:iin ensimmäisen lukijan luonnoksina; toinen lukija on uusi koordinaattorin aliagentti, jolle annetaan vain tunnisteet. Huomioitavaa tuonnissa: (a) `nimi` eroaa hakemiston koneellisesti tarkistetusta nimestä kahdessa rivissä (2019-09-26 t4 "Mäenlasku" / hakemistossa "Mäenlaskua"; 2020-03-26 t9 "Ionin ominaisvaraus" / "Ionin ominaisvarauksen määrittäminen") ja kahdessa vain merkkien koodauksessa (2021-03-26 t4 ja t6: hakemistossa ä on hajotetussa Unicode-muodossa, vertailu vaatii NFC-normalisoinnin): hakemiston YTL:stä luettu nimi pidetään; (b) `tyyppi`-arvot ("mittaus ja datan käsittely", "laskenta+selittäminen" …) eivät ole skeeman arvoja, joten ne muunnetaan tuonnissa; (c) 2020-03-26 t2:n osatehtävät eivät näkyneet tulosteessa kokonaan; (d) pääkurssijako näissä 70:ssä: FY5 15, FY7 15, FY3 10, FY4 10, FY6 10, FY8 9, FY2 1.

## 6. FY9: koko hakemisto ja piirakka (ehdotus; mitään ei lisätä ennen opettajan hyväksyntää)

**Sivu.** Oma sivu `FY9-yo-hakemisto.html` (fi, en, fi-easy), FY9-kurssisivulla yksi laatta. Rakennus kirjoittaa kaikki rivit valmiiksi HTML:ään (toimii ilman JavaScriptiä, tulostuu, ei verkkopyyntöjä, ei tallennusta, ei seurantaa). Rivit ryhmitellään koekerroittain, uusin ensin; rivi on sama kaksirivinen linkki kuin luvun lohkossa (kerta · tehtävä; aihe; ↗), ja sen alla linkit Ruukkilabran lukuihin luvun nimellä (ei tunnuksella). Yläreunassa yksi suodatinrivi: hakukenttä (hakee aiheesta ja luvun nimestä), Kurssi, Luku (kurssin mukaan), Koekerta. 360 px:llä suodattimet omille riveilleen, kosketuskohde vähintään 44 px. Tarkistamaton tehtävä näkyy pelkkänä viitteenä (kerta, numero, linkki), kysymys 2a.

**Uudet tekstit hyväksyttäviksi** (en ja fi-easy A1:n mukaan suomen hyväksynnän jälkeen; lukujen ja kurssien nimet ovat olemassa olevia tekstejä):

| # | Paikka | fi | en | fi-easy |
|---|---|---|---|---|
| H1 | sivun otsikko ja FY9-laatta | YO-tehtävien hakemisto | Matriculation exam task index | YO-tehtävien hakemisto |
| H2 | yksi rivi otsikon alla | Fysiikan digitaaliset YO-kokeet syksystä 2018. Linkki avaa YTL:n sivun. | Digital physics matriculation exams since autumn 2018. Each link opens YTL's page (in Finnish). | Fysiikan YO-kokeet syksystä 2018 alkaen. Linkki avaa YTL:n sivun. |
| H3 | hakukentän nimi | Hae aiheesta | Search by topic | Hae aiheesta |
| H4–H6 | suodattimien nimet | Kurssi · Luku · Koekerta | Course · Chapter · Exam | Kurssi · Luku · Koekerta |
| H7 | suodattimen oletus | Kaikki | All | Kaikki |
| H8 | osumien määrä (`T.count`) | 1 tehtävä / {n} tehtävää | 1 task / {n} tasks | 1 tehtävä / {n} tehtävää |
| H9 | ei osumia | Ei osumia. | No matches. | Ei osumia. |
| H10 | tarkistamaton rivi (kysymys 2a) | Aihe tarkistamatta | Topic not yet checked | Aihetta ei ole vielä tarkistettu |
| H11 | PDF-kokeen rivi, myös lukujen lohkossa (päätös 8b) | Vain hyvän vastauksen piirteet (PDF) | Marking guidelines only (PDF) | Vain ohje hyvästä vastauksesta (PDF) |

**Piirakka (47.6).** `yo_index.py stats --piirakka` laskee osuudet tarkistetuista pääkursseista ja kirjoittaa kuvan luvut; `fy9-koe`-yksikön kuva ja sen lause (nyt 16 koetta, 160 tehtävää) vaihtuvat arvoihin 17 ja 170. Kuva ja lause ovat FY9:n sisältöä: uusi hyväksyntä PR:ssä (B 190/191 koskee nykyistä kuvaa), ja "Alustava luokittelu" poistuu vain opettajan sanalla. Tehdään vasta, kun PR 2 on tarkistettu.

## 7. Mallivastaukset, pisteytysohjeet, tekijänoikeus

- Sivulla näkyy tehtävästä vain: koekerta, tehtävän (ja Osa I:ssä kohdan) numero, oma aiherivi ja linkki. Ei YTL:n tehtävännimeä, ei pisteitä, ei tehtävänantoa, kuvaa eikä aineistoa.
- **Ei omaa mallivastausta, vastausta, vihjettä eikä tiivistelmää YTL:n tehtävään tai sen hyvän vastauksen piirteisiin**, millään kielellä. Aiherivi nimeää ilmiön ja taidon, ei ratkaisutapaa eikä tulosta. Piirteisiin vain linkki (päätös 7).
- Lukijoiden tekstiuutteet YTL:n sivuista ja PDF:istä pysyvät istunnon väliaikaiskansiossa; niitä ei viedä repositorioon, PR:ään, pakettiin eikä raporttiin. `nimi` ja `pisteet` säilyvät tiedostossa vain koneen vertailua varten (kuten 47.1).
- Oikeudellinen arvio ei muutu eilisestä (suunnitelman 2026-12-04 kohta 2: linkki ja viite **OLETUS**, opettaja päätti olla kysymättä YTL:ltä). Koko hakemisto on sama viite 170 tehtävälle yhdellä sivulla; en tee siitä oikeudellista päätelmää.

## 8. Linkkivalvonta ja julkaisuportit

`yo-linkit.yml` (viikoittain, ei estä `fysiikkalabra-ci`:tä) lukee kaikki `yo/tehtavat/*.json`-tiedostot; pyyntöjä on edelleen 17 sivua viikossa. Rakennus ei käy verkossa. Rikkinäinen linkki korjataan PR:llä (`hylatty` tai uusi osoite, `vara` kausisivu).

Kurssi-PR yhdistetään, kun: (1) `yo_index.py check` ja `test_yo_index.py` PASS CI:ssä; (2) `check --online` ja kopiotarkistus PASS PR:n päänä olevalle commitille (tulos PR:n kuvauksessa); (3) `compare`: ei avoimia erimielisyyksiä; (4) B-kirjaus `hyvaksynnat.md`:ssä (erimielisyydet ja otos); (5) `check_layout.py` PASS muuttuneille lukusivuille (CI:n laajuus); (6) luku, jota ei ole julkaistu, ei saa linkkiä; (7) vain sen kurssin omat `yo/`-tiedostot muuttuvat (juuren sääntö 4, poikkeus B 194 soveltuu). Jaetut PR:t (1, 3, 5) lisäksi: ulkoasun delta-katselmointi ja opettajan kuvahyväksyntä 360 ja 1280 px:n kuville.

## 9. PR-jako ja aikataulu

Aikataulu olettaa, että opettaja vastaa hyväksyntäpyyntöihin samana päivänä ja että CI-ajo kestää noin 30 min; päivät ovat arvioita.

| PR | Sisältö | Laji | Ennen | ETA |
|---|---|---|---|---|
| 1 | Tiedostojako (`yo/tehtavat/*.json`), `yo_index.py` monitiedosto, `blind`, `compare`, kopiotarkistus, `ci_scope.py`, testit; `yo-linkit.yml` uudet polut | jaettu, yksin | – | 6.12. |
| 2 | Pääkurssi 127 tehtävälle, kaksi lukijaa; seitsemän vanhimman kokeen rivit koordinaattorilta (kohta 5a); rivit `avoin.json` → kurssitiedostot | vain `yo/` | 1 | 7.12. |
| 3 | 47.4 luvun lopun lohko (T1–T4 ja H11 hyväksynnän jälkeen), näkyy vain tarkistetuille riveille | jaettu, yksin | 1 | 7.12. |
| 4 | FY6: toinen lukija ja aukot | kurssi | 1 | 8.12. |
| 5 | FY9:n hakemistosivu ja laatta (tekstit H1–H11 hyväksynnän jälkeen) | jaettu, yksin | 3 | 9.12. |
| 6–9 | FY5, FY4, FY8, FY7 (rinnan) | kurssi | 2 | 8.–10.12. |
| 10–12 | FY3, FY2, FY1 (rinnan) | kurssi | 6–9 | 10.–12.12. |
| 13 | Kokoava: toista kurssia sivuavien osarivien luvut | vain `yo/`, yksin | 4, 6–12 | 13.12. |
| 14 | Piirakka hakemistosta (47.6) | FY9-sisältö | 2, opettajan kuvahyväksyntä | 13.12. |
| 15 | Osa I, 170 kohtaa (kysymys 3a) | vain `yo/` | 13 | 14.–16.12. |
| 16 | 47.7: päivitysohje ja koordinaattorin muistutukset (touko- ja marraskuu) | docs | 15 | 16.12. |

Koordinaattori lisää kohdat työjonoon (kohta 47); tämä PR ei muokkaa `tyojono.md`:tä.

## 10. Päätökset 1–8 (opettaja 2026-12-05)

| # | Asia | Päätös | Hylätyt / muut |
|---|---|---|---|
| 1 | Mikä riittää julkaisuun | a) kone + riippumaton toinen lukija + opettajalle erimielisyydet ja 10 %:n otos | b) opettaja lukee jokaisen rivin · c) yksi lukija ja otos |
| 2 | Tarkistamaton tehtävä FY9:n hakemistossa | a) näkyy heti viitteenä (kerta, numero, linkki), aihe ja luku tarkistuksen jälkeen | b) vain tarkistetut rivit |
| 3 | Osa I:n monivalinnat | a) mukaan, viimeisenä vaiheena | b) heti kurssi kerrallaan · c) ei |
| 4 | Kurssien järjestys | a) FY6, sitten FY5, FY4, FY8, FY7 rinnan, sitten FY3, FY2, FY1 | b) yksi kerrallaan · c) muu |
| 5 | Lista en- ja fi-easy-sivuilla | a) kaikilla kielillä, aiherivi suomeksi | b) ei en-sivuilla · c) aiherivit myös englanniksi |
| 6 | FY9:n hakemiston paikka | a) oma sivu ja laatta | b) `fy9-koe`-yksikön osa |
| 7 | Piirakka | a) lasketaan hakemistosta, uusi kuva hyväksyttäväksi | b) jää ennalleen |
| 8 | Kuusi PDF-koetta (2018 s – 2021 k) | **b) kaikki 17 koetta myös lukujen listoissa, vanhoilla merkintä H11** (suositus oli a) | a) vain FY9:n hakemistossa · c) pois kokonaan · d) linkki Yleen |

## 11. Riskit

- Arviot (kohta 3) ovat pilotin alarajasta johdettuja; FY5:n mittaus voi nostaa niitä.
- PDF-kokeiden aiherivi päätellään pisteytysohjeesta, jolloin lähiparafraasin riski on suurin: kopiotarkistus ja toinen lukija kohdistuvat niihin ensin.
- Kevään 2019 PDF on alustava (`prel`); lopullista ei löytynyt.
- Lukujen lohko ja FY9-sivu tuovat sivustolle ensimmäiset ulkoiset linkkilistat: jos YTL siirtää tiedostot, kaikki rivit rikkoutuvat kerralla; korjaus on yksi PR (`vara`-linkit).

**Lisähavainto kysymykseen 8 (2026-12-05, opettajan kysymyksen jälkeen).** Kuusi vanhinta koetta ovat syksy 2018, kevät 2019, syksy 2019, kevät 2020, syksy 2020 ja kevät 2021. Ylen Abitreenit-sivu `https://yle.fi/abitreenit/fysiikka` listaa niistä jokaisen omana artikkelinaan ("2018 syksy: fysiikka" … "2021 kevät: fysiikka"), ja artikkelissa on linkki kokeeseen osoitteessa `https://yle.fi/plus/abitreenit/<vuosi>/<kausi>/…_FY_fi/index.html` (**TARKISTETTU** 2026-12-05: artikkelit HTTP 200 ja linkit luettu niiden lähdekoodista). Itse koesivut palauttivat tästä istunnosta 403, joten **en ole nähnyt niiden sisältöä** enkä tiedä, onko niissä tehtäväkohtainen ankkuri (**OLETUS**: aukeavat selaimella Suomesta). Mahdollinen neljäs vaihtoehto: d) vanhojen kokeiden rivi linkittää Ylen koesivulle (tehtävä) ja YTL:n PDF:ään (piirteet). Se toisi toisen linkkikohteen ja toisen valvottavan sivuston (`yo-linkit.yml`), ja Ylen sivujen pysyvyydestä ei ole tietoa.
