# FY9 Valmentaja: nykytilan analyysi ja navigaatiovertailu (jonorivi 78.1, vaiheet 1–2)

Lähde: `main` 94ccd6ca, rakennetut sivut (`build.py --all`) ja `templates/valmentaja.js`, `scripts/valmentaja.py`, `lang/fi.json` `coach.*`. Kuvat `kuvat/nyt-*.png` ovat nykytilasta keksityllä
kirjausdatalla (ei oikeita opiskelijatietoja). Toteutusta ei ole tehty; tämä PR sisältää vain `docs/audits/`.

## 1. Nykytila

### 1.1 Kurssisivu `FY9.html` (`valmentaja.row_html`, `templates/site.css` `.fy9-*`)
Aloituslohko yläosassa, järjestyksessä: yksi pääpainike (**Tee lähtötasotesti**, kun selaimessa ei ole näyttöä, muuten **Jatka kertausta**) + rivi sen alla
(seuraava tehtävä, "Tänään: N tehtävää · ~M min") → viisi reittipainiketta → kaksi linkkiä. Yhteensä kahdeksan kohdetta ennen kuin luvut alkavat.

| # | Teksti | Kohde |
|---|---|---|
| 1 | Tee lähtötasotesti / Jatka kertausta | `fy9-koe.html#testi-ohje` tai seuraava tehtävä |
| 2 | Kertaa aihetta | `#chapters` (sivun oma luettelo heti alla) |
| 3 | **Valitse yo-tyylinen tehtävä** | `yo-sekoitin.html` |
| 4 | Tee minikoe | `FY9-valmentaja.html#coach-mini` |
| 5 | Käsitetakomo | `kortit`-sovellus |
| 6 | **YO-sekoitin** | `yo-sekoitin.html` (sama kohde kuin 3) |
| 7 | Valmentaja | `FY9-valmentaja.html` |
| 8 | Oma lukusuunnitelma | `FY9-valmentaja.html#coach-path` |

Sen alla: bento-ruudukko (rengaskaavio "Yo-kokeen tehtävät aiheittain", seitsemän moduulilaattaa ikoneineen, harjoituskoe), Oma eteneminen, Oma itsearvio, Tietoa.
Aihekohtaisiin tehtäväpankkeihin (`fy9-<aihe>-pankki.html`, 8 kpl) ei johda linkkiä miltään kertaustunnilta, kurssisivulta eikä Valmentajasta; ne löytyvät vain
suositusten kautta (tehtäväindeksin `href`).

### 1.2 Valmentaja `FY9-valmentaja.html` (`valmentaja.page_body`, `valmentaja.js`)
Yksi pitkä sivu, ylhäältä alas (kuva `nyt-valmentaja-390.png`, 3 235 px korkea 390 px:llä, 2 840 px 1440 px:llä):

| Lohko | id | Näkyvyys | Sisältö |
|---|---|---|---|
| Seuraavaksi | `coach-recs` | aina | kolmen suosituksen lista + "Harjoittele vapaasti" + "Takaisin kurssiin" |
| Seuraava tehtävä | `coach-one` | aina | yhden tehtävän kortti, edistymispalkki "Tehtävä 16", Ohita, Aloita |
| Harjoittele (otsikko) | `coach-heat` | aina | 16 × 6 -osaamismatriisi (96 painiketta), selite, aiheen valinta, kolme vaikeustasoporrasta kukin oma kortti ja oma "Aloita/Jatka" |
| Tavoite ja käydyt kurssit | `coach-set` | suljettu | tavoite (4 valintaa), FY1–FY8 (8 ruutua) |
| Osaamisalueet | `coach-areas` | suljettu | kuusi sisäkkäistä `<details>`-taulukkoa |
| Vaikeat vaiheet | `coach-steps` | piilossa kunnes dataa | |
| Toistuvat virheet | `coach-mistakes` | piilossa kunnes dataa | |
| Oma lukusuunnitelma | `coach-path` | suljettu | lomake (kolme valintaa) AINA, myös suunnitelman ollessa olemassa; viikon päivät sisäkkäisinä `<details>`, "Näytä koko polku", Poista polku (ilman varmistusta) |
| Minikokeet ja harjoituskoe | `coach-mini` | suljettu | ryhmitelty lista |
| Tyhjennä valmentajan tiedot | `coach-data` | aina | varmistus on |

