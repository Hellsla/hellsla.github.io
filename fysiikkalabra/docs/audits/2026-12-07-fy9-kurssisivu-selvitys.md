# FY9:n kurssisivun (`FY9.html`) selkeys: selvitys (2026-12-07)

Työjono 68.0. Opettaja 2026-12-06: "fy09 etusivu on jotenkin sekava". Lupa selvitykseen koordinaattorin chatissa
2026-12-07 (B 318 kirjataan mainiin koordinaattorin toimesta). **Tämä PR ei muuta sivustoa**: vain tämä raportti ja
kuvat kansiossa `2026-12-07-fy9-kurssisivu-selvitys/`. Ei uusia käyttöliittymätekstejä: mockupeissa on vain sivun
nykyiset tekstit, eri järjestyksessä. Mitat on mitattu paikallisesti rakennetusta `site/FY9.html`:stä (istunnon
Chromium, `main` 9a6716e5).

## 1. Nykytila

Sivu on 3 765 px korkea (1280 px) ja 5 131 px (360 px). Sisältö ylhäältä alas (y = px sivun alusta, 1280 / 360):

| # | Lohko | y 1280 | y 360 |
|---|---|---|---|
| 1 | Otsikko + johdantorivi | 143 | 143 |
| 2 | *Tee lähtötasotesti* + kolme pikavalintaa (*Kertaa aihetta*, *Valitse yo-tyylinen tehtävä*, *Tee minikoe*) | 280 | 343 |
| 3 | *Valmentaja*-laatta (kuvallinen laatta) | 409 | 576 |
| 4 | *Oma lukusuunnitelma* (linkki) | 585 | 742 |
| 5 | *Tietoa opintojaksosta* (suljettu) | 648 | 805 |
| 6 | *Oma eteneminen* ja *Oma itsearvio* (yksi laatikko: 0/136, 15 × 3 ruudukko) | 712 (294 px) | 868 (509 px) |
| 7 | **Luvut ja oppitunnit** (7 aihetta, 16 korttia) | **1 044** | **1 416** |
| 8 | YO-sekoitin | 2 832 | 3 810 |
| 9 | *Opintojaksolla opit* (6 tavoitetta) | 3 018 | 4 020 |
| 10 | *Valmistaudu jo nyt* (2 linkkiä) | 3 345 | 4 511 |

Kuvat: [1280](2026-12-07-fy9-kurssisivu-selvitys/nyt-FY9-1280.png) ·
[360](2026-12-07-fy9-kurssisivu-selvitys/nyt-FY9-360.png) ·
[ensimmäinen ruutu 1280](2026-12-07-fy9-kurssisivu-selvitys/nyt-FY9-1280-ensimmainen-ruutu.png) ·
[ensimmäinen ruutu 360](2026-12-07-fy9-kurssisivu-selvitys/nyt-FY9-360-ensimmainen-ruutu.png).

![nyt, 1280 px](2026-12-07-fy9-kurssisivu-selvitys/nyt-FY9-1280.png)

## 2. Mikä on sekavaa ja miksi

1. **Luvut tulevat kuudennen lohkon jälkeen.** Kurssisivun tehtävä on viedä opiskelija oppituntiin, mutta lukujen
   luettelo alkaa 1 044 px:ssä (1280) ja 1 416 px:ssä (360, 2,0 ruutua). Ensimmäisellä ruudulla ei ole yhtään lukua,
   puhelimella ei edes Valmentaja-laattaa kokonaan.
2. **Seitsemän eri asiaa ennen sisältöä.** Pääpainike, kolme pikavalintaa, Valmentaja, suunnitelma, Tietoa,
   edistyminen ja itsearvio kilpailevat samasta huomiosta; mikään niistä ei ole selvästi "tämä ensin". Yksi
   pääpainike (*Tee lähtötasotesti*) on selkeä, mutta heti sen alla kolme samanarvoista pikavalintaa on neljä
   painiketta; puhelimella ne vievät neljä riviä (343–554 px).
3. **Eri asioiden ulkoasu vaihtelee.** Valmentaja on kuvallinen laatta, *Oma lukusuunnitelma* pelkkä alleviivattu
   linkki, *Tietoa opintojaksosta* nuoli-yhteenveto ja edistyminen/itsearvio kaksi suurta valkoista laatikkoa. Kolme
   eri tyyliä ja kuusi eri kokoa peräkkäin; mikä on painike, mikä sisältö, ei näy.
4. **Valmentaja-laatta on kuvalle varattu mutta ainoana.** Se on 160 px (1280) / 150 px (360) korkea ja vasemmalla
   puolikkaalla, oikea puoli tyhjä; saman levyiset luku­kortit ovat kolmen rivissä. Yksi laatta yksin näyttää
   unohtuneelta.
