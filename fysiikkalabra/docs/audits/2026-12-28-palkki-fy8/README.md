# FY8: sanastopalkki EN+FI-kalvoissa (työjono 122)

Opettaja 2026-12-28: palkki vain EN+FI-versioon, kaikkiin lukuihin. Muutokset: `content/en/FY8/fy8-1…16/kalvot_sanasto.json`
ja uusien termien lohko tiedoston `assets/shared/oppituntikalvot/sanasto.json` lopussa. Suomen- ja englanninkieliset
esitykset, kuvat, tyylit ja skriptit ovat ennallaan. Vanhoja sanastorivejä ei muutettu.

## Kuvat
- `fy8-N-kaikki.jpg`: esityksen kaikki EN+FI-kalvot, 1920 × 1080, kaikki vaiheet näkyvissä.
- `suomennos-T-fy8-1-kalvo9.png`: T-näkymä.
- `termit.md`: jokainen palkin rivi (kalvo, askel, englanti, suomi, lähdetiedosto).

## Luvut
- 16 esitystä, 246 kalvoa, joista 19 ilman palkkia (simulaatiot); 524 termiparia, 165 eri termiä, 144 uutta.
- Enintään neljä paria kalvolla.
- `test_oppituntikalvot.py --deck fy8-N`: kaikki 16 esitystä läpi, 0 virhettä.
- Katsoin kaikki kalvot koontikuvista: päällekkäisyyksiä tai leikattua tekstiä en löytänyt.

## Ajatusviiva yksin rivin lopussa
Näissä palkin pari rivittyy niin, että « – » jää englanninkielisen sanan perään (mitattu selaimessa 1920 × 1080).
Korjaus vaatisi CSS-muutoksen tai vähemmän termejä; en tehnyt kumpaakaan.

| esitys | kalvot |
|---|---|
| fy8-2 | 6 |
| fy8-6 | 6, 7 |
| fy8-7 | 9 |
| fy8-8 | 3 |
| fy8-10 | 1 |
| fy8-13 | 1 |
| fy8-16 | 10, 11 |

## Jätetty pois, jotta kalvo läpäisee tarkistuksen
Näillä symboliluettelokalvoilla palkin korkeus pienensi luettelon alle 36 px, joten osa termeistä jätettiin pois:
Planckin vakio ja taajuus (fy8-1 kalvo 7, fy8-7 kalvo 10), Planckin vakio ja aallonpituus (fy8-4 kalvo 8),
alkeisvaraus (fy8-6 kalvo 8), intensiteetti (fy8-12 kalvo 10), massa (fy8-15 kalvo 11). Yhtään esitystä ei jäänyt
ilman palkkia.

Parit, joissa suomi on sama sana (LED, radon, deuterium, tritium, plasma), on jätetty pois.

## Epävarmat
Lähdehaku löysi jokaisen sanan sivuston teksteistä, mutta se ei todista, että sanat on siellä esitetty parina.
Opettajan kannattaa silmäillä erityisesti:
- **shielding – suoja** (FY8.13:n sana). Yhteisessä sanastossa on jo `shielding – säteilysuoja` toisesta jaksosta;
  lisäsin erillisen tunnisteen `shielding-protection`. Koordinaattori päättää yhdistämisessä.
- **range – kantama** (`range-radiation`). Sanastossa `range` on jo vaihteluväli, eri merkitys.
- **series – sarja** (spektrisarja), **critical – kriittinen**, **coolant – jäähdyte**, **medium – väliaine** (laserin
  väliaine; olemassa oleva rivi).

## Huomioita
- Ennustuskalvojen kuvissa olevat sanat pysyvät englanniksi T-näkymässä. FY8.13:n kalvolla 2 vaihtoehdot näkyvät
  lisäksi palkissa suomeksi.
- Testattu ilman selaimen varsinaista kokoruututilaa.