### 1.3 Päällekkäisyydet ja kuormitus (löydökset)
1. **Kaksi kilpailevaa suositusta.** "Seuraavaksi" (3 kpl, `recommend`) ja "Seuraava tehtävä" (1 kpl, `nextOne`) ovat eri funktioita, ja ensimmäiset voivat olla eri tehtävät
   (kuvassa "Lähtötaso 1: yksikkö" vs. "Tehtävä 16"). Brief 2 A: yhdistettävä yhdeksi.
2. **Kolme "Aloita"-painiketta samalla näytöllä** (kortti + kolme porrasta) + 96 matriisipainiketta; ensisijaista toimintoa ei erota.
3. **Matriisi on oletuksena auki** ja otsikoitu "Harjoittele", vaikka se kuvaa osaamista, ei harjoittelun aloitusta.
4. **Reitit päällekkäin**: "Valitse yo-tyylinen tehtävä" ≡ "YO-sekoitin" (sama sivu); "Kertaa aihetta" ≡ alla oleva luettelo; "Harjoittele vapaasti" ≡ yo-sekoitin; "Oma lukusuunnitelma" ja "Valmentaja" ovat kaksi linkkiä samalle sivulle.
5. **Asetukset kolmessa paikassa**: tavoite/kurssit (`coach-set`), polun valinnat (`coach-path`), tietojen tyhjennys (sivun alareuna).
6. **Lukusuunnitelman lomake näkyy aina** avattaessa, myös luonnin jälkeen; poisto ilman varmistusta.
7. **Sisäkkäiset avattavat**: Osaamisalueet > kuusi `<details>`; Lukusuunnitelma > viikon päivät `<details>`; matriisin solu avaa paketin.
8. **Lukusuunnitelman päivä ei vie tehtäviin yksi kerrallaan**: päivä on lista linkkejä; jokaisen tehtävän jälkeen palataan käsin Valmentajaan.
9. **Ei vaakavieritystä**: mitattu 390 ja 1440 px, `scrollWidth` = leveys (nykytila on siis kunnossa; säilytettävä).
10. **Tumma tila puuttuu**: `site.css`:ssä ei ole `prefers-color-scheme`- eikä `data-theme`-tukea (`grep` templates/ ja build.py: ei osumia). Brief 5 ja 7 olettavat
    olemassa olevan tumman tilan. Mockupin tumma näkymä on **ehdotus samoista muuttujista**, ei nykyisen sivun kuva. Päätös P1 alla.

### 1.4 Tallennetut tiedot (kaikki säilyvät sellaisinaan; yhtään avainta ei lisätä tai muuteta)
| Avain | Sisältö | Kirjoittaja |
|---|---|---|
| `ruukkilabra:fy9-valmentaja` | `{v:1, log, cells, steps, exams}` | valmentaja.js (a)–(d), koetila |
| `ruukkilabra:fy9-tavoite` | `{v:1, goal, courses}` | asetukset |
| `ruukkilabra:fy9-polku` | `{v:1, start, days, exam, per, min}` | lukusuunnitelma |
| `ruukkilabra:fy9-koetila` | minikokeiden ja harjoituskokeen tila | koetila.js |
Kaikki kulkevat koko työn tiedostossa (`kaikki.js`) ja *Tyhjennä valmentajan tiedot* poistaa ne. Välilehti ei tarvitse omaa avainta: aktiivinen välilehti tulee URL-hashista.

### 1.5 Nykyiset ankkurit ja linkit (säilytettävä tai ohjattava)
`FY9-valmentaja.html`, `#coach-path`, `#coach-mini` (kurssisivun linkit; `valmentaja.js` avaa laatikon hashista), `FY9.html#chapters`,
`fy9-koe.html#testi-ohje`, `yo-sekoitin.html`; sivun sisäiset id:t `coach-recs/one/heat/set/areas/steps/mistakes/path/mini/data`.
Testit, jotka nojaavat niihin: `test_fy9_start.py`, `test_valmentaja_coach.py`, `test_valmentaja_polku.py`, `test_koetila.py`, `test_valmentaja_steps.py`.

