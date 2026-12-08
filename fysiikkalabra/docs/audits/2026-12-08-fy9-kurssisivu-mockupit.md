# FY9:n kurssisivu: kolme uutta mockupia C, D ja E (2026-12-08)

Koordinaattorin pyyntö (opettaja haluaa nähdä eri mockupit; A ja B eivät riittäneet). Jatkoa selvitykselle
`2026-12-07-fy9-kurssisivu-selvitys.md` (nykytila: sivu 3 765 px / 5 131 px, luvut alkavat y = 1 044 / 1 416).
**Vain docs, ei muutoksia sivuun, templateihin tai site-tiedostoihin.** Mockupit on tehty järjestämällä nykyisen
`FY9.html`:n lohkot uudelleen selaimessa (kuvat kansiossa `2026-12-08-fy9-kurssisivu-mockupit/`). Kaikissa on:
Käsitetakomo-linkki (B 321), Valmentaja, *Oma lukusuunnitelma*, *Oma eteneminen / Oma itsearvio*, pikavalinnat,
pienet kuvat (C ja E: ei, D: laatoissa), 360 ja 1280 px. Tekstit ovat nykyisiä; ainoa uusi teksti on E:n
hakukentän "Hae lukua tai aihetta" (merkitty kuvassa, vaatii opettajan luvan).

Sivun korkeus: nyt 3 765 / 5 131 px; A 3 640 / 5 013; B 3 294 / 5 578.

## C: yksi "Jatka" -hero, luvut kokoontaitettuina moduuleittain
Pääpainike, pikavalinnat, Valmentaja, suunnitelma ja Käsitetakomo yhdessä korostetussa laatikossa; seitsemän aihetta
kokoontaitettuina (ensimmäinen auki), Oma eteneminen ja loput lukujen alla. **1280: 2 587 px · 360: 3 509 px.**
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c-360.png) ·
ensimmäiset ruudut: `mockup-c-1280-ensimmainen-ruutu.png`, `mockup-c-360-ensimmainen-ruutu.png`.
- + Lyhin sivu (−31 % / −32 %); kaikki aiheet yhdellä silmäyksellä; selkeä "tästä alkaa" -paikka.
- − Luvut piilossa napautuksen takana (lukuja ei näe ennen avaamista); kuvat pois, joten luvun tunnistaminen kuvasta häviää.
- − Hero on yksi suuri laatikko samoja painikkeita: toimii vain jos Valmentajan "Jatka"-rivi (jo olemassa) näytetään siinä.

## D: suuret kuvalaatat, pikavalinnat sivupalkissa (leveällä)
1024 px:stä ylöspäin vasen sivupalkki (pääpainike, pikavalinnat, Valmentaja, suunnitelma, Käsitetakomo, sticky), oikealla
luvut kuvallisina laattoina aiheittain (66.2:n laattatyyli); kapeassa näytössä sivupalkki ensin, laatat kahdessa
sarakkeessa. **1280: 3 406 px · 360: 5 386 px.**
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-d-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-d-360.png) ·
`mockup-d-1280-ensimmainen-ruutu.png`, `mockup-d-360-ensimmainen-ruutu.png`.
- + Luvut ja kuvat näkyvät heti ensimmäisellä ruudulla (1280: kolme ensimmäistä laattaa), toiminnot aina käden ulottuvilla.
- − Puhelimella ei hyötyä sivupalkista: sivu on lähes yhtä pitkä kuin nyt (5 386 vs. 5 131 px).
- − Sivupalkki on uusi asettelu (jaettu CSS) ja sidottu 66.2:n laattatyyliin; leveällä sivu pitenee nykyisestä (3 406 vs. 3 765: lyhyempi, mutta B:tä pidempi).

## E: minimalistinen: haku + Valmentaja + luettelo
Hakukenttä, Valmentaja-rivi pääpainikkeella, yksi rivi linkkejä (suunnitelma, Käsitetakomo, pikavalinnat), luvut
tekstiluettelona ilman kuvia (kaksi saraketta leveällä), Oma eteneminen ja itsearvio suljettuna. **1280: 3 216 px ·
360: 3 828 px.** [1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-e-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-e-360.png) ·
`mockup-e-1280-ensimmainen-ruutu.png`, `mockup-e-360-ensimmainen-ruutu.png`.
- + Hyvin selkeä ja nopea; kaikki 16 lukua listana ilman kovinkaan paljon vieritystä (−25 % puhelimella).
- − Hakukenttä on uusi toiminto ja uusi teksti (ja haun koodi), ja 16 luvun luettelossa haku on tarpeeton.
- − Luvut ilman kuvia: sivu on vähemmän "Bento" kuin etusivu (66), kuvat ovat jo osa kurssin ilmettä.