5. **Edistyminen on pitkä ja tyhjä ensikäynnillä.** *Oma eteneminen* kertoo nollatilassa selitystekstin ("Käyrä alkaa
   …") ja itsearvion 45 tyhjää ruutua; puhelimella 509 px, eli 0,7 ruutua sisältöä, jota ei vielä ole.
6. **Sivun loppu on toista sivua.** YO-sekoitin, tavoitteet ja *Valmistaudu jo nyt* tulevat lukujen jälkeen ja sivu
   jatkuu vielä 1 000 px (1280) / 1 700 px (360); lukija ei tiedä, mitä alhaalla on, ja *YO-sekoitin* on sekä
   pikavalinta ylhäällä (*Valitse yo-tyylinen tehtävä*) että otsikko alhaalla.
7. **Lukujen kortit ovat suuria.** 16 korttia 3–4 rivissä, kuva 150 px; 7 aihetta vievät 1 710 px (1280) / 2 316 px
   (360). Kuva auttaa tunnistamaan luvun, mutta lukujen luettelo on yksin 45 % sivusta.

Se, mikä toimii: yksi vihreä pääpainike, lukujen aiheryhmät (1–7) ja kuvat. Näitä ei kannata muuttaa.

## 3. Mockupit

Rakennettu nykyisestä sivusta järjestämällä lohkot uudelleen (DOM:ssa, ei uusia tekstejä). Kuvat ovat vain
havainnollistusta, ei toteutus.

**A: järjestys.** Otsikko → pääpainike ja pikavalinnat → *Valmentaja* yhtenä rivinä, *Oma lukusuunnitelma* sen alla
(B 184) → **Luvut ja oppitunnit** → *Oma eteneminen/Oma itsearvio* → *Tietoa opintojaksosta* → YO-sekoitin,
tavoitteet, valmistaudu. Kortit ennallaan.

**B: A + tiiviit luvut.** Kortit riveiksi (pikkukuva 64 × 48 vasemmalla), kaksi saraketta 900 px:stä ylöspäin,
*Miksi*-lause piilossa.

| | Nyt | A | B |
|---|---|---|---|
| Luvut alkavat, 1280 px | 1 044 | **575** | **575** |
| Luvut alkavat, 360 px | 1 416 | **740** (ei ensimmäisellä ruudulla) | 740 |
| Sivun korkeus 1280 | 3 765 | 3 640 | **3 294** |
| Sivun korkeus 360 | 5 131 | **5 013** | 5 578 (kasvaa: yksi sarake ja rivit) |
| Luvut näkyvät 1280:n ensimmäisellä ruudulla | ei | otsikko ja ensimmäiset kortit | otsikko ja ensimmäinen aihe |

Kuvat: A [1280](2026-12-07-fy9-kurssisivu-selvitys/mockup-a-1280.png) · [360](2026-12-07-fy9-kurssisivu-selvitys/mockup-a-360.png) ·
B [1280](2026-12-07-fy9-kurssisivu-selvitys/mockup-b-1280.png) · [360](2026-12-07-fy9-kurssisivu-selvitys/mockup-b-360.png) ·
ensimmäiset ruudut: `mockup-{a,b}-{1280,360}-ensimmainen-ruutu.png` samassa kansiossa.

![B, ensimmäinen ruutu 1280](2026-12-07-fy9-kurssisivu-selvitys/mockup-b-1280-ensimmainen-ruutu.png)

Havainnot: pelkkä järjestyksen vaihto (A) siirtää lukuluettelon 469 px (1280) ja 676 px (360) ylemmäs ja on
pienin muutos. B säästää tilaa vain leveällä näytöllä; puhelimella rivikortit kasvattavat sivua, joten B:n rivit
olisivat puhelimella huonompi kuin nykyiset kortit. Puhelimella ensimmäisen ruudun hallitsevat edelleen neljä
painiketta (343–554 px): luvut tulevat näkyviin vasta kun ne on kierretty.

## 4. Suhde kohtiin 66 ja 33

- **Kohta 33 (FY09:n opiskelijanäkymä).** 33.1 (#903) rakensi nykyisen yläosan: pääpainike, kolme reittiä, *Tietoa
  opintojaksosta*. **B 184**: ei uusia kortteja, *Oma lukusuunnitelma* yhtenä rivinä Valmentajan alle. A ja B
  noudattavat sitä: Valmentaja on rivi ja suunnitelma sen alla, mitään korttia ei lisätä. 33.1:n sääntö "puhelimella
  pääpainike ennen esittelytekstiä" säilyy (pääpainike on edelleen ensimmäinen).
- **Kohta 66 (Bento 3, 66.2 moduulisivut laattatyyliin).** 66.2 muuttaa "moduulisivujen" pintaa (`build.py`
  cardgrid, `site.css`) FY1, FY5, FY9 ja FY10 -sivuilla ja tekee luvun avauskuvan tiedostoksi. FY9.html on yksi näistä,
  joten **kurssisivun asettelumuutos (A tai B) kannattaa tehdä samassa jaetussa vaiheessa kuin 66.2 tai heti sen
  jälkeen**: muuten `site.css` ja `test_home.py` muuttuvat kahdesti ja kuvat hyväksytään kahdesti. Päällekkäisyys:
  B:n rivikortit ovat 66.2:n laattatyylin kanssa ristiriidassa, jos laatat ovat suuria kuvallisia. A ei kosketa
  korttien ulkoasua, joten se sopii 66.2:n kanssa kummassakin järjestyksessä. Kaikki nämä ovat jaettuja tiedostoja
  (sääntö 3: yksin ja ensin), eivät sisältöä.
- Kohta 67 (tunnistuskaavio) ei kosketa kurssisivua.

## 5. Kysymykset opettajalle

**K1. Mikä tulee ensin kurssisivulla lukijalle?**
- A) Pääpainike ja pikavalinnat, sitten luvut (**suositus**; Valmentaja ja suunnitelma yhdellä rivillä pikavalintojen
  ja lukujen välissä).
- B) Luvut heti otsikon jälkeen; pääpainike ja pikavalinnat luvuista oikealle (leveällä näytöllä) tai niiden alle.
- C) Nykyinen järjestys, vain lohkot siistitään.