## 2. Vertailu: nykyinen ja ehdotettu rakenne

| Kohta | Nyt | Ehdotus |
|---|---|---|
| Kurssisivun aloituslohko | 1 pääpainike + 5 reittipainiketta + 2 linkkiä (8) | 1 pääpainike + rivi + yksi hillitty linkkirivi: **Valmentaja · YO-sekoitin · Minikokeet · Käsitetakomo** (4 tekstilinkkiä, samat ikonit) |
| "Valitse yo-tyylinen tehtävä" / "YO-sekoitin" | kaksi painiketta, sama sivu | yksi: **YO-sekoitin** |
| "Kertaa aihetta" | painike → #chapters | poistuu (luettelo on heti alla); `#chapters` säilyy |
| "Oma lukusuunnitelma" | linkki → `FY9-valmentaja.html#coach-path` | poistuu aloituslohkosta; "Tänään"-rivin linkki vie suoraan lukusuunnitelmaan |
| Valmentajaan siirtyminen | pieni linkki rivin lopussa | selvä toissijainen painike/linkki "Valmentaja" heti pääpainikkeen alla |
| Bento (rengaskaavio, ikonit, laatat) | – | **ei muutu** |
| Kertaustunti → tehtäväpankki | ei linkkiä | yksi linkki kertaustunnin loppuun (kohta 3.4: uusi teksti tai olemassa oleva avain, opettajan päätös P3) |
| Valmentajan sivu | yksi pitkä sivu, 9–10 lohkoa | otsikko + 3 välilehteä (`role=tablist`), yksi paneeli kerrallaan |
| Välilehdet | – | **Harjoittele** (oletus) · **Osaaminen** · **Lukusuunnitelma** |
| URL | `#coach-path`, `#coach-mini` | `#harjoittele`, `#osaaminen`, `#lukusuunnitelma`; vanhat `#coach-path` → Lukusuunnitelma, `#coach-mini` → Harjoittele (minikokeet) |
| Suositus | Seuraavaksi (3) + Seuraava tehtävä (1) | **yksi** (`nextOne`): aihe · taso · kesto · perustelu · **Aloita harjoittelu** · Ohita (tekstipainike) |
| Päivän yhteenveto | "Tänään"-rivi kurssisivulla | Harjoittele-välilehdellä yksi rivi, jos suunnitelma on: "Tänään N tehtävää · ~M min" (linkki, ei toista pääpainiketta) |
| Toissijaiset reitit | 3 erillistä lohkoa | yksi tekstirivi-lista Harjoittele-välilehden alla: Harjoittele vapaasti · YO-sekoitin · Minikokeet ja harjoituskoe |
| Osaaminen | matriisi auki, osaamisalueet suljettuna | ensin tiivis yhteenveto aihealueittain (6 lukua, ei 16 riviä) neljällä tilasanalla; sen alla viisi suljettua lisänäkymää (matriisi, portaat, osaamisalueet, vaikeat vaiheet, toistuvat virheet) **ei sisäkkäin** |
| Tilat | Ei vielä näyttöä · Näyttöä vähän · Harjoittele · Kehittyy · Vahva · Vahva, kertaa pian | **Ei vielä näyttöä · Tarvitsee harjoittelua · Osaaminen kehittyy · Vahva osaaminen**; "Näyttöä vähän" kuuluu ryhmään Ei vielä näyttöä, "Vahva, kertaa pian" ryhmään Vahva (laskenta ennallaan, vain näyttö; P2) |
| Lukusuunnitelma ilman suunnitelmaa | lomake (3 valintaa) avattavassa | yksi rivi oletuksineen "14 päivää · 5 pv/vk · 40 min" + **Luo suunnitelma**; "Muuta" avaa valinnat |
| Lukusuunnitelma luonnin jälkeen | lomake + viikko sisäkkäisinä päivinä | yhteenvetorivi · tämän päivän tehtävät ja kesto · **Aloita päivän harjoittelu** · seuraavat päivät kompaktina listana · "Näytä koko suunnitelma"; **Muokkaa** avaa valinnat; Poista varmistuksella |
| Päivän harjoittelu | linkkilista, paluu käsin | yksi kerrallaan -kulku (kohta 3.2, tekninen riski, P4) |
| Asetukset | tavoite/kurssit laatikko + polun valinnat + Tyhjennä alareunassa | yksi hillitty **Asetukset**-näkymä (linkki otsikkorivillä): tavoitearvosana, käydyt FY-kurssit, Tyhjennä valmentajan tiedot; polun valinnat pysyvät Lukusuunnitelman Muokkaa-painikkeen takana |
| Tumma tila | ei ole | P1 |

