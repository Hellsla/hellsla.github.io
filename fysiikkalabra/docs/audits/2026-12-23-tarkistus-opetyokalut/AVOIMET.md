# Opettajan työkalut: avoimet kohdat (23.12.2026)

Raportin (`RAPORTTI.md`) kohdat, joita B 754 ei kata. Mitään näistä ei ole muutettu. Vastaukseksi riittää esimerkiksi "S1 joo, S3 joo, S4 kaikki paitsi 9, ehdotukset 2 ja 4".

## S1. Työkalujen linkin paikka

- **NYT:** Opettajalle-sivulla järjestys on otsikko, johdanto, video, pedagogiikkateksti, ”Luokkahuonetyökalut”, ”Arviointityökalu”, ohjeet. Työkalupainike on noin 1 700–1 800 px sivun ylälaidasta.
- **EHDOTUS:** järjestys otsikko, johdanto, ”Luokkahuonetyökalut”, ”Arviointityökalu”, ”Näin arvioit”, video, pedagogiikkateksti, esimerkit. Tekstit eivät muutu.
- **Perustelu:** tunnilla työkaluun pääsee ilman vieritystä.
- **Suositus:** kyllä.

## S3. Tietosuojasivun teksti

- **NYT:** `tietosuoja.md` mainitsee opettajan työkaluista vain, että *Poista kaikki oppimistietoni* säilyttää niiden tiedot.
- **EHDOTUS** (uusi osio ennen kohtaa ”Ulkopuoliset palvelut”):

> ## Opettajan työkalut
>
> Luokkahuonetyökalut, Ruukkitaulu ja arviointityökalu eivät vaadi kirjautumista eivätkä käytä analytiikkaa. Kaikki tallennus on vain tämän laitteen selaimessa. Oppitunnin rytmityksen pohjat tallentuvat, kun painat Tallenna. Ruukkitaulu tallentaa taulut, tuntirungon ja asetukset itsestään; luokkalista tallentuu vain, jos valitset ”Muista lista tällä laitteella”. Arviointityökalu tallentaa antamasi pisteet. Ruukkitaulun Kysely-kortti on poikkeus: se toimii erillisessä Ruukkikysely-palvelussa, johon kysymykset ja vastaukset lähetetään. Voit poistaa tallennetut tiedot poistamalla selaimen sivustotiedot.

> ## Teacher tools
>
> *The classroom tools, the classroom screen and the grading tool need no login and use no analytics. Everything they store stays in this device's browser. Lesson pacing templates are saved when you press Save. The classroom screen saves boards, the lesson plan and settings on its own; a class list is saved only if you tick "Remember the list on this device". The grading tool saves the points you give. The Poll card is the exception: it runs on a separate service, Ruukkikysely, to which questions and answers are sent. You can delete the stored data by clearing the browser's site data.*

  Selkosuomiversio tehdään suomenkielisen hyväksymisen jälkeen.
- **Perustelu:** nimilista ja taulut ovat luokkatietoa, joten sivun pitää kertoa niistä.
- **Suositus:** kyllä. **Tarkista ensin** Ruukkikyselyn lause: palvelun koodi ei ole tässä repositoriossa, joten en tiedä, mitä se säilyttää.

## S4. Pienet tekstit ja näkyvyys

