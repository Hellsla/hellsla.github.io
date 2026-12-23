# FY9 harjoituskoe: kuvaajat s8, s9 ja s10 (odottaa opettajan hyväksyntää)

Kuva: `kuvat/fy9-harjoituskoe-s8-s10-arkki.png`. Luonnos: haara `claude/fy9-s9-s10-luonnos` (ei yhdistetty).
Kuvaajat tulivat sivulle 4.11.2026 (PR #268), eikä niille löytynyt kirjattua hyväksyntää.

- **s8:** ei muutosta.
- **s9 ja s10:** kulmakertoimen lukupisteet siirretään pois mittauspisteen päältä, kuten sähkökentän s3 b:ssä (9.11, B 881). Uudet pisteet ovat
  suoralla, mittausalueen sisällä ja kahden mittauspisteen välissä. Leikkauspiste pystyakselilla on merkitty oranssilla.
- **s9:** "ekstrapolaatio" ei enää peitä katkoviivaa. **s10:** lukupisteen apuviivat jäävät pois, koska koordinaatit ovat lapuissa.

| Kohta | NYT | UUSI |
|---|---|---|
| s9 b, lukupisteet | (0 km; 6,7 °C) ja (3,0 km; 58,0 °C) | (0,75 km; 19,5 °C) ja (2,75 km; 53,7 °C) |
| s9 b, sijoitus | (58,0 − 6,7) °C / (3,0 − 0) km = 51,3 °C / 3,0 km = 17,1 °C/km | (53,7 − 19,5) °C / (2,75 − 0,75) km = 34,2 °C / 2,00 km = 17,1 °C/km |
| s9 b, vastaus ja hyväksyttävä väli | 17,1 °C/km, ±3 % | ennallaan |
| s9 c, vastaus | noin 110 °C | ennallaan (lasketaan sovitteesta) |
| s10 b, lukupisteet | (0 kg; 0,032 s²) ja (0,600 kg; 0,979 s²) | (0,150 kg; 0,269 s²) ja (0,550 kg; 0,900 s²) |
| s10 b, kulmakerroin | (0,979 − 0,032) s² / 0,600 kg = 1,578 s²/kg | (0,900 − 0,269) s² / (0,550 − 0,150) kg ≈ 1,578 s²/kg |
| s10 b, sijoitus | 4π² / 1,578 = 25,01 | 4π² / 1,578 = 25,02 (näkyvillä luvuilla laskettuna 25,018) |
| s10 b, vastaus ja hyväksyttävä väli | 25,0 N/m, ±3 % | ennallaan |
| s10 c, vastaus ja hyväksyttävä väli | noin 21 g (20,5 g), ±6 % | ennallaan (lasketaan sovitteesta) |

Pisteytystekstit eivät muutu, koska niissä ei ole lukupisteiden arvoja. Muutokset ovat samat suomeksi, englanniksi (desimaalipiste) ja
selkosuomeksi; myös kuvien tekstivastineet on päivitetty.

Tarkistukset luonnoksessa: vastaukset laskettu aineistosta (`answers.py`), `practice.py check`, `check_i18n.py` (en, fi-easy) ja
`check_layout.py` kahdeksalla leveydellä kolmella kielellä. Katselmoinnit tehdään hyväksynnän jälkeen.