## 3. Toteutusluonnos (vaihe 5, vasta hyväksynnän jälkeen)
1. **Rakenne** (`valmentaja.page_body`, `valmentaja.js`, `site.css`, `lang/`): kolme `role=tabpanel`-aluetta, `role=tablist` nuolinäppäimin; paneelien sisältö renderöidään kerran ja
   piilotetaan (`hidden`), joten välilehden vaihto ei nollaa mitään (ei uudelleenrenderöintiä, valitut ja keskeneräiset lomakkeet säilyvät). Hash ohjaa aloitusvälilehden ja
   päivittyy `history.replaceState`:lla; `#coach-path` ja `#coach-mini` toimivat sellaisinaan (id:t säilytetään elementteinä uusissa paikoissa).
2. **Päivän harjoittelu yksi kerrallaan:** nykyinen lukusuunnitelman päivä on jo laskettu funktiolla `flCoach.path` (ei tallenneta). "Aloita päivän harjoittelu" avaa päivän ensimmäisen
   tehtävän; jotta paluu Valmentajaan ei tarvita, tehtäväsivun on tiedettävä seuraava tehtävä. Vaihtoehdot: (a) hash-parametri `?polku=1` ja `valmentaja.js` (jo ladattu FY9-yksikkösivuilla)
   näyttää tehtävän jälkeen yhden "Seuraava"-linkin laskemalla saman päivän `path`:ista; ei uutta avainta, ei uutta tekstiä paitsi yhden painikkeen. (b) uusi avain. Suositus (a). Koskee
   `valmentaja.js`:ää, joka latautuu jo FY9-yksikkösivuille, ei FY1–FY8-sivuja.
3. **Ei muutu:** `recommend`, `nextOne`, `cells`, `path`, `ladder`, `repeated`, `hardSteps`, avaimet, `kaikki.js`-mukanaolo, testien golden-lokit.
4. **Kurssisivu** (`valmentaja.row_html`): reittipainikkeet → yksi linkkirivi; sama ikonisarja (`BTN_ICONS`). Kertaustunnilta pankkiin: yksi linkki
   (kertausyksikön loppu, `build.py`), jos P3 hyväksytään.
5. **Testit:** `test_fy9_start.py`, `test_valmentaja_*.py` päivitetään rakenteeseen; uusi `test_valmentaja_valilehdet.py` (hash, näppäimistö, tilan säilyminen välilehtien välillä,
   vanhat ankkurit, ei vaakavieritystä 360/390/768/1440, localStorage-avaimet ennallaan); `check_layout.py`-rivit Valmentajalle; en ja fi-easy samoin.
6. **Kielet:** uudet tekstit (välilehtien nimet, "Aloita harjoittelu", "Aloita päivän harjoittelu", tilasanat, "Luo suunnitelma", "Muokkaa", "Asetukset") lueteltu alla; en ja fi-easy samassa PR:ssä.
7. **Päällekkäisyys avoimiin PR:iin:** #1332 (69.8, lämpökartan rivinimet) muuttaa `templates/site.css`:ää (matriisin tyylit), #1329 (69.6a) ja #1333 (67.2) eivät koske
   `valmentaja.js`:ää eivätkä `site.css`:ää (rutiinipohjat; tunnistuskaaviot). Koska 78.1 on jaettu ja menee yksin, se rebasataan #1332:n yhdistämisen jälkeen; matriisin
   koodi ja tyylit säilyvät ennallaan, joten konflikti rajautuu `site.css`:n `.coach-heat-*`-lohkoon.