## Vertailu ja suositus
| | Luvut alkavat 1280 / 360 | Sivu 1280 / 360 | Kuvat | Uutta |
|---|---|---|---|---|
| Nyt | 1 044 / 1 416 | 3 765 / 5 131 | kyllä | – |
| A | 575 / 740 | 3 640 / 5 013 | kyllä | – |
| B | 575 / 740 | 3 294 / 5 578 | pieniä | – |
| C | ~570 / ~470 (kokoontaitettu) | 2 587 / 3 509 | ei | hero (olemassa olevilla teksteillä) |
| D | 280 / ~700 | 3 406 / 5 386 | suuria | sivupalkki |
| E | ~480 / ~700 | 3 216 / 3 828 | ei | haku (uusi teksti) |

Suositus: **C leveällä ja puhelimella** on lyhin ja ainoa, joka parantaa puhelinta selvästi; kuvat voi säilyttää
pieninä kuvakkeina aiheen otsikon vieressä (toteutuksessa). D, jos opettaja arvostaa kuvia ennen kaikkea ja haluaa
66.2:n laattatyylin; E vain jos haku halutaan muutenkin. Luvut mitattu y-koordinaatteina kuvista; C:n ja D:n 360 px
-arvot ovat likimääräisiä. Mockupit eivät ole toteutus: pikavalintojen toiminta, tallennettu tila ("Jatka kertausta")
ja kapeat asettelut tehdään jaetussa PR:ssä 66.2:n kanssa (K6 A).

## C2: C kuvakkeilla (opettajan pyyntö "Piirrä C kuvakkeilla")
Sama rakenne kuin C. Kuvakkeet ovat sivuston **olemassa olevaa kuvakesarjaa**: Näin opiskelet -sivun viivakuvakkeet
(`build.py` `STUDY_ICONS`, 24 × 24, viiva 1,7, väri tekstin mukaan, `aria-hidden`), ei yhtään uutta piirrettyä; jokaisen
vieressä on sen oma teksti (ei tekstittömiä painikkeita, joten aria-labelia ei tarvita). Moduulirivien kuvakkeet ovat
`module-icons/`-kuvakkeet.

| Kohta | Kuvake |
|---|---|
| Tee lähtötasotesti (hero) | `tarkista` (ympyrä + valintamerkki) |
| Kertaa aihetta | `theory` (kirja) |
| Valitse yo-tyylinen tehtävä | `draw` (kynä) |
| Tee minikoe | `recall` (näyttö + kysymysmerkki) |
| Valmentaja | `graph` (kuvaaja) |
| Oma lukusuunnitelma | `spaced` (kalenteri) |
| Käsitetakomo | `mix` (sekoitus) |
| C2b: aiheet 1–6 | moduulikuvake aiheen opintojakson mukaan: 1 FY1, 2 FY3, 3 FY4, 4 FY5, 5 FY6, 6 FY8 (`fy9-index`in `course`) |
| C2b: 7 Harjoituskoe | `sovella` |

- **C2a: kuvakkeet vain hero-painikkeessa, pikavalinnoissa ja linkkirivillä.** 1280: 2 638 px · 360: 3 631 px.
  [1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c2a-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c2a-360.png) ·
  `mockup-c2a-1280-ensimmainen-ruutu.png`, `mockup-c2a-360-ensimmainen-ruutu.png`.
  + Kuvakkeet auttavat erottamaan painikkeet nopeasti, sivu ei kasva (+122 px puhelimella C:hen verrattuna). − Aiheet ovat edelleen vain tekstiä.
- **C2b: lisäksi aiherivien alussa.** 1280: 2 644 px · 360: 3 713 px.
  [1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c2b-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c2b-360.png) ·
  `mockup-c2b-1280-ensimmainen-ruutu.png`, `mockup-c2b-360-ensimmainen-ruutu.png`.
  + Kuvake palauttaa kuvat suljettujen aiheiden riveille. − Moduulikuvakkeet ovat kurssien (FY1–FY8) kuvakkeita eivätkä
  aiheiden: aihe 2 *Energia ja lämpö* saa FY3:n lämpömittarin, mutta *Liike ja vuorovaikutus* FY4:n kuvakkeen, ja
  vastaavuus on sovittu `fy9-index`in perusteella, joten sen oikeellisuus pitää tarkistaa opettajalla; aihe 1 *Koe* ei
  ole mikään moduuli (FY1:n kuvake). Siksi **suositus: C2a**, tai C2b vasta kun aiheiden kuvakkeet on hyväksytty.

