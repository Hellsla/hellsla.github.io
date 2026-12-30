# FY14: pienet korjaukset 2 (työjono 117.8, #2233)

| Paikka | Vanha | Uusi |
|---|---|---|
| fy14-sun-puzzle, yhteenveto | 15 million kelvin | 15.7 million kelvin |
| fy14-fusion-reactions, taulukko | 1.6 · 10⁷ K | 1.57 · 10⁷ K |
| fy14-fusion-reactions, avausteksti ja väitteen palaute | about 15 million kelvin | about 15.7 million kelvin |
| fy14-iron-curtain, mallivastaus | about 15 million kelvin | about 15.7 million kelvin |
| fy14-iter-video, teksti ja pysähdyskysymys (2) | about 15 million °C | about 15.7 million °C |
| magneettisimulaatio, voimanuolen nimi sähkökentän kanssa | F_B | F_m |

Yksikään lasku ei riipu näistä arvoista. Kuvat (`figures.py`) eivät muuttuneet. Kuvakaappaukset simulaatiosta ennen ja
jälkeen: `sim-sahkokentta-*.png` (390 ja 1280 px, sähkökenttä päällä).

Huomattu, ei korjattu:
- Magneettisimulaatio: sähkökentän voimanuoli F_E on niin lyhyt, että se jää hiukkasen alle; vain nimi näkyy.
- fy14-iron-curtain: "nearly as hot as the Sun's core" (11,6 vs 15,7 milj. K); "about three quarters as hot" olisi tarkempi.
- `assets/units/fy14/data/facilities.json`: "15 million K in 1958" on laboratoriomittaus, ei Auringon lämpötila; jätetty.