**K2. Mihin *Oma eteneminen* ja *Oma itsearvio* menevät?**
- A) Lukujen alle (**suositus**: ne kertovat jo tehdystä, ja ensikäynnillä ne ovat tyhjät).
- B) Pysyvät lukujen yllä mutta suljettuun yhteenvetoon, jossa on yksi rivi (esim. "0/136").
- C) Nykyinen paikka.

**K3. Pikavalinnat (kolme painiketta pääpainikkeen alla).**
- A) Pidetään kolme, mutta puhelimella kaksi sarakkeessa/rivissä, ettei ne vie neljää riviä (**suositus**; jaettu CSS,
  ei uutta tekstiä).
- B) Vain pääpainike ja *Valitse yo-tyylinen tehtävä*/*Tee minikoe* siirtyvät YO-sekoittimen alle.
- C) Ennallaan.

**K4. Lukujen kortit.**
- A) Ennallaan (kuvakortit; **suositus**, koska 66.2 päivittää niiden ilmeen joka tapauksessa).
- B) Tiiviit rivit leveällä näytöllä (B-mockup), kortit puhelimella.
- C) Tiiviit rivit kaikilla leveyksillä (puhelimella sivu kasvaa, ei suositella).

**K5. Sivun loppu (YO-sekoitin, *Opintojaksolla opit*, *Valmistaudu jo nyt*).**
- A) Ennallaan lukujen alla (**suositus**).
- B) *Opintojaksolla opit* ja *Valmistaudu jo nyt* suljettuun *Tietoa opintojaksosta* -kohtaan (poistaa yhden
  otsikkotason, mutta *Valmistaudu jo nyt* -linkit piiloutuvat).
- C) Poistetaan *Valmistaudu jo nyt* (vaatii opettajan sisältöpäätöksen).

**K6. Toteutus.**
- A) Yksi jaettu PR yhdessä 66.2:n kanssa (**suositus**).
- B) Oma PR heti ennen 66.2:ta (kuvat kahdesti).
- C) Oma PR 66.2:n jälkeen.

**Suositus yhteensä:** K1 A, K2 A, K3 A, K4 A, K5 A, K6 A: eli mockup A tai kurssisivun uusi järjestys (lukuluettelo
nousee 1 044 → noin 575 px (1280) ja 1 416 → 740 px (360)), kortit ennallaan, ja toteutus osana 66.2:ta. Vastausten
jälkeen koordinaattori kirjaa toteutuskohdat 68.1– (jaettu: `build.py`, `site.css`, `test_home.py`); ennen sitä
mitään ei toteuteta.

## 6. Päätökset 2026-12-07: K1–K6 A (B 319)

Opettaja vastasi koordinaattorin chatissa sanatarkasti "A" kysymysten K1–K6 esitykseen ("kaikki A tai poikkeukset");
koordinaattori välitti vastauksen ja kirjaa B 319:n mainiin `docs/hyvaksynnat.md`:hen omalla md-PR:llään (tämä
kirjaus on koordinaattorin ilmoitus, ei itse hyväksyntä). Päätökset: K1 A, K2 A, K3 A, K4 A, K5 A, K6 A. Toteutus
tehdään jaettuna PR:nä kohdan 66.2 kanssa; mockup A:n kuvat hyväksytään opettajalla ennen yhdistämistä kuten
66.2:ssa.