| # | NYT | EHDOTUS | Perustelu | Suositus |
|---|---|---|---|---|
| 1 | ”1 vaihetta” (en ”1 phases”) | ”1 vaihe” (en ”1 phase”) | Kielioppivirhe. | Kyllä |
| 2 | 13. vaihetta ei lisätä, nappi näyttää aktiiviselta | 12 vaiheen kohdalla nappi harmaa, vihje ”Enintään 12 vaihetta” (en ”At most 12 phases”) | Raja selviää ilman kokeilua. | Kyllä |
| 3 | Välilehti ”Kiviruukki Classroom Screen” | ”Ruukkitaulu” | Työkalun nimi on muualla Ruukkitaulu. | Kyllä |
| 4 | ”Voit liittää luokkalistan: nimet näytetään muodossa Etunimi S.” | ”Voit liittää luokkalistan: nimistä näytetään etunimi ja sukunimen alkukirjain.” | Ei näytä lupaavan pistettä, jota tuloksessa ei ole. | Kyllä |
| 5 | EN-näkymässä piilotekstit ”Lisää kuva”, ”Tulostaulu”, ”Kehäajastin” | ”Insert image”, ”Scoreboard”, ”Timer” | Ruudunlukija ja vihjeet oikealla kielellä. | Kyllä |
| 6 | ”Tallenna” ja ”Avaa” haaleat (noin 3,1:1) | sama teksti ilman läpinäkyvyyttä | Näkyy projektorilla. | Kyllä |
| 7 | ”Koenäkymä” | ”Mittausnäkymä” (en ”Measurement view”) | ”Koe” luetaan helposti tentiksi. | Kyllä |
| 8 | Valintaruutu ”Etunimi S” | ”Lyhennä: etunimi ja sukunimen alkukirjain” (en ”Shorten: first name and initial”) | Kertoo, mitä valinta tekee. | Kyllä |
| 9 | Ajastimessa ”Aloita” / ”Tauko”, muissa ”Käynnistä” / ”Pysäytä” | Ajastimeenkin ”▶ Käynnistä” / ”⏸ Pysäytä” | Sama toiminto, sama sana. | Kyllä |
| 10 | Kortti ”5 min, 1–45 min tai oma aika, koko näyttö” | ”1–30 min valmiina tai oma aika, koko näyttö” (en ”1–30 min presets or any time, full screen”) | Valmiit ajat ovat 1, 5, 10, 15 ja 30 min. | Kyllä |
| 11 | Ruukkitaululta ei pääse takaisin sivustolle | yläpalkkiin linkki ”Työkalut” (en ”Tools”) luokkatyökalujen etusivulle, ei juurikopioon | Muihin työkaluihin pääsee yhdellä painalluksella. | Kyllä, jos yläpalkkiin mahtuu |

## Ehdotukset 1–5

| # | NYT | EHDOTUS | Perustelu | Suositus |
|---|---|---|---|---|
| 1 | Luokkalista syötetään joka työkaluun erikseen | ”Tallenna lista tälle laitteelle” (vapaaehtoinen, useita nimettyjä ryhmiä), jota Ruukkitaulu, onnenpyörä, ryhmäjako ja pisteet käyttävät; ”Poissa tänään” napauttamalla | Suurin toistuva työ poistuu. | Kyllä, omana työnään S3:n jälkeen |
| 2 | Ajastimeen ei pääse tuntikortilta; `?min=` ei välity | Ahjon tuntikortille linkki ”Ajastin 10 min” (`ajastin.html?min=10`) ja Työkalut-sivun ylös linkki työkaluihin | Yksi painallus tunnin aikana. | Kyllä, S1:n kanssa |
| 3 | Rytmitys ja tuntirunko tehdään uudelleen | Viimeisin tunti muistetaan latauksen yli; nimetyt rungot kurssia kohti; linkki, jossa vaiheet ovat osoitteessa | Valmistelu kerran. | Myöhemmin; aloita muistamisesta |
| 4 | Isossa näkymässä vahinkoa ei voi korjata poistumatta | Napit ”Uudelleen” ja ”Kumoa” isoon näkymään | Korjaus näkyy projektorilla heti. | Kyllä; pieni, korjaa myös loppuun arvotun pyörän umpikujan |
| 5 | Ajastimen numerot pienet (noin 62 px 1920-näytöllä), iso näkymä monen painalluksen takana | Yksi ”Koko näyttö” -nappi Ruukkitauluun ja Ajastimeen, numerot näytön korkuiset, selvä loppunäkymä | Aika näkyy luokan perälle ilman ääntä. | Kyllä |

**Suosittelemani järjestys:** S4 ja S1 → S3 → ehdotukset 4, 5 ja 2 → 1 → 3.
