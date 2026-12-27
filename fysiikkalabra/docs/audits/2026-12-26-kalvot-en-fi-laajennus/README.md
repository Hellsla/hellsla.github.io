# EN+FI-kalvot: laajennus kaikkiin lukuihin (työjono 116.3)

Toimeksianto: `docs/briefs/kaksikieliset-kalvot-2026-12-26.md`, kohta 10. Pilotti (116.1): `docs/audits/2026-12-26-kalvot-en-fi/`.
Julkaistujen FI- ja EN-esitysten diat eivät muutu. Ainoa lisäys niihin on sama kielen vaihto `FI · EN · EN+FI` kuin pilotissa,
ja kalvoluetteloon tulee `EN+FI`-linkit. Tämä tarkistettiin vertaamalla sivuja `main`-haaraan (tyyli ja skripti pois luettuina).

## Kattavuus

| Kurssi | Lukuja | EN+FI | Ilman |
|---|---|---|---|
| FY1 | 8 | 8 | |
| FY2 | 8 | 8 | |
| FY3 | 16 | 16 | |
| FY4 | 17 | 17 | |
| FY5 | 17 | 17 | |
| FY6 | 16 | 16 | |
| FY7 | 16 | 16 | |
| FY8 | 16 | 16 | |
| FY9 (kertausyksiköt) | 14 | 13 | fy9-liike |
| **Yhteensä** | **128** | **127** | 1 |

- Kieliversio ei puutu yhdestäkään luvusta: kaikissa 128 on suomi ja englanti.
- **fy9-liike**, diat `virhe-radasta`, `virhe-etumerkki` ja `virhe-laki`: julkaistussa suomen esityksessä vastaus paljastuu
  yhdessä vaiheessa selityksen kanssa (`"f": "v"`), englannin esityksessä ei. Testi vaatii samat vaiheet, eikä sitä
  löysennetty. Korjaus on sama merkintä englannin `kalvot.json`-tiedostoon; se muuttaa julkaistua englannin esitystä, joten
  se odottaa opettajan lupaa. Sen jälkeen `fy9-liike` lisätään `BILINGUAL`-luetteloon.

- Koko luettelo luku kerrallaan: [kattavuus.md](kattavuus.md).

## Kahdeksi jaetut diat

23 diaa ei mahtunut molemmilla kielillä. Niitä ei lyhennetty, vaan ne on jaettu **vain EN+FI-esityksessä** kahdeksi
(otsikossa "(1/2)" ja "(2/2)", kuva ja kuvavaihtoehdot kummallakin, paljastukset samassa järjestyksessä; toimeksiannon
kohta 8). FI- ja EN-esitykset ovat ennallaan. Kielen vaihto vie jaetulta dialta samalle dialle ja takaisin samaan puoliskoon.
Ennustedioissa kysymys ja vaihtoehdot ovat ensimmäisellä ja selitys (vaihtoehdot korostettuina) toisella.

fy1-1 `ratk1`, fy1-4 `sovitus`, fy3-7 `kaava`, fy3-10 `punnitus`, fy3-11 `pumppu`, fy3-14 `ratk`, fy3-15 `parannus`,
fy5-7 `ennuste-T`, fy5-10 `ennuste-kireys`, fy5-16 `kaiutin`, fy6-4 `kokonais`, fy6-7 `pieni`, fy6-9 `pikalataus`,
fy6-11 `jannite` ja `ratk`, fy6-13 `ennuste-u`, fy6-15 `ratk`, fy8-7 `fotonit`, fy8-11 `ratk`, fy8-13 `suojautuminen`,
fy8-14 `isotooppi`, fy8-15 `perushiukkaset`, fy8-16 `taustasateily`.

## Rakenteeltaan eroavat kohdat

13 luvussa suomen ja englannin dia erosivat muotoilultaan (kaava eri paikassa, eri merkintä tai kuvaviite). Yksikään ei
ollut merkitysero. Ne on hyväksytty kohdittain perusteluineen: [rakenne-erot.md](rakenne-erot.md). Jos lähteet muuttuvat
niin, ettei ero enää ole, koonti keskeytyy, jotta merkintä poistetaan.

## Poikkeukset (lyhennykset ja poistot)

Sääntö: toistuvan luvun, kaavan tai sanan saa jättää pois, tietoa, perustelua tai ehtoa ei. Jokainen jäljellä oleva muutos
kursseittain, NYT ja UUSI: [poikkeukset.md](poikkeukset.md). Yksikään ei muuta julkaistua FI- tai EN-esitystä. Ne ovat
suomen riviltä pois jääneitä lukuja ja kaavoja, jotka näkyvät englannin rivillä, lihavoinnin muutoksia ja pieniä
sanamuutoksia. Katsottavaksi: fy7-6 `energia` (ensimmäinen virke muotoiltu lyhyemmin, sisältö sama), fy9-magnetismi-valo
`ennuste` (vaihtoehdosta A puuttuu toistuva subjekti "Magneetti"), fy5-5 `miksi` (suomen 1,96 N → 2,0 N kuten englannissa).

## Tarkistettava käsin

- fy8-13 `radon`: oranssit nuolet ylittävät sanan
  "underpressure".
