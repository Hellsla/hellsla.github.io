# FY9:n tehtäväpankin laajennus: suunnitelma (työjono 69.0)

Tila: **opettaja on vastannut kysymyksiin (osa Päätökset alla; kirjaus B 323 tulossa koordinaattorin md-PR:ssä).** Tämä PR on vain md ja mockup-kuvat: ei sisältöä, ei sivumuutoksia, ei `scripts/`-, `templates/`- eikä `lang/`-muutoksia. Laatija: työntekijäistunto, 2026-12-08.
Lähtö: opettajan toive (B 322, koordinaattorin md-PR #1178), sanatarkasti: "haluaisin jatkossa enemmän tehtäviä, n. 1000 tehtävää tähän opintojaksolle. Haluaisin myös että tehtäviä olisi myös helpompia. Ehkä kaikki tehtävät eivät tällöin näkyisii listana. miten tämä kannattaisi toteuttaa? heatmap tyyliin?" ja vastaus "haluan nuo kaikki 1 - 5".
Luettu: juuren ja `fysiikkalabra/CLAUDE.md`, `docs/FY9_ADAPTIVE_PLAN.md`, `scripts/valmentaja.py` (`report`, `build`), `scripts/mixer.py`, `kertaus/FY9.json`, työjonon kohdat 46, 66, 67, 68, satunnaistettujen harjoitusten suunnitelma (`docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md`).

## Päätökset (opettaja 2026-12-08, koordinaattorin välittämänä)

Opettaja, sanatarkasti: "Kaikki OK muta lämpökartassa 16 riviä". Koordinaattorin tulkinta: kysymykset 1–7 ja 9 suositus A sellaisenaan; kysymys 8: **16 riviä** (ei 14). Kysymyksen 6 uudet tekstit (Harjoittele, Avaa paketti, Rutiini ja YO-tyyli, Seuraava tehtävä) hyväksytty esitetyssä muodossa, ja ohjelauseen ("Väärä vastaus ei laske tasoa …") poisto sallittu. Kirjaus **B 323** tulee koordinaattorin md-PR:ssä `docs/hyvaksynnat.md`:ään; tämä osa viittaa siihen eikä ole itse hyväksyntä (sääntö 5). Lämpökartan mockup näyttää 16 riviä (1280 ja 360 px).

| # | Ratkaisu |
|---|---|
| 1 | A: käsin tehdyt ja pohjien variantit (≈ 1 020) |
| 2 | A: taso 1 = yksi kaava tai tosiasia, alle 2 min, sivu tarkistaa |
| 3 | A: vain oma tila selaimessa |
| 4 | A: rutiinitulokset tason 1 näytöksi, enintään Kehittyy (kohdan 46 päätös 6 avataan) |
| 5 | A: viisi oikeaa ensimmäisellä yrityksellä, ei lukitusta |
| 6 | tekstit hyväksytty; ohjelauseen poisto sallittu |
| 7 | A: kohdan 46 jaetut PR:t ja FY1-pilotti ensin, 69.5a heti 69.1:n jälkeen |
| 8 | 16 riviä |
| 9 | A: staattinen kuva per variantti; 25 %:n vaatimus kaikille uusille tehtäville |

## 0. Tiivistelmä

1. **Nyt on 449 FY9-tehtävää, ja yhtään ei ole merkitty vaikeustasolla.** 306 on lyhyttä (182 valintaa, 91 lukua, 17 selitystä, 16 tulkintaa) ja 143 pitkää (33–60 min). Helpoin pää on vain konseptivalintoja (osa a).
2. **Viisi osaa ovat yksi kokonaisuus, jos ne jakavat yhden tehtäväriviin: `yksikkö` × `taito` (osaaminen) × `taso` (1 rutiini, 2 perus, 3 YO-tyyli).** Lämpökartta on valmentajan nykyisten `cells`-tilojen toinen näkymä, portaat ovat `taso`-kentän käyttöä, yksi kerrallaan on `recommend`-funktion yhden tehtävän näkymä, kirjasto on sekoittimen laajennus ja rutiinikoneet tuottavat tason 1 tehtäviä (osa b).
3. **"1 000" kannattaa laskea tehtäviksi, joita katselmointiportti on päästänyt läpi: käsin kirjoitetut tehtävät ja rutiinipohjien *variantit*, ei ilmentymiä.** Suositus: 449 nykyistä + noin 390 uutta käsin kirjoitettua (kaikki tasoja 1–2) + noin 60 pohjaa (noin 180 varianttia, yli 50 000 ilmentymää) ≈ 1 020. Token-arvio on OLETUS, ja se tarkentuu kohdan 46 pilotissa (osa c).
4. **Järjestys:** kohdan 46 jaetut PR 1–3 ja FY1-pilotti ensin; sitten yksi jaettu PR kerrallaan (tietomalli, lämpökartta, portaat ja yksi kerrallaan, kirjasto); FY9:n sisältöerät yksikkö kerrallaan vasta niiden jälkeen (osa d).
5. **Yksityisyys ei muutu:** kaikki tila vain tässä selaimessa, ei pyyntöjä, ei seurantaa; uusia avaimia ei tarvita lämpökartalle ja portaille (osa e).
6. **Yhdeksän kysymystä opettajalle**, suositus ensin (osa f ja h). Mockupit: `docs/audits/2026-12-08-fy9-tehtavapankki-mockupit/` (osa g). Uusi teksti on mockupeissa merkitty "UUSI TEKSTI".

## (a) Lähtötilanne mitattuna

Mitattu 2026-12-08 komennoilla `python scripts/valmentaja.py report` ja `python scripts/valmentaja.py build --lang fi` (indeksi `valmentaja/fy9.json`, fi). Mitään ei ole arvattu; arvioitu on vain se, mitä merkitään "proxy".

**Tehtävät yksiköittäin ja tyypeittäin** (`report`):

| tyyppi | lkm | arvioitu aika | tarkistus |
|---|---|---|---|
| valinta (`choice`) | 182 | 2 min | automaattinen |
| lukutehtävä (`numeric`) | 91 | 4 min | automaattinen |
| tulkinta (`interpret`) | 16 | 4 min | itse |
| selitys (`explain`) | 17 | 5 min | itse |
| pitkä (`long`, Sovella) | 143 | 33–60 min (89 kpl 45 min) | itse |
| **yhteensä** | **449** | | automaattinen 287, itse 162 |

Yksiköitä on 16: neljätoista aihetta (fy9-mittaaminen … fy9-moderni) 26–35 tehtävää kukin, `fy9-koe` 38 ja `fy9-harjoituskoe` 21. Jokaisessa aiheyksikössä on 10–12 valintaa, 5–7 lukutehtävää, 1–2 tulkintaa, 1–2 selitystä ja 8–16 pitkää (`fy9-magnetismi-valo` 16).

**Osaamiset.** Ensisijainen osaaminen (`comp`, pitkillä suurin paino): käsitteet 193, laskenta 187, kuvaajat 32, kokeellisuus 19, selittäminen 18, soveltaminen 0. Soveltaminen esiintyy vain pitkien tehtävien toissijaisena painona. `report`: **96 solusta (16 yksikköä × 6 osaamista) 51:ssä ei ole yhtään automaattisesti tarkistettavaa tehtävää**, vain itse arvioitavia; kokeellisuus, selittäminen ja soveltaminen ovat kaikissa yksiköissä tässä joukossa, kuvaajissa `fy9-koe`, `fy9-kokeellisuus` ja `fy9-harjoituskoe`.

**Vaikeus.** FY9-tehtävillä ei ole vaikeustasokenttää (`valmentaja/fy9.json`: kentät `id unit kind stage check comp min href part title review options points parts`). FY1–FY8:n harjoituksilla taso 1–3 on (`exercises.json`), FY9:llä ei. Proxy, jota tässä käytetään: *taso 1* = lyhyt valinta (182), *taso 2* = lyhyt luku, tulkinta tai selitys (124), *taso 3* = pitkä (143). Proxy on karkea: valinnat ovat Ennusta- ja Tarkista-vaiheiden käsitekysymyksiä, eivät "helppoja laskuja".

Ensisijainen osaaminen × proxy-taso (taso 1 / 2 / 3) kolmelle riville, loput `report`in mukaan samankaltaisia:

| yksikkö | käsitteet | laskenta | kuvaajat | kokeellisuus | selittäminen |
|---|---|---|---|---|---|
| fy9-energia | 12 / 0 / 0 | 0 / 7 / 6 | 0 / 1 / 1 | 0 / 0 / 1 | 0 / 1 / 1 |
| fy9-liike | 11 / 0 / 0 | 0 / 6 / 6 | 0 / 1 / 1 | 0 / 0 / 1 | 0 / 1 / 0 |
| fy9-magnetismi-valo | 13 / 0 / 1 | 0 / 7 / 13 | 0 / 1 / 1 | 0 / 0 / 1 | 0 / 1 / 0 |

Kaikissa 14 aiheyksikössä sama kuvio: **tason 1 tehtävät ovat käsitevalintoja, laskenta alkaa vasta tasolta 2 (4 min, usean vaiheen lasku) ja jyrkkä hyppy on pitkiin (33–60 min)**. Rutiinilaskuja (yksi kaava, arvot annettu, alle 2 min) ei ole. Tämä on se aukko, jonka opettaja tarkoittaa "helpommilla tehtävillä".

**Muu pohja.**
- `valmentaja.js` laskee jo yksikkö × osaaminen -tilat (`flCoach.cells`, tilasanat Ei vielä näyttöä · Näyttöä vähän · Harjoittele · Kehittyy · Vahva · Vahva, kertaa pian) ja `recommend` valitsee enintään kolme tehtävää kiinteällä syylistalla; sivulla on jo taulukko ja osaamiskohtaiset `details`-laatikot.
- `mixer.py` (`yo-sekoitin.html`) listaa Sovella-sarjat (`practice.load`), eli pitkät tehtävät; lyhyitä tehtäviä siinä ei ole. Suodattimet: haku, moduuli, osaaminen, osan laji; "Arvo kolme tehtävää". Lista näkyy aina kokonaan.
- FY1–FY8:n harjoituspankissa on 2 618 tehtävää (taso 1: 1 020, taso 2: 1 014, taso 3: 584; 113 lukua, `exercises.json`). Ne ovat lukusivujen sisällä eivätkä FY9:n indeksissä; tehtävien `review`-kenttä nimeää ne luvut, joita FY9-tehtävä kertaa.
- Indeksin koko: 143 kt per kieli 449 tehtävälle (noin 320 tavua per tehtävä), eli 1 000 tehtävää olisi noin 320 kt sivuun upotettuna (osa d, kirjasto).
- Kohta 46: Python generoi ilmentymätaulukon (N = 300 per variantti), selain arpoo; kolme katselmointia per pohja; pilotti FY1 viisi pohjaa; PR 1–3 jaettuja; ei vielä toteutettu.

## (b) Miten viisi osaa liittyvät yhteen

**Yksi tietomalli** (ehdotus; tarkka paikka päätetään jaetussa PR:ssä 69.1). Jokainen tehtävä ja jokainen pohjan variantti on indeksissä yksi rivi:

| kenttä | sisältö | nyt |
|---|---|---|
| `id` | `<yksikkö>#<id>`; pohjalla `<yksikkö>#r-<pohja>-<variantti>` | on |
| `unit` | yksikkö (16, kuten valmentajalla) | on |
| `comp` | taito: concept, math, graph, experiment, communication, transfer | on |
| `tier` | **1 rutiini, 2 perus, 3 YO-tyyli** | **uusi** |
| `kind`, `min`, `check` | kuten nyt | on |
| `src` | `hand` (käsin) tai `tmpl` (rutiinipohja) | uusi |

`tier` johdetaan oletuksena (valinta → 1, luku, tulkinta, selitys → 2, pitkä → 3) ja yliajetaan `kertaus/FY9.json`:n `items`-osassa siellä, missä oletus on väärä (se on jo paikka sille, mitä ei voi päätellä). Oletukset näytetään opettajalle pakettilistoissa ennen kuin ne lukitaan. Uudet käsin tehdyt tehtävät saavat oman tiedostonsa (`content/<kieli>/units/<yksikkö>/…` oman kansion alla, oma sormenjälki ja omat katselmoinnit kuten lukujen `exercises/`), jotta yksikön nykyiset PASS-katselmoinnit eivät vanhene.

**Mitä jaetaan valmentajan kanssa.** Lähes kaikki:
- *Lokirivit.* Tarkka tehtäväavain `<yksikkö>#<id>`, avain `ruukkilabra:fy9-valmentaja` ja tapahtuma `fl:attempt`. Lämpökartta ja portaat lukevat saman lokin, eikä uusia avaimia synny. Portaiden "viisi oikein" on puhdas funktio lokista (vain ensimmäinen yritys lasketaan, kuten suunnitelma 5.1).
- *Tilat.* Lämpökartan ruutu on `flCoach.cells`-tila (yksikkö × osaaminen) samoilla tilasanoilla; uutta laskentaa ei tarvita. Itsearviointi yksin ei anna Vahvaa (R-sääntö pysyy).
- *Suositus.* Yksi kerrallaan -tila kutsuu `recommend`ia ja näyttää ensimmäisen tehtävän, syy yhdellä rivillä nykyisestä kiinteästä syylistasta. Tavoite (L–E, M–C, B–A) ja luvut, joilla opiskelija on käynyt, vaikuttavat kuten nyt.
- *Tyhjennys ja siirto.* *Tyhjennä valmentajan tiedot* ja koko työn tiedosto (`kaikki.js`) kattavat kaiken, kun avain nimeää `fy9-`.

**Viisi osaa yhdessä kuvassa:**

| osa | mikä se on tietomallissa | uutta koodia |
|---|---|---|
| (1) Lämpökartta | `cells`-tilat näkymänä; ruudun napautus avaa *paketin* eli ne tehtävät, joilla `unit` ja `comp` täsmäävät, tasoittain | uusi sivu tai laatta, ruudukko; laskenta on olemassa |
| (2) Vaikeusportaat | `tier` per aihe; "viisi oikeaa ensimmäisellä yrityksellä" nostaa seuraavan tason ehdotukseksi; mitään ei lukita | portaiden näkymä; nousu laskettu lokista |
| (3) Yksi kerrallaan | `recommend`:n ensimmäinen tehtävä kortissa; Seuraava tai Ohita | tilan kuori; tehtäväkortit ovat samat kuin nyt |
| (4) Kirjasto | `mixer.py` laajennetaan lyhyisiin tehtäviin ja pohjiin; lista näkyy vasta haun tai suodattimen jälkeen, 10 kerrallaan | `mixer.py`, `invfilter.js`, indeksin lataus |
| (5) Rutiinikoneet | tason 1 laskutehtäviä `src = tmpl`; vastaus lasketaan Pythonissa ennalta, selain arpoo rivin | kohdan 46 PR 1–3, sitten FY9:n pohjat |

**Rutiinikoneiden kirjaus.** Kohdan 46 päätös 6 (b): vain laskurit per pohja (viimeiset 20), ei valmentajan lokiin. Ehdotus: rutiinilaskurit lasketaan tason 1 näytöksi lämpökartassa, mutta enintään tilaan Kehittyy (aina sama pohja tuottaa satoja samanlaisia tehtäviä, joten pelkkä toisto ei saa antaa tilaa Vahva). Tämä vaatii kohdan 46 päätöksen 6 uudelleen avaamista, joten se on kysymys 4 (osa f).

**Lämpökartan rivit.** 16 yksikköä kuten valmentajalla. `fy9-harjoituskoe` ja `fy9-koe` -rivillä tasoa 1 ei ole; ruutu avaa sen yksikön omat tehtävät.

## (c) Mitä "1 000" realistisesti tarkoittaa

Vaihtoehdot, jotka eroavat siinä, mitä lasketaan:

| laskutapa | tulos | kommentti |
|---|---|---|
| **A (suositus).** Katselmoitu käsin tehty tehtävä = 1; pohjan *variantti* = 1 (ilmentymiä ei lasketa) | 449 + ~390 + ~180 ≈ **1 020** | rehellinen: jokainen laskettu rivi on joko ihmisen katselmoima tehtävä tai kolmen katselmoinnin läpäissyt variantti |
| B. Vain käsin kirjoitetut | 449 + 551 = 1 000 | oikea mutta hidas; noin 551 × 6 k ≈ 3,3 M tokenia (OLETUS) |
| C. Ilmentymät | yli 50 000 | ei kerro opiskelijalle mitään; ei suositella luvuksi |

**Uudet käsin kirjoitetut (~390).** Kohdistus: tasolle 1–2, kolme osaamista, joissa helppo tehtävä on mielekäs (käsitteet, laskenta, kuvaajat). 14 aihetta × noin 18 tason 1 tehtävää = 252 (yksi kaava tai yksi käsite, arvot annettu, alle 2 min, automaattisesti tarkistettava) + 14 × noin 10 tason 2 tehtävää = 140 (täydentää kokeellisuutta ja selittämistä, jossa 51 solua on tyhjää) ≈ 390. Pitkien tehtävien määrä ei kasva. Ei YTL-tehtävien kopiointia: kaikki on omaa, ja YO-tyyli tarkoittaa vain muotoa (osatehtävät, perustelu), ei lainattua tehtävää.

**Rutiinipohjat (~60).** 14 aihetta × noin 4 pohjaa ≈ 56–60. Variantit: noin 3 per pohja (kohdan 46 pilotissa 12 varianttia / 5 pohjaa, eli 2–3), siis noin 180. Jokaisella variantilla noin 300 ilmentymää (päätös 13), yhteensä yli 50 000. Pohja tuottaa vain tason 1 tehtäviä (yksi kaava, yksi muunnos). Katselmointiportti ei muutu: kolme katselmointia per pohja (päätös 11), käsin lasketut `testit`, determinismi ja virheiden erottuvuus kuten kohdan 46 osassa 4.

**Token-arvio. Kaikki luvut ovat OLETUS**, kunnes kohdan 46 pilotti (PR 7) mittaa oikean kustannuksen:

| erä | oletus per yksikkö | määrä | yhteensä |
|---|---|---|---|
| Käsin kirjoitettu tehtävä, tarkka vastaus, ratkaisu, fi + en + fi-easy | 3 k kirjoitus ja käännös + 3 k katselmointi erissä (OLETUS) = 6 k | 390 | ≈ 2,3 M |
| Rutiinipohja: JSON, kolme kieltä, käsin testit, kolme katselmointia erissä | ≈ 45 k (OLETUS; generaattori ja `/rutiinit` valmiina) | 60 | ≈ 2,7 M |
| Jaetut PR:t (tietomalli, lämpökartta, portaat, kirjasto) | 150–250 k per PR (OLETUS) | 4–5 | ≈ 1 M |
| **Yhteensä** | | | **≈ 6 M tokenia (OLETUS)** |

Sonnet-orkestroinnilla (työjono 0a) ja pienissä erissä (yksi yksikkö tai kaksi kerrallaan, `.claude/commands/lesson.md`:n budjetit); Opus tai Fable vain opettajan sanalla. Arvio päivitetään, kun ensimmäinen sisältöerä on mitattu. Jos mittaus ylittää OLETUKSEN yli 50 %, koordinaattori pysäyttää ja kysyy opettajalta.

**Mitä "helpompi" tarkoittaa tässä.** Tason 1 tehtävä: yksi kaava tai yksi tosiasia, arvot annettu SI-yksiköin tai yksi muunnos, alle 2 minuuttia, tarkistaa sivu (ei itsearviointia), jokaisella tehtävällä silti täysi mallivastaus (sääntö 7: seitsemän vaihetta, lyhennettynä vain jos yksi kaava). Vaikeus nousee portaissa, ei yksittäisessä tehtävässä.

## (d) PR-jako ja järjestys

Sääntö 3: jaetut muutokset yksin ja ensin; yhden kurssin työ peräkkäin. Jokainen PR on luonnos-PR heti ja saa oman jonokohtansa alakohdan.

| # | PR | Jaettu? | Teksti | Riippuu |
|---|---|---|---|---|
| **46.1–46.3** | Kohdan 46 jaetut PR 1–3: generaattori, selain ja sivu, katselmointiportti | **kyllä** | T1–T7 | – (jo hyväksytty) |
| **46.4–46.7** | FY1-pilotti (viisi pohjaa) ja mittaus | ei | T8–T9 | 46.1–46.3 |
| **69.1** | Tietomalli: `tier` ja `src` indeksiin, `kertaus/FY9.json` `items`-yliajot, `valmentaja.py check` ja `report` tasoittain (tämän dokumentin osan a taulukko generoituna), uusi pankkikansio ja sen `reviews.py`-sormenjälki | **kyllä** (`scripts/`) | ei | 46.1 |
| **69.2** | Lämpökartta (1): `valmentaja.js`-näkymä ja sivu tai laatta, pakettilista, `test_valmentaja_coach.py` -tapaukset, `check_layout.py` 360 px | **kyllä** (`templates/`, `lang/`) | T-lämpö | 69.1 |
| **69.3** | Portaat (2) ja yksi kerrallaan (3): nousu lokista, tilan kuori, 360 px ja kosketuskoot | **kyllä** | T-portaat, T-yksi | 69.2 |
| **69.4** | Kirjasto (4): `mixer.py` lyhyille tehtäville ja pohjille, lista vasta haun jälkeen, 10 kerrallaan, indeksin lataus kevyenä (yksikkökohtaiset osat, ei yhtä 320 kt:n lohkoa) | **kyllä** (`scripts/`, `templates/`) | T-kirjasto | 69.1 |
| **69.5a–g** | FY9:n sisältöerät: tason 1–2 käsin tehdyt tehtävät, kaksi yksikköä per PR (≈ 55 tehtävää), fi + en + fi-easy, `/exercises`-tyyliset katselmoinnit | ei (vain yksiköiden omat tiedostot) | ei uutta käyttöliittymätekstiä | 69.1 |
| **69.6a–e** | FY9:n rutiinipohjat (5. osa), 14 aihetta, kolme aihetta per PR | ei | pohjien tehtävätekstit (kuten 46.4) | 46.4–46.7 mitattu |

Yhdistämisjärjestys: 46.1–46.3 → 69.1 → 69.2 → 69.3 → 69.4, jokainen yksin; sisältöerät 69.5 ja 69.6 sen jälkeen (B 194 -poikkeus: vain yksiköiden omat tiedostot saa yhdistää mainin takana, kun CI on vihreä). Jokaisen yhdistyksen jälkeen katsotaan `main`in ajo (sääntö 6). Jokaisen näkyvän muutoksen kuvat 1280 ja 360 px opettajalle ennen yhdistämistä.

**Vaihtoehto nopeampaan.** Koska 69.5-erät eivät tarvitse lämpökarttaa, ne voivat alkaa 69.1:n jälkeen samanaikaisesti 69.2–69.4:n kanssa, jos ne koskevat vain yksiköiden omia tiedostoja (sääntö 3: eri kurssit saavat kulkea rinnakkain; jaetut muutokset eivät). Suositus: tee 69.5a pilottina heti 69.1:n jälkeen, jotta lämpökartalla on oikeita tason 1 tehtäviä, kun 69.2 valmistuu.

## (e) Yksityisyys

- **Vain selain.** Tila on lokissa `ruukkilabra:fy9-valmentaja` ja kohdan 46 laskureissa; kaikki on tällä laitteella, mitään ei lähetetä, ei seurantaa, ei tilejä, ei lomakkeita jotka keräävät oppilaan tietoja (`CLAUDE.md` "Never").
- **Ei uusia avaimia lämpökartalle ja portaille.** Ne ovat funktioita olemassa olevasta lokista. Kirjaston haku ja suodattimet ovat tilaton tila: haun sana ei tallennu. Pohjan arvonta ei tallenna ilmentymää, vain laskurin.
- **Tyhjennys ja siirto.** *Tyhjennä valmentajan tiedot* poistaa kaiken, mitä 69 lisää; koko työn tiedosto kantaa avaimet (`fy9-`-nimeämisellä).
- **Ei yhteisiä taulukoita.** Opettajalle ei tule luokkakohtaista näkymää, koska mitään ei lähde selaimesta. Jos opettaja haluaa sellaisen, se on eri työ ja vaatisi uuden päätöksen (kysymys 3).
- **Ei YTL-tehtävien kopiointia, ei oikeita henkilöitä kuvissa.** Kaikki tehtävät ja kontekstit omia.
- **Saavutettavuus.** Lämpökartan väri ei ole ainoa tieto (merkki ja ruudun nimi); ruudut 44 px tai suuremmat; jokainen toiminto näppäimistöllä; lista vasta haun jälkeen tarkoittaa, että haun kenttä ja "Näytä kaikki 10 kerrallaan" -polku ovat aina saatavilla ruudunlukijalle.

## (f) Kysymykset opettajalle (suositus ensin)

1. **Mitä "1 000" laskee?** A (suositus): katselmoidut käsin kirjoitetut tehtävät ja rutiinipohjien variantit (≈ 1 020, noin 6,6 M tokenia OLETUS kuvavaatimus mukaan lukien, ks. osa h). B: vain käsin kirjoitetut (551 uutta, noin 3,3 M, hitaampi, ei tuo rutiinikoneita). C: ilmentymät (yli 50 000, ei suositella).
2. **Mitä "helpompi" tarkoittaa?** A (suositus): taso 1 = yksi kaava tai yksi tosiasia, arvot annettu, alle 2 min, sivu tarkistaa; B: lisäksi linkit FY1–FY8:n tason 1 harjoituksiin (1 020 kpl) FY9:n paketteihin (nopea, mutta ne ovat lukusivujen sisällä; oma jaettu PR); C: pelkät rutiinikoneet, ei käsin tehtyjä tason 1 tehtäviä.
3. **Näytetäänkö vain oma tila?** A (suositus): vain oma tila tässä selaimessa; opettajalle ei luokkanäkymää. B: lisäksi tulostettava tai vietävä yhteenveto, jonka oppilas voi itse antaa opettajalle (uusi päätös, ei seurantaa).
4. **Lasketaanko rutiinikoneen tulokset lämpökarttaan?** A (suositus): lasketaan tason 1 näytöksi, enintään tilaan Kehittyy (toisto ei anna Vahvaa). B: ei lasketa (kohdan 46 päätös 6 sellaisenaan). C: lasketaan täysin.
5. **Portaiden nousu.** A (suositus): viisi oikeaa ensimmäisellä yrityksellä nostaa seuraavan tason ehdotukseksi; väärä ei laske tasoa; mikään ei lukitu. B: kolme oikeaa. C: lukitus (ei suositella, "locks nothing" -linja).
6. **Mitä uutta tekstiä?** Suositus: vain alla oleva lyhyt luettelo, ei ohjerivejä (UI-linja "vähennä tekstiä"). Teksti on mockupeissa merkitty UUSI TEKSTI:
   - T-A: sivun otsikko **Harjoittele**; aihe × osaaminen -ruudun otsikko muotoa "Energia × Laskenta" (muodostetaan nykyisistä nimistä; ei uutta käännettävää).
   - T-B: painike **Avaa paketti**; tason nimet **Rutiini · Perus · YO-tyyli** (nimet: rutiini ja perus ovat nykyisiä ("Perus" on jo tasonimi), "Rutiini" ja "YO-tyyli" uusia); otsikko **Seuraava tehtävä** ja laskuri "Tehtävä 2 / 5".
   - T-C: yksi lause mockup 2:ssa ("Väärä vastaus ei laske tasoa …") **ehdotetaan poistettavaksi**, koska se on ohjeteksti.
   - Jatka, Tarkista, Ohita, tilasanat ja syylista ovat nykyisiä (`lang/`); tarkistetaan 69.2:ssa.
   En ja fi-easy seuraavat pysyvän hyväksynnän A1 mukaan.
7. **Järjestys.** A (suositus): kohdan 46 jaetut PR:t ja FY1-pilotti ensin, sitten 69.1–69.4, sisältöerät 69.5a heti 69.1:n jälkeen. B: FY9 ensin ja pilotti perässä (sekä jaettua koodia että FY9-sisältöä odottaa, ja kohdan 46 päätös 8 muuttuu).
8. **Lämpökartan rivit ja rajaus.** A (suositus): 16 riviä kuten valmentajalla; `fy9-koe` ja `fy9-harjoituskoe` ilman tason 1 tehtäviä. B: vain 14 aihetta.

## (g) Mockupit

Kansio `docs/audits/2026-12-08-fy9-tehtavapankki-mockupit/`; sivuston oma tyyli (`templates/site.css`, Fraunces ja Plus Jakarta Sans, kuvake `assets/shared/module-icons/fy9.svg`). Esimerkkitilat ovat keksittyjä. Uusi teksti merkitty "UUSI TEKSTI" (ruskea tunniste, ei osa ehdotusta). Lähteet `*.html`, kuvat `*.png` (1280 ja 360 px).

| mockup | 1280 px | 360 px |
|---|---|---|
| 1. Lämpökartta (osa 1) | `lampokartta-1280.png` | `lampokartta-360.png` |
| 2. Vaikeusportaat (osa 2) | `portaat-1280.png` | `portaat-360.png` |
| 3. Yksi tehtävä kerrallaan (osa 3) | `yksi-kerrallaan-1280.png` | `yksi-kerrallaan-360.png` |

- **1. Lämpökartta.** 16 × 6 ruudukko (valmentajan yksiköt × osaamiset). Ruutu on 44 px, tila näkyy sekä värinä että merkkinä (· ~ ! ↗ ✓) ja nimessä (ruudunlukija: "Energia, Laskenta: Harjoittele, 12 tehtävää"). Ruudun napautus avaa oikealla (puhelimella alla) paketin: tehtävät tasoittain ja *Avaa paketti*. 360 px:llä sarakeotsikot lyhenevät ("Käsi.", "Lask."); mitattu: ei vaakavierittämistä.
- **2. Vaikeusportaat.** Aihe valitaan chipeistä; kolme korttia (Rutiini, Perus, YO-tyyli) viidellä pisteellä; nykyinen taso korostettu ja Jatka-painike. Taso ei lukitu.
- **3. Yksi kerrallaan.** Yksi kortti kerrallaan (lukupalstan leveys 38 rem), edistymispalkki, arvioitu aika, syy yhdellä rivillä (nykyisestä syylistasta), Ohita ja Tarkista. Ei pisteitä eikä prosentteja.

Mockupeissa ei ole oikeaa dataa eikä se kerro käyttäjän tilasta mitään; ne ovat vain suunnittelun apu eikä niitä ole linkitetty sivustoon.

## (h) Kuvavaatimus: uusista tehtävistä vähintään 25 % kuvallisia

Opettajan lisäys (koordinaattorin välittämänä 2026-12-08, sanatarkasti): "ja haluan että jos teet uusia tehtäviä niin 25 % kuva". Koskee vain uusia tehtäviä (käsin kirjoitetut ja rutiinipohjat), ei olemassa olevia. Kuva = kuva, kuvaaja, piirros tai kuviovalinta. Tämä lisäys on koordinaattorin viesti, ei vielä kirjattu hyväksyntä (sääntö 5); kirjataan `docs/hyvaksynnat.md`:ään koordinaattorin kautta.

**Lähtötaso (mitattu, karkea).** 143 pitkästä tehtävästä 27:llä on `figure`-viite (19 %); lyhyissä tehtävissä (yksiköiden `inquiry.json`) `figure`-viitteitä on yhteensä 19 kappaletta noin 306 tehtävää kohti, eli alle 7 % (laskettu viitteiden merkkijonoista, ei tehtävä kerrallaan). Vaatimus on siis selvästi nykytasoa korkeampi erityisesti tasolla 1.

**(a) Miten 25 % mitataan.** Per tehtävä: tehtävällä on joko `figure`-viite id:llä (`"figure": "<luku>/<kuva>"`, CLAUDE.md "Figures") tai kuvallinen vaihtoehtolayout (`layout: "figures"`). Mittari on deterministinen ja kuuluu 69.1:een: `valmentaja.py report` laajennetaan riveille *kuvallisia uusista / uusia* kolmella leikkauksella: (1) koko uusi joukko, (2) tasoittain (1–2), (3) yksikkö × osaaminen -soluittain. Portti: koko uusi joukko ≥ 25 % ja jokainen sisältöerä (69.5, 69.6) ≥ 25 % omasta uusien joukostaan; soluittainen ja tasoittainen luku raportoidaan mutta ei estä (kuvaton solu on sallittu, jos erä kokonaisuutena täyttää rajan; kokeellisuudessa ja kuvaajissa kuvan osuus on luonnostaan korkeampi, ja se tasapainottaa käsitteitä). `check` epäonnistuu, jos erän osuus on alle 25 %. Rutiinipohjalle kuvallisuus kirjataan pohjan JSON:iin (`kuva`-kenttä) ja lasketaan varianteittain.

**(b) Kustannus ja hyväksyntä.** Olemassa olevan kuvan käyttö: `python scripts/figcat.py find …` ennen piirtämistä, viite id:llä, ei opettajan hyväksyntää (kuva on jo hyväksytty). Uusi kuva: piirretään `figures.py`:ssä, kuvan taso on piirroskatselmointi ja **opettajan hyväksyntä ennen yhdistämistä** (`teacher-figure`), kuvat ennen/jälkeen 1280 ja 360 px. Tämä on tahdistava kohta: eräkoko sovitetaan niin, että opettajalle tulee yksi kuvapaketti per erä (esim. 5–15 uutta kuvaa), ei yksittäisiä. Tavoite: vähintään puolet tarvittavista kuvista olemassa olevia (katalogista), jotta hyväksyntöjä tulee vähän; todellinen osuus mitataan ensimmäisessä erässä.

**(c) Rutiinipohjat: parametrisoitu vai staattinen kuva.** Suositus: *staattinen kuva per variantti* ensin, parametrisoitu vain, kun kuva on lukuarvoista riippuva (kuvaajan suora, vektoreiden pituudet). Perustelu: kohdan 46 takuu on, että vastaus ja kaikki ilmentymät ovat Pythonissa ennalta tarkistettuja; parametrisoitu kuva tekisi kuvasta toisen laskennan, joka pitäisi tarkistaa jokaiselle ilmentymälle (merkitsevät numerot, mittakaava, selvästi eroavat virhearvot). Parametrisoitu kuva on mahdollinen, kun `figures.py` piirtää sen samoista ilmentymäarvoista generaattorin vaiheessa (kuva valmiina ilmentymätaulukossa; selain vain näyttää), mutta se kasvattaa taulukkoa ja katselmointia, ja siksi se vaatii oman päätöksen (kysymys 9). Kuviovalinta (monivalinta, jonka vaihtoehdot ovat kuvia, kohta 61) ja kuvaajanluku sopivat staattisiksi: ilmentymä vaihtaa lukuja tekstissä, kuva pysyy.

**(d) Vaikutus kokonaiskustannukseen (kaikki OLETUS).** Käsin tehty tehtävä, jossa on olemassa oleva kuva: +0,5 k tokenia (haku ja viite). Uusi kuva: noin 8–12 k per kuva (piirto, pieni katselmointi, kuvat opettajalle; OLETUS, mittaamaton). Oletus: 25 % ~390 uudesta käsin tehdystä on noin 100 tehtävää; puolet olemassa olevalla kuvalla (+25 k), puolet uusilla, jolloin noin 30–50 uutta kuvaa (jos kuva voi palvella useaa tehtävää, vähemmän) ≈ +0,4 M tokenia. Pohjat: 25 % ~180 variantista on noin 45; oletetaan 10–15 uutta staattista kuvaa ≈ +0,15 M. **Yhteensä noin +0,6 M, eli kokonaisarvio ≈ 6,6 M tokenia (OLETUS).** Suurempi kuin tokenit on opettajan hyväksyntäaika: 40–65 uutta kuvaa hyväksyttävänä noin 7 erässä (69.5a–g).

**Vaikutus PR-jakoon.** 69.1 saa kuvamittarin (`report`, `check`); jokainen 69.5- ja 69.6-erä sisältää omat kuvansa ja kuvapaketin opettajalle ennen yhdistämistä (B-rivi kuten FY1:n kuvavaihtoehdoissa, kohta 61); jaettuja kuvatiedostoja (`figcat`-katalogi) ei muuteta.

**Uusi kysymys opettajalle (9).** A (suositus): rutiinipohjissa staattinen kuva per variantti, parametrisoitu vain erikseen hyväksyttynä tapauksena. B: parametrisoitu aina kun kuva riippuu luvuista. C: kuvia vain käsin tehdyissä tehtävissä (pohjille ei 25 %:n vaatimusta; poikkeaa opettajan sanasta, siksi ei suositella).

## Rajaukset

- Ei sisältöä, ei sivumuutoksia, ei `scripts/`, `templates/`, `lang/`, `.github/workflows/` eikä `.claude/` -muutoksia tässä PR:ssä; `docs/tyojono.md`:ään vain kohta 69.0.
- Tämä suunnitelma ei ole hyväksyntä. Toteutuskohdat 69.1– kirjataan työjonoon vasta, kun opettajan vastaukset on kirjattu `docs/hyvaksynnat.md`:ään koordinaattorin kautta (sääntö 5).
- Kaikki token- ja määräarviot, joissa lukee OLETUS, ovat arvioita eivätkä mittauksia.
