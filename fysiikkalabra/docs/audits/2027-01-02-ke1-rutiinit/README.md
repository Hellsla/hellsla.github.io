# KE1:n rutiinitehtävät: ehdotus (työjono 125.3)

Vain ehdotus: sisältöön, skripteihin, sivupohjiin, `lang/`-tiedostoihin ja työjonoon ei ole koskettu. Pohjat ovat tiedostossa `ehdotukset.md` (12 pohjaa), ja luvut laskee `laske.py`. Kaksi laimennuspohjaa on erikseen ideoina tiedostossa `ideat.md`; ne eivät kuulu ehdotukseen, koska ke1-8 ei opeta laimennuslaskua.

| # | Pohja | Taito | Luku |
|---|---|---|---|
| 1 | `ke1-r-ydin` | neutronit ja massaluku | ke1-3 |
| 2 | `ke1-r-elektronit` | ulkoelektronit, kuorien määrä | ke1-3, ke1-4 |
| 3 | `ke1-r-ionin-elektronit` | ionin elektronien lukumäärä | ke1-3 |
| 4 | `ke1-r-ionin-varaus` | tyypillinen ioni ryhmän mukaan | ke1-4 |
| 5 | `ke1-r-moolimassa` | yhdisteen moolimassa | ke1-7 |
| 6 | `ke1-r-ainemaara` | n = m/M | ke1-7 |
| 7 | `ke1-r-hiukkaset` | n = N/N_A | ke1-7 |
| 8 | `ke1-r-kidevesi` | kidevesi | ke1-7 |
| 9 | `ke1-r-massaprosentti` | massaprosentti | ke1-8 |
| 10 | `ke1-r-konsentraatio` | c = n/V | ke1-8 |
| 11 | `ke1-r-punnitus` | liuokseen tarvittava massa | ke1-8 |
| 12 | `ke1-r-rf` | Rf-arvo | ke1-6 |

## 1. Miten fysiikan rutiinitehtävät toimivat (FY2, FY4)

| Osa | Tiedosto |
|---|---|
| Pohja: muuttujat, kontekstit ja arvoalueet, vastauskaava, virhearvot, käsin lasketut testit (vähintään 4 varianttia kohti) | `rutiinit/<KURSSI>/<id>.json` |
| Tekstit: nimi, tilanne (kontekstikohtaisesti), kysymys, 7 ratkaisuvaihetta, virhepalautteet | `content/{fi,en,fi-easy}/<KURSSI>/rutiinit/<id>.json` |
| Arvonta: arvohilan kaikki yhdistelmät, kaksi laskutapaa (Fraction ja Decimal); tasapelit, monitulkintaiset luvut ja rivit, joilla virhearvo on 5 %:n sisällä vastauksesta, pudotetaan; 300 riviä varianttia kohti siemenestä; taulukkoa ei committoida | `scripts/rutiini.py`, yksiköt `rutiinit/yksikot.json` |
| Sivu `<KURSSI>-rutiinit.html`, kortti per pohja; vain hyväksytysti katselmoidut pohjat. Vihjelaatikkoa ei ole | `scripts/rutiini_sivu.py`, `scripts/build.py` |
| Luvun alla automaattinen linkkirivi rutiiniharjoituksiin (luvut listassa `LINK_LUVUT`) | `rutiini_sivu.lesson_links`, `build.py` |
| Selain arpoo rivin, muotoilee luvut ja tarkistaa (±2 % tai puoli yksikköä, `tarkka` = täsmälleen); ratkaisu aukeaa ensimmäisen yrityksen jälkeen; vain laskurit laitteelle | `templates/rutiini.js`, `virhe.js` |
| Katselmointi: tiede, pedagogiikka, ulkoasu; sormenjälki = pohja + 3 tekstiä + yksikkötaulukko + generaattorin versio | `content/fi/<KURSSI>/rutiinit/<id>/review/`, `reviews.py rutiini-status` |
| Testit | `test_rutiini.py`, `test_rutiini_selain.py`, `rutiini.py check`, `rutiini_sivu.py check`, `check_i18n.py` |
| Työskentelyohje | `.claude/commands/rutiinit.md`, `docs/rutiinit.md` |

