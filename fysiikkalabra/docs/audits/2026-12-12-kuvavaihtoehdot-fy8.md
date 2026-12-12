# Kuvavaihtoehdot, FY8: tarkka lista (työjono 61.8)

Perusta: `2026-12-06-kuvavaihtoehdot-suunnitelma.md` ja FY2:n, FY3:n ja FY5:n listat (`2026-12-10-kuvavaihtoehdot-fy*.md`; sama
menetelmä). **Sääntö: kuvavaihtoehtoisessa monivalinnassa on aina 4 vaihtoehtoa** (opettaja 2026-12-07). Vaihtoehdon teksti,
järjestys, `reveal`, `justify` ja palautteet eivät muutu; vain neljäs vaihtoehto lisättiin kahteen tehtävään (viimeiseksi,
omalla palautteellaan, kolmella kielellä).

Luettu: FY8:n kaikki monivalinnat, 139 kpl (luvun `inquiry.json` fy8-1…fy8-16 ja tehtäväpankin `exercises.json`). Suunnitelman
kolme ehtoa: (1) vaihtoehdot eroavat piirrettävällä asialla, (2) jokainen vaihtoehto saa eri kuvan, (3) kuva ei kerro oikeaa
vastausta eikä korvaa ajattelua. Kuvat ovat uusia piirroksia ja odottavat **opettajan hyväksyntää**; ketään ei ole merkitty
hyväksytyksi (`teacher-figures.tsv` ei muutu, `approve-figures` ajamatta).

## Valitut: 8 tehtävää, 32 kuvaa (kaikki luvun Ennusta-vaiheessa)

| # | Tehtävä | Vaihtoehdot ja kuvat | Huomio |
|---|---|---|---|
| 1 | fy8-2 `ennuste-1` (Balmerin aallonpituudet, lähtötaso nousee) | lyhenee ja välit pienenevät · pitenee · lyhenee tasavälein · pysyy samana: neljä $(n,\lambda)$-pistesarjaa | samat akselit, ei lukuarvoja |
| 2 | fy8-3 `ennuste-1` (sama kysymys) | samat neljä kuvaa | oma `figures.py`, järjestys eri |
| 3 | fy8-4 `ennuste-2` (reitin mittaus kaksoisraossa) | raidat säilyvät · leveä huippu (kahden yhden raon summa) · kaksi kapeaa viivaa · **uusi:** raidat himmenevät | $(x,N)$-käyrät, raidat 2,0 mm välein kuten sim |
| 4 | fy8-5 `ennuste-2` (1s-elektronin etäisyysjakauma) | kaikki samat (piikki) · kumpu huippuna 0,05 nm · laskeva · tasainen | $(r,N)$-käyrät |
| 5 | fy8-6 `ennuste-2` (LEDin virta jännitteen funktiona) | suora origosta · kynnys ja jyrkkä nousu · nousu ja tasanne · **uusi:** yhä loivempi nousu | $(U,I)$-käyrät, ei virta-arvoja |
| 6 | fy8-7 `ennuste-1` (lasersäteen teho, pumppaus kasvaa) | heti heikko, kiihtyvä · suora · nopea ja tasaantuva · kynnys ja suora | $(P_\text{p},P_\text{L})$-käyrät |
| 7 | fy8-10 `ennuste-1` (sidosenergia nukleonia kohti) | laskee · vakio · kasvaa · huippu noin $A=60$ | $(A,E_\text{B}/A)$-käyrät |
| 8 | fy8-16 `ennuste-1` (punasiirtymä ja etäisyys) | suora · vaakasuora · laskeva · hajallaan olevat pisteet | $(d,v)$-kuvaajat |

Kuvat: `lessons/FY8/<luku>/figures.py` (`opt-…`, jokaiselle `REUSE`-rivi "safe … no verdict"). Kuvatekstit en ja fi-easy:
`figures.json`. Uusia käyttöliittymätekstejä ei ole. Uudet neljännet vaihtoehdot (fy8-4, fy8-6) ovat uutta sisältöä: science
tarkistaa niiden palautteen. Ennen–jälkeen-kuvat 360 ja 1280 px: `2026-12-12-kuvavaihtoehdot-fy8/ennen/` ja `…/jalkeen/`
(`<luku>-1-<leveys>.png`).

**Paljastuminen:** jokainen vaihtoehto on piirretty samalle pohjalle. Oikea vaihtoehto on piirretty tehtävän tekstin mukaan, joten
kuva toistaa tekstin tiedon eikä lisää sitä (fy8-10:n huippukäyrä muistuttaa myöhemmin lukijalle näytettävää tietokäyrää). Opettaja arvioi.

## Hylätyt tai epäselvät (ryhmittäin)

| Ryhmä | Tehtävät | Syy |
|---|---|---|
| Lukuarvot, laskennalliset | fy8-1 `kertaus`/`tarkistus-1`, fy8-8 `ennuste-1`/`-2`, fy8-9 `ennuste-1`, fy8-11 `ennuste-1`/`-2`, fy8-12 `ennuste-2`, fy8-13 `ennuste-1`/`-2`, fy8-15 `ennuste-1`, pankin L1-11/L2-10/L2-11-tyyppiset | vaihtoehdot lukuja |
| Syy, väite, virhe, selitys | kaikki `virhe`-, `tarkistus-`- ja `kertaus`-tehtävät, fy8-2…fy8-16 pankin selitystehtävät | vaihtoehdot eroavat selityksellä |
| `models`-asettelu | fy8-4 `compton-data`, fy8-15 `ennuste-2`, fy8-16 `ennuste-2` | kilpailevat selitykset |
| Annetun aineiston lukeminen | fy8-2 `tunnista`, fy8-7 `kvanttipisteet`, fy8-10 `tarkistus-2`, fy8-14 `rontgen`, fy8-15 `reaktiot` | kuva toistaisi tehtävänannon |
| Kuva paljastaisi vastauksen | fy8-3 L1-06 (nuolen pituus kertoisi suurimman energian) | kriteeri 3 |
| Kolme vaihtoehtoa, neljäs keinotekoinen | fy8-1 `ennuste-1`/`-2`, fy8-6 `ennuste-1` (LEDien virrat väreittäin), fy8-12 `ennuste-1`, fy8-14 `ennuste-1`/`-2` | koordinaattorille: tekstiä ei muuteta kuvan takia |
| Jo kuvina (ennallaan) | fy8-2 L2-08, fy8-9 L1-09 | vanhat tehtävät |

Mitta-arvio: suunnitelman arvio FY8:lle oli 1–3 tehtävää; valitut 8 ovat selvästi yli, koska luvun Ennusta-vaiheen käyrävalinnat
sopivat hyvin kuviksi. Tehtäväpankista ei valittu yhtään (vaihtoehdot lukuja tai selityksiä).

## Asettelu

`check_lesson.py` (lint, latex, i18n, build, inquiry, layout 360/390/768/1280) on vihreä kaikille kahdeksalle luvulle. fy8-5:n ja
fy8-6:n kuvissa vaaka-akselin otsikko (`r (nm)`, `U (V)`) ylitti kuvan reunan 360 px:ssä; akselin oikea reuna siirrettiin
42 yksikköä vasemmalle (sisältö ennallaan). Yksikään valituista tehtävistä ei sisällä pitkää ratkaisukaavaa (61.4a), joten
mitään ei jätetty pois sen takia.
