# Oppimisen ohjaus, FY4 luvut 1–3: analyysi ja suunnitelma (työjono 115, vaihe 1)

Liitteet: `tavoitteet-fy4-1-3.md` (tavoitteet ja tehtävät), `tekstit.md`, `luonnos.html` ja kuvat `1…4-*-390/1280.png`. Sivuston koodia ei ole muutettu.

## Mitä on jo, ja mitä siitä käytetään

| Osa | Tekee nyt | Käyttö tässä |
|---|---|---|
| `lesson.js` | `fl:attempt` (oikein/väärin, ensimmäinen yritys), vihjeet `details.hint`, ratkaisulukko, `ruukkilabra:tarkistettu` | Tapahtumien lähde. "Tehty"-logiikka ei muutu. |
| `tehty.js`, `padstore.js` | Tehtävätavoite, käyrä, tallennetut ratkaisut | Ennallaan. |
| `inquiry.js`, `omaarvio.js` | Itsearvio `ruukkilabra:itsearvio:<luku>` (tavoite-n, historia) ja moduulisivun matriisi | Matriisi täydennetään avautuvalla paneelilla. Arvoa ei koskaan muuteta automaattisesti. |
| `selfassess.js` | Sovella-tehtävien pisteet ja linkit lukuihin | Ei muutosta pilotissa. |
| `valmentaja.js` (vain FY9) | Yritysloki, vihje- ja ratkaisuavaukset, paikalliset päivät, välit 1/2/5/10/20, suositukset | Sama tapahtumien keruu ja päivälaskenta siirretään yhteiseen moduuliin. FY9:n logiikkaa ja lokia ei muuteta. |
| `kortit.js` | Käsitekorttien pakka, välit 5/10/20 | Ennallaan, erillinen. Ei toista korttijärjestelmää. |
| `jatka.js` | Jatka-laatta etusivulla | Ennallaan, ei uusia laattoja. |
| `siirto.js`, `qr-siirto.js`, `kaikki.js`, `poista.js` | Varmuuskopio, QR (enintään 10 koodia), koko työ, poisto | Uusi osio lisätään niihin. |

**Puuttuu:** tavoitetunnisteet ja tehtävä–tavoite-kartta, "osattu"-tieto FY1–FY8:ssa, kertausaikataulu ja kertausnäkymä, itsearvion yhteys harjoitteluun.

## Tietomalli

**Kartta (käsin kirjoitettu, yksi tiedosto kurssia kohti)** `tavoitteet/fy4.json`:
`{ "v": 1, "goals": [ { "id": "fy4-1-t2", "short": {…}, "theory": "theory", "sim": "exp-3", "example": "example", "main": ["fy4-1-L1-01", …], "secondary": [...] } ] }`
Väitteiden tekstiä ei kopioida: `t2` = `tavoite-2`. Tehtävistä vain tunnisteet. Tarkistin `scripts/tavoitteet.py` hylkää puuttuvat ja päällekkäiset tunnisteet, rikkinäiset viittaukset ja luokittelemattomat tehtävät. Muut moduulit toimivat ilman tiedostoa täsmälleen kuten nyt. Laajennus FY1–FY8:aan = uusi JSON, ei uutta koodia.

**Selaimessa** `ruukkilabra:harjoittelu` (kieliversioille yhteinen):
`{ v:1, tasks:{ id:{ c:"own|hint|sol|todo|saved", w:väärät, h:ylin vihje, s:ratkaisu nähty (pv), own1:pv, last:pv, n:kerrat } }, goals:{ id:{ step:0–5, next:pv, skip:pv } } }`
Ei vastauksia eikä tekstiä. Uusi avain, joten vanhoihin ei kosketa. Vanhoista suorituksista ei päätellä mitään (ne ovat "tehty", eivät "osattu" eivätkä "harjoiteltavaa"). Rikkinäinen tai täysi tallennus: sivu toimii kuten nyt.

