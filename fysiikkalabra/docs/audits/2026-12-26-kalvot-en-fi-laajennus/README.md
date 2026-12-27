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

## Kaksi liian täyttä diaa

fy8-11 `ratk` ja fy8-16 `taustasateily` eivät aluksi mahtuneet. Kummassakin yksi tekstilohko on EN+FI-esityksessä siirretty
kuvan alle (`"side"` tiedostossa `kalvot_enfi.json`). Tekstiä ei lyhennetty, dioja ei lisätty, ja FI- ja EN-esitykset ovat
ennallaan. Toimeksianto sallisi myös dian jakamisen kahtia, mutta sitä ei tarvittu.

## Rakenteeltaan eroavat kohdat

13 luvussa suomen ja englannin dia erosivat muotoilultaan (kaava eri paikassa, eri merkintä tai kuvaviite). Yksikään ei
ollut merkitysero. Ne on hyväksytty kohdittain perusteluineen: [rakenne-erot.md](rakenne-erot.md). Jos lähteet muuttuvat
niin, ettei ero enää ole, koonti keskeytyy, jotta merkintä poistetaan.

## Poikkeukset (lyhennykset ja poistot)

Jokainen muutos kursseittain, NYT ja UUSI: [poikkeukset.md](poikkeukset.md). Yksikään ei muuta julkaistua FI- tai EN-esitystä. Useimmat poistavat suomen riviltä luvun, joka näkyy jo
englannin rivillä tai kaavassa. Dioja, kysymyksiä tai kuvia ei ole lisätty.

Katso nämä ensin (sisältöä jää pois enemmän kuin toistoa):

- fy5-7 `ennuste-T` ja fy5-10 `ennuste-kireys`: harmaata katkoviivaa selittävä virke on poistettu molemmista kielistä.
  Viiva näkyy kuvassa yhä.
- fy6-11 `ratk` ja fy6-13 `ennuste-u`: johdanto, otsikko ja vastaus on lyhennetty molemmissa kielissä.
- fy7-6 `energia`: ensimmäinen virke on lyhennetty molemmissa kielissä.
- fy1-1 `ratk1`: neljä lyhennystä, teksti on nyt niukka.
- fy8-14 `isotooppi`: ilman sanoja "ilmaisimeen" virke sanoo säteilyn pääsevän ulos, muttei sitä, että se osuu ilmaisimeen.
- fy9-magnetismi-valo `ennuste`: vaihtoehto A on nyt "Lepää käämissä" (ilman subjektia "Magneetti").
- fy3-10 `punnitus`: suomen kaasuluettelo on poistettu, joten "typpi" ja "hiilidioksidi" eivät näy suomeksi.
- fy4-7, fy4-10, fy4-14, fy5-6, fy5-13: joitakin lukuarvoja näkyy vain englanniksi.

## Tarkistettava käsin

- fy8-13 `suojautuminen`: akselin nimi "d (mm)" osuu melkein asteikkolukuun 18. `radon`: oranssit nuolet ylittävät sanan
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

- `kalvot_parit.py`: `"same"` hyväksyy kohdan, jossa lähteet eroavat, ja suomen rivin voi poistaa arvolla `null`.
- `oppitunti.css`: leveydet `c73` ja `c28` sekä tiiviimpi asettelu `tight` (vain `.bi`).
- `nimiot.js`: suurennetut kuvan nimet eivät enää leikkaudu EN+FI-esityksen kuvissa.
- `test_oppituntikalvot.py`: tarkistaa `same`- ja `null`-poikkeukset sekä vaihtoehtokortin yli menevän tekstin.
- CI: kalvotesti on jaettu kuuteen osaan (oli kolme), koska esityksiä on enemmän.

## Ylläpito

Pilotin ohjeen lisäksi:

- Sarakkeet EN+FI-esityksessä (teksti/kuva): `c73` 70/30, `c64` 60/40, `c46` 55/45, `c37` 50/50, `c28` 40/60.
- Automaattinen tarkistus ei huomaa kaikkea: kuvan nimet voivat osua päällekkäin, kun kuvasarake on kapea. Katso jokainen
  muutettu dia kuvana.

## Kuvat

`kaikki-<luku>-<n>.webp`: luvun kaikki EN+FI-diat 1280×720-koossa kaikki paljastettuna, 27 lukua (kolme kurssia kohti). Pienet WebP-kontaktiarkit.

## Tarkistukset

- `python scripts/test_oppituntikalvot.py`, koko ajo: 86 545 hyväksytty, 0 hylätty (`main` mukaan lukien #2171). Se mittaa jokaisen EN+FI-dian koossa
  1920×1080, 1366×768 ja 1280×720 sekä lukutilan ja kielen vaihdon myös 390 px:n leveydellä.
- Jokainen dia on katsottu kuvana 1280×720-koossa (kurssikohtaiset tarkistajat ja otokset). Kuvien nimiä on lisäksi
  verrattu koneellisesti EN-esitykseen.
- Testiin tehtiin kaksi muutosta, kumpikaan ei löysennä sitä: sana, joka on molemmissa lähteissä sama ("Tsunami"), ei
  tarvitse toista riviä, ja lukutilan vaihtotesti käyttää diaa, joka on niin korkea, että se pysyy nykyisenä.
- Täysi CI ei ole vielä ajanut: luonnoksessa vain kevyet tarkistukset.

## Näytteet opettajalle

[naytteet/README.md](naytteet/README.md): 1920×1080-PNG:t, jokaisesta kurssista kysymys-, kuva- ja ratkaisudia sekä kolme
tiiveintä diaa (fy7-3 `kaamikaava`, fy8-11 `ratk`, fy8-16 `taustasateily`).

## Mitä ei tarkistettu

- Lukutilaa 390 px:n leveydellä on katsottu vain otoksena. Pitkät kaavat leikkautuvat reunaan ainakin dioissa fy4-10 `ratk1`
  ja fy4-14 `ratk1`, eikä vieritystä kokeiltu.
- Ruudunlukijaa, oikeaa laitetta ja luettavuutta luokan takaosasta ei ole kokeiltu.
- Suomen ja englannin merkitystä verrattiin silmämääräisesti, ei rivi riviltä.