## C3: aiheille omat kuvakkeet, isommat hero- ja pikavalintakuvakkeet (opettaja: "Kuvakkeet puuttuu")
Kuvakkeet piirretty sivuston `module-icons/`-kuvakkeiden kielellä: 48 × 48, pyöristetty vaalea pohja (`#fffdf8`, reuna
`#e3dccb`), ääriviivat `#1a4b2e` (viiva 2,75), korostus ruoste `#b85f2a`; ei tekstiä kuvakkeessa, väri ei kanna tietoa
yksin (jokaisen vieressä aiheen nimi), `<title>` kussakin. Tiedostot: `2026-12-08-fy9-kurssisivu-mockupit/aiheikonit/*.svg`.
**Opettajan hyväksyttäväksi (aihe → kuvake):**

| Aihe (sivulla) | Kuvake | Tiedosto |
|---|---|---|
| 1 · Koe ja kokeellisuus | koepaperi ja nouseva kuvaaja | `koe.svg` |
| 2 · Energia ja lämpö | liekki | `energia-lampo.svg` |
| 3 · Liike ja vuorovaikutus | kappale ja voimanuoli | `liike.svg` |
| 4 · Värähtely ja aallot | siniaalto | `aallot.svg` |
| 5 · Sähkö ja magnetismi | hevosenkenkämagneetti ja salama | `sahko-magnetismi.svg` |
| 6 · Moderni fysiikka | atomi | `moderni.svg` |
| 7 · Harjoituskoe | sekuntikello | `harjoituskoe.svg` |

Sivun kuusi aihetta ja yksi koe-aihe ovat aiheryhmiä (16 oppituntia); jos opettaja haluaa kuvakkeen jokaiselle 16
oppitunnille (esim. lämpö, kaasut, voimat, ympyräliike, sähkökenttä, tasavirta, magnetismi ja valo erikseen), ne
piirretään samalla tyylillä hyväksynnän jälkeen.

- **1280 px:** seitsemän aihelaattaa neljässä sarakkeessa, kuvake **96 px**, aiheen nimi, oppituntien määrä ja
  aiheen oppitunnit listana laatassa (ei kokoontaitettua: kaikki näkyy). Sivu **2 818 px**.
- **360 px:** aiherivit kokoontaitettuina, kuvake **48 px** rivin alussa, ensimmäinen aihe auki. Sivu **3 834 px**.
- **Hero ja pikavalinnat:** kuvakkeet 34 px (hero-painike) ja 30 px (pikavalinnat), teksti 18 px, linkkirivin kuvakkeet
  28 px (C2:ssa 20–22 px).
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c3-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c3-360.png) ·
`mockup-c3-1280-ensimmainen-ruutu.png`, `mockup-c3-360-ensimmainen-ruutu.png`.
- + Aiheet tunnistaa kuvasta; kaikki oppitunnit näkyvät leveällä ilman avaamista; sama kuvakekieli kuin etusivun laatoissa.
- − Seitsemän uutta SVG:tä (kuvahyväksyntä, `figsize`/`svgids`-tarkistukset toteutuksessa); puhelimella hero vie noin
  yhden ruudun, koska isommat painikkeet vievät tilaa.

## C4: aihekuvakkeet vaihtoehto A (opettajan valinta): olemassa olevat kurssikuvakkeet, uusi vain ilman kurssia
Opettaja valitsi vaihtoehdon A: etusivun kurssikuvakkeet (`module-icons/fy1…fy8.svg`) aiheille, jotka vastaavat selvästi
yhtä kurssia; uusi kuvake vain aiheille ilman kurssia. Vastaavuus aiheen sisällöstä ja `fy9-index`in `course`-kentästä
(kurssien nimet `curriculum.json`ista):

| Aihe (sivulla) | Yksiköiden kurssi (`course`) | Kuvake | Uusi? |
|---|---|---|---|
| 1 · Koe ja kokeellisuus | koe: ei kurssia; mittaaminen ja kokeellisuus: FY1 | `koe.svg` (koepaperi ja kuvaaja, C3:sta) | **uusi, hyväksyttävä** |
| 2 · Energia ja lämpö | energia FY2; lämpö ja kaasut FY3 | **FY3** *Energia ja lämpö* (lämpömittari) | ei |
| 3 · Liike ja vuorovaikutus | liike, voimat, säilymislait FY4; ympyräliike FY5 | **FY4** *Voima ja liike* (kappale ja voima) | ei |
| 4 · Värähtely ja aallot | aallot FY5 | **FY5** *Jaksollinen liike ja aallot* (jousivärähtelijä) | ei |
| 5 · Sähkö ja magnetismi | tasavirta ja sähkökenttä FY6; magnetismi ja valo FY7 | `sahko-magnetismi.svg` (magneetti ja salama, C3:sta) | **uusi, hyväksyttävä**: aihe kattaa kaksi kurssia (FY6 *Sähkö*, FY7 *Sähkömagnetismi ja valo*), joten yhtä ei voi valita; vaihtoehto: FY6:n virtapiiri |
| 6 · Moderni fysiikka | moderni FY8 | **FY8** *Aine, säteily ja kvantittuminen* (atomiydin) | ei |
| 7 · Harjoituskoe | ei kurssia | `harjoituskoe.svg` (sekuntikello, C3:sta) | **uusi, hyväksyttävä** |

