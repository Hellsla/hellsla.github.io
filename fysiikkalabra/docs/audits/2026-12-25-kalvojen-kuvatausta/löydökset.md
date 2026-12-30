# Kalvojen kuvatausta (työjono 108a, opettaja 2026-12-25; B 825)

Opettaja (kuvakaappaus en/fy1-1 "otsikko"): "background color should be the same in the image as in the slide".

## Mittaus

Kaikki 256 kalvosarjaa (fi ja en, FY1–FY9) rakennettiin, ja selaimella mitattiin 4 426 kuvaa: koko kuvan peittävät pinnat,
rasterikuvien reunat ja tekstien taustalaatikot.

| Löydös | Missä | Toimenpide |
|---|---|---|
| Koko piirroksen peittävä paperi (#f6f1e6, #f6f1e3, #f7f3ec), eri väri kuin kalvolla | fy1-1, fy1-3, fy3-10, fy4-9, fy7-13 (fy1-8:ssa vain maalatun seinän alle jäävä kerros) | paperi läpinäkyväksi |
| Rasterikuvan kerma- tai valkoinen reuna | fy3-12, fy3-16, fy6-16 | reuna kalvon väriksi (`darken`, kuten lukusivuilla) |
| Tekstien taustalaatikot | kaikki | jo oikein (`oppitunti.css`: laatikon tai avauskalvon väri) |
| Maalatut seinät, taivaat, yö, vesi ja kenttäalueet | useita | ennallaan (piirros) |
| Voimakuvioiden kappaleet (#f6f1e6) ja muut koko kuvaa pienemmät pinnat | useita | ennallaan |

HTML muuttuu 34 kalvolla (17 fi, 17 en). Näkyvästi muuttuu 30 kalvoa (15 + 15): fy1-8:n kahdella kalvolla ero on vain
reunanpehmennystä.

## Ratkaisu

`scripts/oppituntikalvot.py`: `clear_paper` ja `blend_rasters` ajetaan jokaiselle kalvon kuvalle rakennusvaiheessa. Lukusivujen
kuvat, kuvien lähteet ja yksikään sisältötiedosto eivät muutu. `scripts/test_oppituntikalvot.py` tarkistaa joka kalvolta, ettei
kuvan takana ole eriväristä paperia ja että rasterikuvan reuna on kalvon värinen.

Rasterikuvissa koko kuva vaalenee muutaman prosentin, koska sama suodin vie kerman valkoiseksi (näkyy kuvassa 04).

Tarkistettu myös: lukutila, puhelin (390 px), tietokoneen tumma tila (kalvot pysyvät vaaleina), PDF-tuloste (fy3-12) ja
vihkon ruudukko (näkyy nyt piirroksen läpi).

## NYT / UUSI

`01`–`08` tässä kansiossa. `01` on opettajan kalvo.

## Vaatisi piirroksen muuttamista (ei muutettu)

Näissä kuvan "tausta" on piirretty seinä tai huone, joten se näkyy kalvolla yhä omana laatikkonaan. Kuvat `ennallaan-1`–`3`.

- fy1-8 (otsikko, herate): seinä on paperin värinen, sen alla puulattia
- fy2-5 (otsikko, miksi): kaakeliseinä
- fy2-3 (otsikko): kaakeliseinä (#f3e6d0)
- fy3-15 (arvo): rasterikuva, huoneen seinä
- fy3-12 (konvektio): huone (#f4efe4)
- fy3-16 (löyly): saunan seinä
- fy5-2 (pesulava): talon seinä
- fy5-15 (otsikko, testaa): hiekanvärinen huone
- fy6-10 (herätä): huoneen seinä

## Rajatapaus opettajalle

fy7-13 "cd" (kuva 08): paperi oli lampun ja pöydän takana, joten sitä voi pitää myös huoneen seinänä. Se oli tasan kuvan
paperiväri ja peitti koko kuvan, joten se tehtiin läpinäkyväksi.