- fy8-14 `vaimeneminen`: käyrien nimet ovat käyrien päällä. fy8-12 `maaritelma`: "visible light" ja "X-ray" ovat lähes kiinni.
- fy6-15 `vvs` ja `eriste`: hyvin tiiviit diat. fy6-15 `keho`: "kosketusjännite (V)" rivittyy sulkeiden sisällä.
- fy9-aallot `ennuste`: suomen "puolet lyhyemmän aallonpituuden" on väljä. fy9-kokeellisuus `suunnittele`: "useita massoja ja
  toistot" on kömpelö. Kumpikin on julkaistussa suomen esityksessä.
- fy4-14, fy7-9 ja fy5-7: simulaation tai kuvaajan pienet tekstit.

## Julkaistujen esitysten virheet (ei korjattu)

Nämä näkyvät myös tai vain yksikielisissä esityksissä, eivätkä poikkeustiedostot ylety niihin.

- fy4-5: "An lift accelerates upward" → "A lift".
- fy2-7 `vertailu`: EN "Source:", FI "Lähteet:".
- Simulaatioissa desimaalipilkku englanninkielisellä kalvolla: fy2-1–2-3, fy3-4, fy3-10, fy3-11 (myös pieni "l"), fy3-14.
- Kuvissa päällekkäisiä tai leikkautuvia nimiä: fy1-6, fy3-11 ("T2"), fy4-9, fy4-11 (x-akselin luvut), fy5-13, fy5-17,
  fy6-6, fy6-9, fy6-14, fy6-16, fy7-1, fy7-7, fy8-11 ("g = 0"), fy8-12.
- fy4-3: englanninkielisessä kuvassa merkinnät F_KR ja F_RK. fy5-5: puu ja kuu leikkautuvat. fy9-mittaaminen: "k = Δy/Δx"
  menee x-akselin päälle. fy9-kaasut ja fy9-lampo: simulaation valikko tai lukema katkeaa.

## Avainsanat

[avainsanat.md](avainsanat.md). Parit on koottu julkaistujen EN- ja FI-kalvojen lihavoinneista. Uusia käännöksiä ei ole
tehty. Luettelo on pitkä (yli 600), koska jokaisen lihavoidun käsitteen pitää korostua molemmissa kielissä.

## Jaetut muutokset

- `kalvot_parit.py`: `"split"` jakaa dian kahdeksi (arvona sen englanninkielisen lohkon teksti, josta toinen puolisko alkaa);
  `kalvot.js` säilyttää paikan kielen vaihdossa (vaikuttaa vain jaettuihin dioihin).
- `kalvot_parit.py`: `"same"` hyväksyy kohdan, jossa lähteet eroavat, ja suomen rivin voi poistaa arvolla `null`.
- `oppitunti.css`: leveydet `c73` ja `c28` sekä tiiviimpi asettelu `tight` (vain `.bi`).
- `nimiot.js`: suurennetut kuvan nimet eivät enää leikkaudu EN+FI-esityksen kuvissa.
- `test_oppituntikalvot.py`: tarkistaa `split`-, `same`- ja `null`-poikkeukset sekä vaihtoehtokortin yli menevän tekstin.
- CI: kalvotesti on jaettu kuuteen osaan (oli kolme), koska esityksiä on enemmän.

## Ylläpito

Pilotin ohjeen lisäksi:

- Sarakkeet EN+FI-esityksessä (teksti/kuva): `c73` 70/30, `c64` 60/40, `c46` 55/45, `c37` 50/50, `c28` 40/60.
- Automaattinen tarkistus ei huomaa kaikkea: kuvan nimet voivat osua päällekkäin, kun kuvasarake on kapea. Katso jokainen
  muutettu dia kuvana.

## Arkit opettajalle

[arkit/README.md](arkit/README.md): yksi PNG kurssia kohti (FY1–FY9), neljä diaa 1280×720-koossa: kysymys, kuva, ratkaisu ja
kurssin tiivein dia.

`kaikki-<luku>-<n>.webp`: luvun kaikki EN+FI-diat kaikki paljastettuna, 27 lukua (kolme kurssia kohti).

## Tarkistukset

- `python scripts/test_oppituntikalvot.py`, koko ajo: 86 909 hyväksytty, 0 hylätty (`main` mukaan lukien #2171). FI- ja EN-esitysten 478 sivua
  ovat tavulleen samat kuin ennen jakamista (`main`-haaraan verrattuna niissä on vain kielen vaihto). Se mittaa jokaisen EN+FI-dian koossa
  1920×1080, 1366×768 ja 1280×720 sekä lukutilan ja kielen vaihdon myös 390 px:n leveydellä.
- Jokainen dia on katsottu kuvana 1280×720-koossa (kurssikohtaiset tarkistajat ja otokset). Kuvien nimiä on lisäksi
  verrattu koneellisesti EN-esitykseen.
- Testiin tehtiin kaksi muutosta, kumpikaan ei löysennä sitä: sana, joka on molemmissa lähteissä sama ("Tsunami"), ei
  tarvitse toista riviä, ja lukutilan vaihtotesti käyttää diaa, joka on niin korkea, että se pysyy nykyisenä.
- Täysi CI ei ole vielä ajanut: luonnoksessa vain kevyet tarkistukset.

## Mitä ei tarkistettu

- Lukutilaa 390 px:n leveydellä on katsottu vain otoksena. Pitkät kaavat leikkautuvat reunaan ainakin dioissa fy4-10 `ratk1`
  ja fy4-14 `ratk1`, eikä vieritystä kokeiltu.
- Ruudunlukijaa, oikeaa laitetta ja luettavuutta luokan takaosasta ei ole kokeiltu.
- Suomen ja englannin merkitystä verrattiin silmämääräisesti, ei rivi riviltä.