Uusia kuvakkeita on siis kolme (koe, sähkö ja magnetismi, harjoituskoe); neljä on olemassa olevia. Asettelu on C3:n
(1280: neljä aihelaattaa riviä kohti, kuvake 96 px, oppitunnit listana; 360: kokoontaitetut rivit, kuvake 48 px;
hero ja pikavalinnat isoilla kuvakkeilla). Sivu **1280: 2 818 px · 360: 3 834 px**.
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c4-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c4-360.png) ·
`mockup-c4-1280-ensimmainen-ruutu.png`, `mockup-c4-360-ensimmainen-ruutu.png`.
- + Neljä aihetta saa saman kuvakkeen kuin etusivun kurssilaatta, joten kuvat ovat tuttuja ja uusia piirroksia on vain kolme.
- − Aihe 3 (*Liike ja vuorovaikutus*) sisältää myös ympyräliikkeen (FY5), mutta saa FY4:n kuvakkeen; aihe 5 ei saa kurssikuvaketta.

## C5: tiiviimpi C4 (opettajan palaute: painikkeet yhdelle riville, "Valmentaja" kerran, kuvakkeet pienemmiksi)
Opettaja C4:stä: "laita useampi kuvake samalle riville, turhan monessa kohtaa lukee valmentaja. Laita s.e. ikonit ovat
pienemmät, nyt ne vievät turhan paljon tilaa." Kuvakevalinnat ennallaan (kurssikuvakkeet FY3, FY4, FY5, FY8; uudet:
koe, Sähkö ja magnetismi, harjoituskoe, katso C4).
1. **Painikkeet yhdelle riville (1280 px):** *Tee lähtötasotesti* (täytetty, ensin) + *Kertaa aihetta* + *Valitse
   yo-tyylinen tehtävä* + *Tee minikoe* + *Käsitetakomo* yhdellä rivillä; linkit *Valmentaja* ja *Oma lukusuunnitelma*
   omalla rivillään saman laatikon sisällä. Puhelimella rivitys sallittu. Kuvakkeet 20–22 px, painikkeiden tekstit 16–17 px.
2. **"Valmentaja" vain kerran:** poistettu yläotsikko "FY9 · Valmentaja"; jäljelle jää linkki *Valmentaja* linkkirivillä
   (siitä pääsee Valmentaja-sivulle, `FY9-valmentaja.html`; mitään polkua ei poistu). C4:ssä sana oli kaksi kertaa
   (yläotsikko ja linkki); C5:ssä yksi. (Nykyisellä sivulla sana on laatassa; kurssisivun piilotettu "Tänään"-rivi
   käyttää samaa linkkiä vasta kun laitteella on näyttöä.)
3. **Aihekuvakkeet pieniksi:** 1280 px 36 px, 360 px 32 px (C4: 96 / 48 px); laatassa kuvake otsikon vieressä
   (ei sen yläpuolella), oppituntilista 14 px.

Sivu **1280: 2 356 px · 360: 3 664 px** (C4: 2 818 / 3 834). 1280 px:n ensimmäisellä ruudulla näkyy koko ensimmäinen
laattarivi (4 aihetta ja niiden oppitunnit) ja toisen rivin otsikot (aiheet 5–7); toisen rivin oppituntilistat jäävät
ruudun alareunan alle (tavoite "vähintään kaksi riviä" täyttyy otsikkotasolla, ei listoineen).
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c5-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c5-360.png) ·
`mockup-c5-1280-ensimmainen-ruutu.png`, `mockup-c5-360-ensimmainen-ruutu.png`.
- + Sivu lyhin tähän asti ja kaikki painikkeet yhdellä silmäyksellä; kuvakkeet tukevat tekstiä eivätkä hallitse.
- − 36 px:n kurssikuvakkeet ovat pieniä (hienot yksityiskohdat, kuten jousi ja käyrä FY5:ssä, eivät erotu); jos
  opettaja haluaa suuremmat, 48 px on kompromissi (sivu noin 2 450 px).