## 4. Uudet käyttöliittymätekstit (kaikki avoimia päätöksiä, opettajan yleislinja 2026-11-14)
Välilehdet: Harjoittele · Osaaminen · Lukusuunnitelma (kaksi ensimmäistä ovat brieffin sanat, kolmas on jo olemassa). Painikkeet: Aloita harjoittelu · Aloita päivän harjoittelu ·
Luo suunnitelma · Muokkaa · Asetukset. Tilat: Tarvitsee harjoittelua · Osaaminen kehittyy · Vahva osaaminen (+ nykyiset Ei vielä näyttöä, Vahva, kertaa pian). Kaksi ryhmäotsikkoa
Osaaminen-välilehdellä: "Mitä osaan?" ja "Mitä kannattaa harjoitella?" (brieffin kysymykset). Poistuvia tekstejä: Seuraavaksi, Seuraava tehtävä, Harjoittele (matriisin otsikko), Kertaa aihetta,
Valitse yo-tyylinen tehtävä, Oma lukusuunnitelma (kurssisivun linkki).

## 5. Avoimet päätökset opettajalle
- **P1 Tumma tila.** Sivustolla ei ole tummaa tilaa. Toteutetaanko se vain Valmentajan/FY9:n sivuille (uusi ominaisuus), vai testataanko tummaa tilaa vasta kun sivusto saa sen? Suositus: ei tässä PR:ssä; mockupin tumma näkymä on vain tokenien ehdotus.
- **P2 Tilojen yhdistäminen** (Näyttöä vähän → Ei vielä näyttöä; Vahva, kertaa pian → Vahva). Suositus: kyllä; laskenta ennallaan.
- **P3 Linkki kertaustunnilta tehtäväpankkiin**: uusi teksti vai olemassa oleva avain (esim. `coach.route_topic`)? Suositus: yksi lyhyt linkki, joka kirjoitetaan `lang/`:iin ja hyväksytään.
- **P4 Päivän harjoittelu yksi kerrallaan:** kohta 3.2 (a). Suositus (a), koska ei uutta tallennusta.
- **P5 Käsitetakomo** jää kurssisivun linkkiriville (ei Valmentajaan), koska se ei ole osa Valmentajaa. Suositus: kyllä.

## 6. Kuvat ja mockup
- `mockup.html`: yksi tiedosto, ei ulkoisia pyyntöjä, keksityt tiedot. Yläpalkin ohjaimet (Näkymä, Tila, Teema) ovat vain mockupin; URL-parametrit `?chrome=0&v=course|coach|settings&s=first|noplan|daily&tab=harjoittele|osaaminen|lukusuunnitelma&t=dark`.
  Välilehden vaihto säilyttää tilan (Ohita-valinta säilyy), nuolinäppäimet liikuttavat välilehtiä, `#coach-path` avaa Lukusuunnitelman (tarkistettu selaimessa).
- `kuvat/nyt-*.png`: nykytila (`empty` = ensikertalainen, `full` = keksitty kirjausdata + suunnitelma + tavoite), 390 ja 1440 px, koko sivu.
- `kuvat/ehdotus-*.png`: ehdotus, 360 / 390 / 768 / 1440 px (Harjoittele kaikilla neljällä), lisäksi Osaaminen, Lukusuunnitelma, kurssisivu, asetukset, ensikertalainen,
  osaamiskartta auki, suunnitelman muokkaus ja tumma ehdotus. Vaakavieritystä ei ole yhdelläkään (`scrollWidth` ≤ leveys). Kuvat ≤ 150 KB.
- Rajaus: mockup näyttää rakenteen ja hierarkian; todellinen toteutus käyttää nykyistä dataa (`recommend`, `nextOne`, `cells`, `path`). Mockupin tilasanojen jaottelu on keksitty esimerkki.