## Tehty vai osattu

- **Tehty** = nykyinen sääntö (tarkistettu tai oma ratkaisu tallennettu). Ei muutu.
- **Harjoittelukerta** = paikallinen kalenteripäivä. Saman päivän vihjeet ja ratkaisun avaukset muistetaan, joten sivun päivitys ei nollaa niitä.
- **Itse oikein:** oikein ilman samana päivänä avattua vihjettä, vastausta tai ratkaisua. **Vihjeen avulla:** vihje ensin. **Ratkaisun avulla:** vastaus tai ratkaisu avattu ennen onnistumista. **Harjoiteltavaa:** väärin, ei vielä oikein. **Ei arvioitu:** vain oma ratkaisu.
- Ratkaisun avaaminen onnistumisen jälkeen ei huononna mitään. Myöhempänä päivänä tehty itsenäinen onnistuminen nostaa luokan: aiempi avuntarve ei lukitse.
- Saman vastauksen syöttäminen uudelleen samana päivänä ei ole uutta näyttöä. Väärä–väärä–oikein samana päivänä ilman apua on "itse oikein", mutta väärät lasketaan.
- Monivalinta: vain ensimmäinen vastaus päivässä voi antaa "itse oikein" (arvaaminen).

## Kertaus

- Välit 1, 3, 7, 14, 30, 60 päivää, tavoitekohtaisesti, yhdessä asetustiedoston kohdassa. Itsenäinen onnistuminen kerran päivässä nostaa yhden portaan.
- Vihjeen avulla: porras yksi alas. Väärin: seuraavana päivänä. Ratkaisun avulla: tarjotaan seuraavaksi saman tavoitteen perustehtävä.
- Vain tavoitteet, joista on itsearvio tai suoritus. Enintään 3 tehtävää päivässä, eri tehtävä kuin viimeksi, enintään 1 per tavoite. Järjestys: vaikeudet, erääntyneet, epävarmaksi arvioidut, pisimpään kertaamattomat; yksi paikka kolmesta varataan muulle kuin vaikeuksille.
- Ei rästilistaa: myöhästyneet eivät kasaannu. Ohitus koskee vain sitä päivää eikä muuta tietoja. Keskeytetty jatkuu, koska tila tallentuu tehtävä kerrallaan.

## Itsearvio ja suositus

Sääntötaulukko (`tekstit.md`) näyttää arvion ja harjoittelutiedon erikseen ja yhden lauseen. Raja-arvot yhdessä kohdassa: "useita itsenäisiä" = vähintään 3 eri tehtävää, "toistuvia vaikeuksia" = vähintään 2 eri tehtävää harjoiteltavana tai ratkaisun avulla. Ei prosentteja eikä arvosanoja. Kun opiskelija valitsee luvun lopussa "Harjoittelen vielä" tai "Osaan osittain", väitteen alle tulee yksi linkki "Harjoittele: tehtävä …" (PR 4; ei näy luonnoskuvissa). Tavoitteet, joilta tehtäviä puuttuu (fy4-2-t1, fy4-2-t3), eivät koskaan saa lausetta "Voit siirtyä eteenpäin".

## Ulkoasu

Uutta on: tehtävän merkintä (vain tehdyissä), suljettu "Muistatko vielä?" -rivi luvun alussa (vain jos kerrattavaa), matriisista avautuva paneeli, "Tänään sinulle" ja suljettu "Harjoittelun tulokset" nykyisen Näytä edistyminen -näkymän sisällä. Matriisin ruutuihin tulee täyttöympyrä värin lisäksi. Puhelimella ruudut ovat noin 21 px, joten kosketuskohde on koko luvun sarake (kolme ruutua), ja tavoitteet valitaan paneelin isoilta riveiltä.

## Toteutus pieninä PR:inä (jaetut, yksin, peräkkäin)