## C6: erikokoiset laatat ja yo-kokeen aihejakauman donitsi (opettajan palaute C5:stä)
Opettaja: "kortit voivat olla erikokoisia. etusivulla voisi näkyä se ympyrädiagrammi aiheiden jaosta yo-kokeessa. sellainen
jonka silmäyksellä hahmottaa." ("etusivulla" = FY9:n kurssisivu.) Pohja C5; painikerivi, yksi *Valmentaja* ja pienet
kuvakkeet (36 / 32 px; kuvakevalinnat C4:n) ennallaan.

**Laatat (1280 px, 4 saraketta):** leveys oppituntien määrän mukaan, ei aukkoja rivien päissä: rivi 1 donitsi (2 saraketta) +
aihe 1 + aihe 2; rivi 2 aihe 3 (4 oppituntia, 2 saraketta) + aihe 4 + aihe 5; rivi 3 aiheet 6 ja 7 (1 oppitunti, kumpikin
2 saraketta, matala). Puhelimella (360 px): donitsi hero-laatikon alla, sitten kokoontaitetut aiherivit kuten C5:ssä.
Sivu **1280: 2 425 px · 360: 4 024 px**.
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c6-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c6-360.png) ·
`mockup-c6-1280-ensimmainen-ruutu.png`, `mockup-c6-360-ensimmainen-ruutu.png`.

**Donitsi (SVG):** kahdeksan kaarta FY1–FY8 myötäpäivään kello 12:sta, keskellä "160 tehtävää"; selite ruutuina
(väri + moduulin tunnus + osuus), joten väri ei ole ainoa tieto. Värit sivuston kuvapaletista (`#7d9a86`, `#d9b26a`, `#b85f2a`,
`#1a4b2e`, `#2f74b5`, `#a9d1f0`, `#a97a35`, `#dfe6d5`; ohuet ääriviivat vaaleille). `role="img"` ja `aria-label`.

**Data (ei keksittyjä lukuja):** opettajan antama yo-kokeen jakauma, jonka
`docs/audits/2026-12-02-yo-fysiikka-luokittelu-tarkistus.md` §6 kirjaa sarakkeeseen "Opettaja (160)": yo-fysiikan kokeiden
K2019–S2026 yhteensä 160 tehtävää, **kukin tehtävä yhdelle päämoduulille** (luokittelu päämoduulin mukaan).

| FY1 | FY2 | FY3 | FY4 | FY5 | FY6 | FY7 | FY8 | Yht. |
|---|---|---|---|---|---|---|---|---|
| 4 (2,5 %) | 9 (5,6 %) | 24 (15,0 %) | 25 (15,6 %) | 27 (16,9 %) | 22 (13,8 %) | 24 (15,0 %) | 25 (15,6 %) | 160 |

Ei käytetty: sivuston omien tehtävien jakaumaa (`2026-12-06-yo-vastaavuus-suunnitelma.md` "Jakauma nyt": FY1 25 %, FY4 20 %
jne.; se on eri asia, laskettu moduulimerkinnöistä ja jonka FY1-osuus on vääristynyt) eikä 52 tehtävän otosta. Yo-tehtäviä
ei kopioitu eikä kirjattu: vain luvut. **Mitä puuttuu:** repossa on vain jakauma (kuten §6:n rajaus sanoo: tehtäväkohtaista
luokittelua ei ole), joten (a) lähteen tarkkaa mittausajankohtaa ja sitä, onko jakauma päämoduulin vai kaikkien
moduulien mukaan, ei voi tarkistaa muualta kuin §6:sta ("yhdestä pääkurssista per tehtävä", suunnitelman kohta 1.3), ja
(b) opettajan vahvistus, että donitsi saa kertoa 160 tehtävästä ja kokeista K2019–S2026 julkisella sivulla.

**Uudet tekstit (vain mockupissa, merkitty "UUSI TEKSTI", vaativat opettajan luvan):** otsikko "Yo-kokeen tehtävät aiheittain",
keskitekstit "160 / tehtävää", lähderivi ("Lähde: yo-fysiikan kokeet K2019–S2026 …"), `aria-label`. Toteutuksessa lähderivin voi
jättää pois tai lyhentää; taulukon tiedot ovat staattisia, ei laskentaa eikä pyyntöjä.
- + Aiheiden painotus ja oppituntien määrä näkyvät yhdellä silmäyksellä; laatat eivät jätä tyhjiä paikkoja.
- − Donitsi on kurssisivun ainoa lukuihin perustuva kuva ja se vaatii oman uuden komponentin (jaettu: `build.py`, `site.css`,
  testi) sekä lähdetekstin päätöksen; FY1 ja FY2 jäävät pieniksi kaariksi (2,5 % ja 5,6 %), joten niiden värit
  erottuvat vain selitteestä.