## 2. Mitä `ke/`-sivut tarvitsevat: yhteinen muutos rakennusjärjestyksessä

**Toteutettu** PR #2295:ssä (koordinaattorin päätös: yksi yhteinen PR KE1:n puuttuville osille, pohjat mukana; kohdan 3 erät 2–3 jäivät pois). Mukana ovat myös Sovella- ja koesivujen vaatimat muutokset (PR #2294): sivut rakentuvat, kun sisältö on olemassa.

Fysiikan sivuille näkyvä muutos: rivillä *Pisteytä oma vastauksesi · enintään N p* väli ennen p-kirjainta on nyt sitova, jotta p ei jää yksin seuraavalle riville. Kemian sivuilla sama kohta sanoo *kemiallisesti oikea ratkaisutapa* (fysiikan sivuilla yhä *fysikaalisesti*). Muuten fysiikan sivut ovat ennallaan (verrattu rakennetut sivut: vain `rutiini.js`-versiotunniste, `sw.js` ja *Luvut*-sivun päiväys).

### 2.1 Generaattori (`scripts/rutiini.py`)
1. Yksiköt `l` ja `ml` generaattorin omiin yksiköihin. `yksikot.json`:iin ja `VERSION`-numeroon **ei kosketa**: ne ovat sormenjäljessä, ja kaikki fysiikan katselmoinnit vanhenisivat.
2. Kontekstikohtaiset `vakiot` (nimi, arvo, yksikkö), käytössä kaavassa, ehdoissa ja tekstin `{{…}}`-kohdissa: isotoopin Z ja A, aineen M, N_A. Nyt yhden muuttujan kaikilla arvoilla on oltava sama merkitsevien numeroiden määrä, eikä moolimassoilla ole (18,016; 58,44; 342,296). Myös muuttujaton lukutehtävä sallitaan.
3. Pyöristämätön vastaus (`sn: "tarkka-luku"`): moolimassa sekä protonien, neutronien ja elektronien lukumäärät.

Ennen seuraavaa vaihetta: fysiikan taulukot ovat tavulleen samat kuin ennen.

### 2.2 Sivu (`scripts/rutiini_sivu.py`, `templates/rutiini.js`)
1. Ratkaisuvaiheet ja kysymys kontekstikohtaisesti (nyt vain tilanne): jokaisella aineella on oma näkyvä moolimassakaavansa.
2. Tavallinen näppäimistö kymmenpotenssikentälle (pohja 7 A): nyt kentässä on `inputmode="decimal"`, jonka numeronäppäimistöllä ei voi kirjoittaa e-kirjainta (esim. 4,50e20).
3. `\ce{…}` (mhchem) sivun teksteissä ja selaimen piirtämissä kohdissa; litra pienenä l:nä (`\textsf{l}`).
4. Moolimassakaava (`aligned`) mahtumaan 360 px:n leveyteen.

### 2.3 Rakennus (`build.py`, `kemia.py`)
1. KE-kurssit rutiinisivujen silmukkaan (nyt vain `curriculum.json` ja paikalliset kurssit): sivu `site/ke/KE1-rutiinit.html`, myös en ja fi-easy, vain hyväksytysti katselmoiduista pohjista.
2. `kemia.py` tuntee sivun omakseen (`_own()` ja sivulista); laatta KE1:n moduulisivulle; kuvat kopioidaan.
3. Lukusivujen linkkirivi kuten fysiikassa: KE1:n luvut, jotka julkaistut pohjat nimeävät (`LINK_LUVUT`).
4. `ci_scope.py`: rivi `site/ke/…-rutiinit.html`-sivulle; `ci_durations.json` uusille pohjille.
5. `.claude/commands/rutiinit.md`: KE-pohjien tiedekatselmoija on `chemistry-reviewer` (raportti samaan `science.md`-tiedostoon), ohjeena `docs/chemistry-guardrails.md`.

### 2.4 Haku
Ei muutosta. Fysiikan hakemistossa rutiinisivuja ei ole erikseen, ja kemian haku sisältää vain luvut ja moduulit (B 1153).

