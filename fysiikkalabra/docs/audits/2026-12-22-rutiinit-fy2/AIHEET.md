# FY2:n rutiiniharjoitukset: ehdotetut tehtävätyypit (työjono 101.1, vaihe 1)

Yhdeksän tyyppiä, joista **viisi on kuvallisia** (56 %). Pohjia ei ole vielä kirjoitettu. Esimerkkitehtävät ovat luonnoksia: lopulliset tekstit ja kuvat tulevat erikseen hyväksyttäviksi.

| # | Nimi | Taito | Kaava | Luku | Variantit | Kuva | Esimerkkitehtävä (vastaus) |
|---|---|---|---|---|---|---|---|
| 1 | Energian yksiköt | kWh ja joulet | 1 kWh = 3,6 MJ | fy2-2, fy2-3 | kWh → MJ; MJ → kWh; kJ → kWh | ei | Sähkösauna kuluttaa 8,50 kWh. Kuinka monta megajoulea se on? (30,6 MJ) |
| 2 | Teho | P, ΔE tai Δt | P = ΔE/Δt | fy2-3 | teho; energia; aika; aika minuutteina | ei | Vedenkeitin muuntaa 252 kJ energiaa 2,00 minuutissa. Mikä on sen teho? (2,10 kW) |
| 3 | Teho kuvaajasta | kulmakertoimen lukeminen | P = ΔE/Δt | fy2-3 | laite A tai B; energia annetussa ajassa; aika annettuun energiaan | **kyllä**: `fy2-3/graph-ab` | Kuinka paljon energiaa laite A muuntaa 50,0 sekunnissa? (75 kJ) |
| 4 | Energia tehosta ja ajasta | kotitalous ja voimala | E = Pt | fy2-3, fy2-6 | kodin laite (kWh); voimala (MWh); käyttöaika ratkaistaan | ei | Tuulivoimala tuottaa 3,0 MW:n teholla 12 tuntia. Paljonko sähköenergiaa se tuottaa? (36 MWh) |
| 5 | Hyötysuhde **(vaatii %:n)** | η, hyöty tai otto | η = E_a/E_o = P_a/P_o | fy2-4 | η energioista; η tehoista; hyötyenergia; otettu energia | ei | Moottori ottaa 500 J ja antaa hyötyenergiaa 360 J. Mikä on hyötysuhde? (72,0 %) |
| 6 | Energiavirtakuva | hyöty ja häviö kuvasta | osuus ruuduista | fy2-4 | hyötyenergia; häviöenergia; otettu energia | **kyllä**: `fy2-4/grid` ilman lukuja | Moottoriin tulee 360 J. Paljonko kuvan mukaan menee häviöihin? (270 J) |
| 7 | Lämpöarvo | arvo pylväskuvasta ja lasku | E = Hm | fy2-5 | vapautuva energia; tarvittava massa | **kyllä**: `fy2-5/lampoarvot` | Takassa poltetaan 3,0 kg ilmakuivaa polttopuuta. Kuinka paljon energiaa vapautuu? (45 MJ) |
| 8 | Siirtohäviö | häviöprosentti kuvasta | E_perille = osuus · E | fy2-7 | sähkö tai kaukolämpö; perille tuleva; häviö; lähetettävä | **kyllä**: `fy2-7/sankey` | Sähköverkkoon lähtee 250 MWh. Paljonko häviää matkalla? (10 MWh) |
| 9 | Hiilidioksidipäästö | päästökerroin kuvasta | m = kE (k = päästökerroin) | fy2-8 | kivihiili, maakaasu, vesi- tai ydinvoima; päästö; energia | **kyllä**: `fy2-8/emissions` | Kuinka paljon päästöjä syntyy, kun kivihiilellä tuotetaan 5,00 kWh sähköä? (4,1 kg) |

Kuvat ovat valmiita FY2:n kuvia, jotka muunnetaan pieniksi PNG-tiedostoiksi (`assets/pics/fy2/`). Pohjan kuva on sama kaikilla arvotuilla luvuilla, joten luvut tulevat tekstistä ja kuvasta luetaan vain pysyvä tieto.

Kaikki pysyy FY2:n rajauksissa: ei W = Fs, ei Q = cmΔT, ei liike- tai potentiaalienergian kaavoja eikä hyötysuhteiden ketjuja.

## Jaetut muutokset (oma PR, ennen pohjia)

1. **Prosentti (vain tyyppi 5).** Generaattori ei nyt tue yksikötöntä vastausta eikä %-merkkiä: tarvitaan muutos `scripts/rutiini.py`:hyn, ja selaimen vastauskenttä pitää testata. Ehdotan, että % lisätään generaattoriin eikä `rutiinit/yksikot.json`:iin. Taulukko on jokaisen pohjan sormenjäljessä, joten sen muuttaminen vanhentaisi kaikkien nykyisten pohjien (FY1 ja FY9) katselmoinnit.
2. **Linkit luvuista.** `scripts/rutiini_sivu.py`:n `LINK_LUVUT` sallii linkin vain FY1:n luvuista. Luontevat FY2-linkit: fy2-3, fy2-4, fy2-5 ja fy2-7, lisäksi fy2-8 (päästöt). Teksti on jo olemassa ("Harjoittele lisää").
3. Toteutuksessa tarvittiin lisäksi (101.1a): yksikkö `kWh`/`MWh` generaattoriin, englanninkielinen kuvaversio ja kaksi riviä `templates/rutiini.js`:ään (%-merkki, murtolukurivien väli). `build.py`, `lang/` ja `yksikot.json` pysyvät ennallaan.

## Päätettävät

1. Hyväksytkö yhdeksän tyyppiä, vai poistetaanko tai lisätäänkö jotain?
2. Tehdäänkö prosenttimuutos, jotta tyyppi 5 saadaan mukaan? Suositus: kyllä, hyötysuhde on FY2:n ydintaito.
3. Lisätäänkö lukujen linkit? Suositus: kyllä.