## C7: C6 + tiivistetty sivun loppu (opettajan palaute: "layout on muuten hyvä mutta voiko tätä tiivistää?")
Opettaja katsoi sivun loppuosaa (360 px): *Tietoa opintojaksosta*, YO-sekoitin, *Opintojaksolla opit*, *Valmistaudu jo nyt*.
**Päätöksen K5 ("sivun loppu ennallaan", B 319) kumoutuu opettajan uudella pyynnöllä** tämän mockupin osalta; kirjataan
`tyojono.md`:hen kun opettaja valitsee C7:n. Pohja C6 (erikokoiset laatat, donitsi, painikerivi, yksi *Valmentaja*).

Tiivistys (ei yhtään uutta tekstiä; kaikki tavoitteet säilyvät):
1. **YO-sekoitin:** oma osio (otsikko, kuvausrivi, linkki) pois; linkki *YO-sekoitin* (nykyinen teksti) on kuudes painike
   painikerivillä, kuvake `sovella`. (Kuvausrivi "Kertaustuntien ja moduulien kaikki … yhdellä sivulla" jää pois.)
2. **Tietoa opintojaksosta, Opintojaksolla opit ja Valmistaudu jo nyt yhdessä suljetussa osiossa**, jonka otsikko on
   nykyinen *Tietoa opintojaksosta*. Auki: nykyinen esittelyteksti, *Opintojaksolla opit* tiiviinä luettelona (kaksi
   saraketta 768 px:stä ylöspäin, 15 px, pienet välit), *Valmistaudu jo nyt* kahtena chippinä vierekkäin (kuvausrivi on
   chipin `title`-tekstinä; puhelimella kuvausta ei näy).
3. Oma eteneminen ja Oma itsearvio ennallaan (suljettavissa jo nykyisellä *Näytä edistyminen* -rivillä).

| | C6 | C7 | Ero |
|---|---|---|---|
| Sivu 1280 px | 2 425 | **1 722** (1 722 + auki 2 342) | −703 px (0,88 ruutua à 800) |
| Sivu 360 px | 4 024 | **2 986** (auki 4 186) | −1 038 px (1,40 ruutua à 740) |
| Loppu "Näytä edistyminen" -rivistä sivun loppuun, 1280 | 1 387 | **630** | −757 px |
| Loppu, 360 | 2 020 | **928** | −1 092 px |

Kuvat: [1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c7-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c7-360.png) ·
sivun loppu erikseen suljettuna: [1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c7-1280-loppu.png) ·
[360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c7-360-loppu.png) ·
auki: [1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c7-1280-loppu-auki.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c7-360-loppu-auki.png) ·
vertailuksi C6:n loppu: `mockup-c6-1280-loppu.png`, `mockup-c6-360-loppu.png`; ensimmäiset ruudut `mockup-c7-…-ensimmainen-ruutu.png`.

**Mitä jätin pois:** (a) *Valmistaudu jo nyt* -linkkien kuvausrivit näkyvät vain `title`-tekstinä (puhelimessa ei lainkaan),
koska ehdotuksessa kuvaus sai poistua; (b) en jättänyt *Opintojaksolla opit* -osiota näkyviin kaksisarakkeisena
(vaihtoehto: sivu +120 px leveällä, +210 px puhelimella). Kompromissi: tavoitteet ovat yhden napautuksen takana.
- + Sivu lyhenee 0,9–1,4 ruutua; ei yhtään uutta tekstiä; YO-sekoittimeen pääsee yhdellä painalluksella.
- − Opintojakson tavoitteet ja *Valmistaudu jo nyt* -linkit piilossa, kunnes osio avataan (K5 A:n peruste oli näkyvyys); auki
  sivu on lähes yhtä pitkä kuin C6 (4 186 px puhelimella), joten säästö riippuu siitä, että osio on oletuksena kiinni.