### 2.5 Tietosuoja ja nollausavaimet
Uutta avainta ei tule: sivu tallentaa `ruukkilabra:ke1-rutiinit` samassa muodossa kuin fysiikka. Koodista luettuna:
- *Poista kaikki oppimistietoni* (`poista.js`, sääntö `^ruukkilabra:`) kattaa avaimen.
- Edistymisen siirto (`edistyminen.js`) ja koko työn tiedosto (`kaikki.js`) tunnistavat jo `ke`-moduulit; `test_kaikki.py`:ssä on `ke1-rutiinit`.
- Sivun painike *Tyhjennä rutiiniharjoitusten tiedot* poistaa sivun oman avaimen.
- Tietosuojasivun teksti kuvaa laskurit yleisesti, joten sitä ei tarvitse muuttaa.

### 2.6 Testit
1. `test_rutiini.py`: `l`/`ml`, vakiot, pyöristämätön vastaus, fysiikan taulukot ennallaan.
2. `test_rutiini_selain.py`: KE-esimerkkipohja (tarkka vastaus, monivalinta, litra, kontekstin ratkaisu, `\ce{…}`, e-muotoinen vastaus puhelimen leveydellä).
3. `test_kemia.py`: KE1-rutiinisivu syntyy vain, kun pohjia on; linkit ja laatta oikein.
4. `test_poista.py`: KE-avain poistuu.
5. `check_layout.py` KE-sivulle leveyksillä 360, 390, 768 ja 1280 ratkaisut auki.
6. `check_i18n.py` toimii jo KE-kansioille. `check_latex.py` ei lue rutiinitekstejä; KaTeX-virheet tarkistetaan selaintestissä.

## 3. Työjärjestys
1. Opettaja hyväksyy pohjien valinnan.
2. Yhteinen PR (kohta 2).
3. Pohjat kolmessa erässä, yksi PR erää kohti: (a) pohjat 5–8, (b) 9–11, (c) 1–4 ja 12. Jokaisessa käsin lasketut testit sekä kemian, pedagogiikan ja ulkoasun katselmointi.
4. Suomenkieliset tekstit opettajalle (hyväksyntä B), sen jälkeen en ja selkosuomi.

## 4. Päätetyt työtavat (koordinaattori; eivät ole opettajan tekstihyväksyntöjä)
- Moolimassan tarkistus kuten ke1-7:n tehtävässä. Huomaa: tehtävän `tolerance` on 0,005, mutta tarkistin hyväksyy aina vähintään ±2 % (`virhe.js`), joten opiskelijalle raja on ±2 % eikä koodia tarvitse muuttaa.
- Vihjelaatikkoa ei tehdä (fysiikan rutiinisivuilla sitä ei ole). Luvuista linkitetään kuten fysiikassa.
- Arvot, joilla virhearvo olisi 5 %:n sisällä vastauksesta, on rajattu pois.

## 5. Taulukkokirjaan (MAOL) verrattavat atomimassat
Opettaja vertaa nämä yhdessä aiempien kanssa:

| Alkuaine | Ehdotuksessa (g/mol) | Missä KE1:ssä nyt |
|---|---|---|
| N | 14,01 | ke1-7:n taulukko |
| Mg | 24,31 | ei vielä |
| K | 39,10 | ke1-4 (atomimassa, u) |
| Ba | 137,3 | ei vielä |

Ennen pohjia 10–11 varmistetaan myös kaliumnitraatin liukoisuus (arvoalueen yläraja 0,200 mol; katselmoijan muistitieto noin 2,7 mol/l).

## 6. Avoin kysymys opettajalle
Otetaanko kaikki 12 pohjaa vai osa?

## 7. Katselmoinnit
Ensimmäinen versio (14 pohjaa) sai kemialta ja pedagogiikalta FAILin. Korjattu, nykyinen versio sai PASSin molemmilta: `review-kemia-2.md` ja `review-pedagogiikka-2.md`. PASS koskee ehdotusta; valmiit pohjat katselmoidaan erikseen. Kaliumnitraatin liukoisuutta ei ole tarkistettu taulukosta.