| PR | Sisältö | Tiedostot | Testit |
|---|---|---|---|
| 1 | Kartta ja tarkistin, ei näkyvää muutosta | `tavoitteet/fy4.json`, `scripts/tavoitteet.py`, CI, `ci_scope.py` | `test_tavoitteet.py` |
| 2 | Keruu, luokittelu, tehtävän merkintä (vain karttaan kuuluvat luvut) | `templates/harjoittelu.js`, `build.py`, `site.css`, `lang/*` | `test_harjoittelu.py`: brief-tilanteet 1–10, 25, 26 |
| 3 | Varmuuskopio, QR, koko työ, poisto, tietosuoja | `siirto.js`, `edistyminen.js`, `kaikki.js`, `poista.js`, `tietosuoja.md` (3 kieltä) | laajennetut `test_edistyminen.py` ym.: 20–22 |
| 4 | Matriisin paneeli ja Harjoittelun tulokset | `omaarvio.js`, `build.py`, `site.css` | 11–14, 23, 24; ruudunlukijan nimet |
| 5 | Muistatko vielä, Tänään sinulle, suositukset | `templates/kertaus.js`, `build.py` | 15–19 (kello ja aikavyöhyke kiinnitettynä), 27 |
| 6 | Ylläpito-ohje | `docs/tavoitteet.md` | – |

`siirto.js` ohittaa tuntemattomat osiot, joten `data.practice` ei vaadi skeeman numeron nostoa: vanha sivu lukee uuden tiedoston (ilman harjoittelutietoja) ja uusi vanhan. QR:ään viedään vain tavoitteiden tila ja tehtävien luokka, valitulta kurssilta; koko tieto on tiedostossa. Kaikkien moduulien tieto ei välttämättä mahdu 10 koodiin, jolloin nykyinen "liikaa QR-koodeille" -ilmoitus näkyy. Koko mitataan PR 3:ssa.

## Rivit 25, 82.4 ja 86.11–86.12 (ehdotus, koordinaattori kirjaa opettajan päätöksen)

- **82.4:** suljetaan; se on jo merkitty korvautuvaksi 86.11–86.12:lla.
- **86.11–86.12** (tavoite→resurssi-kartta ja suositus): yhdistetään riviin 115 (PR 1 ja 4–5). 86.13 (adaptiivinen harjoittelu) jää myöhemmäksi.
- **25** (yksilöllinen oppimispolku, FY1): ei suljeta vielä. Rivin 115 pilotin jälkeen päätetään, jääkö 25:stä jotakin, mitä tämä ei tee (hyväksytty luonnos `docs/audits/2026-11-28-kohta25-luonnos.html`). FY1 saadaan tämän rivin kartalla.

## Kysymykset opettajalle (suositus perässä)

1. Näytetäänkö "Tänään sinulle" vain Näytä edistyminen -näkymän sisällä? **Suositus: kyllä**, ja luvun alun suljettu rivi on ainoa muu paikka. Etusivulle ei mitään.
2. Näytetäänkö tehtävässä merkintä "Katsoit ratkaisun" ja "Harjoiteltavaa"? **Suositus: kyllä**; sävy on toteava, ja ilman sitä tehty ja osattu näyttävät samalta.
3. Tuleeko matriisin ruutuihin täyttöympyrä, ja selite paneeliin? **Suositus: kyllä** (tieto ei saa olla pelkän värin varassa; selite ei näy suljettuna).
4. Lisätäänkö `###`-teoriaotsikoille pysyvät ankkurit, jotta "Lue teoria" vie oikeaan kohtaan? **Suositus: kyllä, PR 1:ssä** (näkymätön). Luvun 1 teoriassa ei ole väliotsikoita, joten siinä linkki vie Teoria-vaiheeseen.
5. Kirjoitetaanko ohuisiin tavoitteisiin (fy4-2-t1, fy4-2-t3, fy4-3-t1) uusia tehtäviä? **Suositus: kyllä, erillisenä `/exercises`-rivinä pilotin jälkeen.**