## C8: C7 + järkevämpi *Oma itsearvio* (opettaja: "tämä pitää saada järkevämmäksi. portaat vievät kauheasti tilaa.")
**Mikä osio on (`templates/omaarvio.js`):** itsearvioinnin lukuruudukko, "osaamisen sormenjälki". Sarakkeet ovat kurssin 15
lukua, rivit luvun itsearviointiväitteet (1–3), ja jokainen ruutu on yhden väitteen oma arvio (tasot a–d ja x, selaimen
avaimessa `ruukkilabra:itsearvio:<luku>`, ei lähetetä mihinkään); ruudun `title` kertoo luvun, väitteen ja tason. Ruudukon
yllä on aiheiden nimet viivoin sarakkeiden päällä; kun nimi ei mahdu omiin sarakkeisiinsa (aiheet, joissa on 1–2 lukua),
koodi vaihtaa nimet **portaikoksi**, yksi rivi per aihe, ja juuri se vie tilan (6 riviä nimiä). Mockupit muuttavat vain
asettelua: toiminta, tallennus, `aria-label`, solujen `title` ja värit ovat ennallaan. Uusia tekstejä ei ole (c:n
yhteenveto käyttää nykyistä merkkijonoa "n/m väitettä arvioitu", joka on nyt vain `visually-hidden`; "·" on uusi merkki).

Osion korkeus (px, osio kuvassa; C7:ssä oleva osio mitattu samalla tavalla):

| | Nyt (portaat) | **a** väripalkit + kuvakkeet | **b** ryhmitelty pikkukartta | **c** suljettu yhteenveto |
|---|---|---|---|---|
| 1280 px | 324 | **247** (−77) | 298 (−26) | **53** suljettuna / 212 auki |
| 360 px | 278 | **201** (−77) | 392 (+114) | **80** suljettuna / 198 auki |

- **a: aiheen palkki ja kuvake sarakkeiden päällä, ei portaita.** Yksi rivi: jokaisen aiheen kohdalla sen lukujen
  levyinen palkki (vuorotellen tumma ja vaalea vihreä, jotta vierekkäiset erottuvat) ja sen yllä aiheen kuvake 26 px
  (C4:n valinta: koe, FY3, FY4, FY5, Sähkö ja magnetismi, FY8). Nimi on kuvakkeen `title` ja ruudukon `aria-label`issa;
  nimiä ei näytetä. + Ruudukko ennallaan, sarakkeet luettavissa (1–15), −77 px. − Aihe tunnistetaan kuvakkeesta, ei sanasta
  (nimi vain hiirellä).
  [1280](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8a-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8a-360.png)
- **b: ryhmitelty pikkukartta.** Rivi per aihe: kuvake ja nimi vasemmalla, oikealla aiheen väitteet matalina 14 px:n
  ruutuina lukuryhmiin (3 ruutua per luku). + Nimet näkyvät; ei portaita; aiheen painotus (montako lukua) näkyy ryhmien määränä.
  − Lukunumerot häviävät (vain `title`), puhelimella nimi on rivinsä päällä ja osio kasvaa (392 px).
  [1280](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8b-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8b-360.png)
- **c: suljettu oletuksena, yksi rivi.** "Oma itsearvio · 0/45 väitettä arvioitu"; auki ruudukko a:n asettelulla.
  + Pienin: 53 / 80 px, kun mitään ei ole arvioitu; − ruudukko on napautuksen takana (se on jo *Näytä edistyminen* -osion
  sisällä, joten kaksi avausta peräkkäin); yhteenvetorivi vaatii merkkijonon näkyväksi (nyt `visually-hidden`).
  [suljettu 1280](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8c-1280.png) · [auki 1280](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8c-auki-1280.png) ·
  [suljettu 360](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8c-360.png) · [auki 360](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8c-auki-360.png)
- Nyt, vertailuksi: [1280](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-nyt-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-nyt-360.png).
  Koko sivu (C7 + vaihtoehto): `mockup-c8a-{1280,360}.png`, `mockup-c8b-…`, `mockup-c8c-…` (sivun korkeus kuvissa ei ole
  vertailukelpoinen, koska kuvaus on otettu venytetyllä näkymällä; vertaa osion korkeuksia).

**Suositus: a** (ruudukko ja sarakenumerot säilyvät, −77 px, nimi on tooltipissa), tai a + c jos opettaja haluaa
osion pienimmäksi; b vain jos aiheiden nimien täytyy näkyä. Toteutus on jaettu muutos (`templates/omaarvio.js`, `site.css`,
`test_omaarvio.py` tai vastaava), ei sisältöä.

### C8: aiheen kuvake kaikissa vaihtoehdoissa (opettaja: "Voiko laittaa sen luvun ikonin?")
Tulkinta: aiheen kuvake sarakeryhmän ylle nimen ja portaiden tilalle; nimi vain tooltip ja `aria-label`.
- **a ja c (auki):** kuvake 26 px keskitettynä aiheen palkin päällä (jo edellä); nimi `title`issa.
- **b:** nimellinen versio ylempänä; uusi **b2**: vain kuvake (28 px) rivin alussa, nimi `title`issa. 1280: 346 px, 360: 338 px
  (b: 298 / 392). [1280](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8b2-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/itsearvio-c8b2-360.png) ·
  koko sivu `mockup-c8b2-{1280,360}.png`. Ilman nimeä rivit tunnistetaan vain kuvakkeesta, joten b2 on vaihtoehdoista
  heikoin luettavuudeltaan.
- **Onko yksittäisillä luvuilla (1–15) omat kuvakkeet?** Ei. Jokaisella luvulla on vain luvun avauskuva (`data-fig="hero"`,
  16 kpl, 1200 × 600 -näkymä luvun kortissa), ei kuvaketta; 66.2 tekee niistä tiedostoja, mutta ne ovat laajoja kuvia eivätkä
  luettavia 42 px:n sarakkeen yllä. **Suositus: pysy aihekuvakkeissa** (7 kuvaketta, joista 3 uutta hyväksyttävää, C4).
  Luvun omat kuvakkeet vaatisivat 15 uutta piirrosta ja ne olisivat 42 px:n sarakkeessa liian pieniä.

## C9: C7 + opettajan vastaukset (valmis ehdotus)
Opettajan vastaukset (koordinaattorin välittämänä): "1 jaa kahdelle riville ja pyöristä tehtäväprosentit kokonaisiin
prosentteihin, 2 OK, 3 Piirrä uusi, outo- eikö etusivulta löydy sähkömagnetismin kurssin kuvaketta? FY6 OK".
C9 = C7 + seuraavat:
1. **Painikkeet kahdelle riville tasaisesti (3 + 3) leveällä näytöllä:** *Tee lähtötasotesti* (hero), *Kertaa aihetta*, *Valitse
   yo-tyylinen tehtävä* / *Tee minikoe*, *Käsitetakomo*, *YO-sekoitin*. Puhelimella rivitys kuten ennen (yksi rivi, joka rivittyy).
2. **Donitsin prosentit kokonaislukuina, summa 100 (suurimman jäännöksen menetelmä, osuus = tehtävät / 160):**

| | FY1 | FY2 | FY3 | FY4 | FY5 | FY6 | FY7 | FY8 | Yht. |
|---|---|---|---|---|---|---|---|---|---|
| Tehtäviä | 4 | 9 | 24 | 25 | 27 | 22 | 24 | 25 | 160 |
| Tarkka osuus | 2,5 | 5,625 | 15,0 | 15,625 | 16,875 | 13,75 | 15,0 | 15,625 | 100 |
| Alaraja | 2 | 5 | 15 | 15 | 16 | 13 | 15 | 15 | 96 |
| Jäännös | 0,5 | 0,625 | 0 | 0,625 | 0,875 | 0,75 | 0 | 0,625 | |
| **Esitetty %** | **2** | **5** | **15** | **16** | **17** | **14** | **15** | **16** | **100** |

   Neljä puuttuvaa prosenttiyksikköä: FY5 (0,875) ja FY6 (0,75) saavat yhden; **tasatilanne**: jäännös 0,625 on kolmella (FY2,
   FY4, FY8), mutta paikkoja on kaksi. Ratkaisu: suurempi tehtävämäärä voittaa; FY4 ja FY8 (25 tehtävää kumpikin, keskenään
   samat) saavat yhden, FY2 (9 tehtävää) ei. FY1:n 2,5 % esitetään 2 %:na (jäännös 0,5 ei yllä), joten tavanomainen
   pyöristys antaisi 3 % ja summa olisi 101. **Tämä sääntö ja FY1 = 2 % on opettajan hyväksyttävä** (vaihtoehto: näytä
   desimaali tai pyöristä FY1 3 %:iin ja FY8:n 15 %:iin).
3. **Itsearvio C8a:n mukaan** (aiheen palkki ja kuvake sarakkeiden päällä, ei portaita).
4. **Sähkö ja magnetismi -kuvake = FY6:n olemassa oleva kurssikuvake** (`module-icons/fy6.svg`, virtapiiri). C3:n uusi
   `sahko-magnetismi.svg` poistettu kansiosta `aiheikonit/` (C3:n ja C4:n kuvaukset viittaavat siihen vain historiana).
   **Uusina kuvakkeina hyväksyttäväksi jäävät kaksi:** `koe.svg` (aihe 1) ja `harjoituskoe.svg` (aihe 7); muut viisi
   ovat olemassa olevia: FY3, FY4, FY5, FY6, FY8.

Sivun korkeus (alareunaan, 1280: 1 605 px · 360: 2 846 px; mitattu alatunnisteen alareunaan). Kuvat:
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c9-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c9-360.png) ·
`mockup-c9-1280-ensimmainen-ruutu.png`, `mockup-c9-360-ensimmainen-ruutu.png`.
