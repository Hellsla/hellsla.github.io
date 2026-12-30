# Asiavirheet, jotka ovat myös suomeksi (FY1–FY4)

Englannin loppuluvussa löytyi 14 kohtaa, joissa vika on myös suomenkielisellä sivulla. Ne **eivät ole** englannin
muutostiedostoissa, koska kaikki kieliversiot pitää korjata yhdessä. Suomen- ja selkokielen muotoilut ovat ehdotuksia opettajalle.

Rivinumerot: FY1 #1944 (`c1bb1f05a`), FY2 `main` (`c8a8992b4`), FY3 #1769 (`88d7f91b1`), FY4 #1881 (`74fb528ca`). Polku on
`fysiikkalabra/content/<kieli>/…`. Jokainen NYT-teksti on tiedostossa täsmälleen kerran. Kun kaikki muutokset tehtiin
kopioon englannin korjausten päälle, `check_i18n.py`, `lint_lesson.py --all` ja `check_solutions.py --all` menivät läpi.
JSON-tiedostoissa kenoviiva on kahdennettu. Fysiikan arviointia (science-reviewer) ei ole tehty.

## 1. `FY2/fy2-6/inquiry.json`

Olkiluoto 3 tuottaa samassa luvussa noin 14 TWh vuodessa, joten väite ei päde kaikkiin voimaloihin.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 374 | `Yhden voimalan vuosienergia on gigawattitunteja, ei teravattitunteja, mikä sopii yhden voimalan kokoon.` | `Yhden tuulivoimalan vuosienergia on gigawattitunteja, ei teravattitunteja, joten tulos sopii yhden tuulivoimalan kokoon.` |
| selkosuomi 374 | `Yhden voimalan vuosienergia on gigawattitunteja eikä teravattitunteja. Se sopii yhden voimalan kokoon.` | `Yhden tuulivoimalan vuosienergia on gigawattitunteja eikä teravattitunteja. Tulos sopii yhden tuulivoimalan kokoon.` |
| englanti 374 | `The annual energy of a single power plant is gigawatt-hours, not terawatt-hours, which fits the size of one power plant.` | `The annual energy of a single wind turbine is measured in gigawatt-hours, not terawatt-hours, so the result fits the size of one turbine.` |

## 2. `FY2/fy2-2/exercises/solutions.md`

1000 kJ · 1000 olisi 10⁶ kJ eikä 10⁶ J.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 167 | `&1000\,\text{kJ} \cdot 1000 \\` | `&1000 \cdot 1000\,\text{J} \\` |
| selkosuomi 167 | `&1000\,\text{kJ} \cdot 1000 \\` | `&1000 \cdot 1000\,\text{J} \\` |
| englanti 171 | `&1000\,\text{kJ} \cdot 1000 \\` | `&1000 \cdot 1000\,\text{J} \\` |

## 3. `FY4/fy4-16/exercises/solutions.md`

Jaettava on nopeus 6 m/s, ei aika 6 s.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 68 | `$6\,\text{s} : 0{,}8 \approx 7{,}5\,\text{s}$` | `$6\,\text{m/s} : 0{,}8\,\text{m/s}^2 = 7{,}5\,\text{s}$` |
| selkosuomi 68 | `$6\,\text{s} : 0{,}8 \approx 7{,}5\,\text{s}$` | `$6\,\text{m/s} : 0{,}8\,\text{m/s}^2 = 7{,}5\,\text{s}$` |
| englanti 72 | `$6\,\text{s} : 0.8 \approx 7.5\,\text{s}$` | `$6\,\text{m/s} : 0.8\,\text{m/s}^2 = 7.5\,\text{s}$` |

## 4. `FY3/fy3-7/exercises/solutions.md`

Luvut ovat celsiuslämpötiloja, ei kelvinejä.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 308 | `(65{,}0\,\text{K} - 57{,}4\,\text{K})` | `(65{,}0\,{}^\circ\text{C} - 57{,}4\,{}^\circ\text{C})` |
| selkosuomi 310 | `(65{,}0\,\text{K} - 57{,}4\,\text{K})` | `(65{,}0\,{}^\circ\text{C} - 57{,}4\,{}^\circ\text{C})` |
| englanti 313 | `(65.0\,\text{K} - 57.4\,\text{K})` | `(65.0\,{}^\circ\text{C} - 57.4\,{}^\circ\text{C})` |

## 5. `FY3/fy3-7/exercises/solutions.md`

Kuvaaja alkaa pisteestä (0 kJ; −16 °C), ei origosta.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 410 | `(alkupiste on origossa, $0\,\text{kJ}$)` | `(alkupiste on pystyakselilla kohdassa $0\,\text{kJ}$)` |
| selkosuomi 412 | `(alkupiste on origossa, $0\,\text{kJ}$)` | `(alkupiste on pystyakselilla kohdassa $0\,\text{kJ}$)` |
| englanti 421 | `(the start is at the origin, $0\,\text{kJ}$)` | `(the start is on the vertical axis, at $0\,\text{kJ}$)` |

## 6. `FY4/fy4-7/exercises/solutions.md`

Nopeus kerrotaan massojen suhteen neliöjuurella.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 96 | `Kaavassa on vain massojen suhde ja nopeus kerrotaan sillä,` | `Kaavassa on vain massojen suhde ja nopeus kerrotaan sen neliöjuurella,` |
| selkosuomi 96 | `Kaavassa on vain massojen suhde, ja nopeus kerrotaan sillä.` | `Kaavassa on vain massojen suhde, ja nopeus kerrotaan sen neliöjuurella.` |
| englanti 96 | `The formula has only the ratio of the masses and the speed is multiplied by it,` | `The formula has only the ratio of the masses, and the speed is multiplied by its square root,` |

## 7. `FY3/fy3-2/exercises/solutions.md`

Puolisuunnikkaan korkeus on osan leveys. Voimien keskiarvo on yhdensuuntaisten sivujen keskiarvo.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 155 | `pinta-ala saadaan puolisuunnikkaana, jonka korkeus on voiman keskiarvo osan päissä,` | `pinta-ala on puolisuunnikkaan ala: osan leveys kertaa osan päissä olevien voimien keskiarvo,` |
| selkosuomi 155 | `pinta-ala on puolisuunnikas. Sen korkeus on voiman keskiarvo osan päissä.` | `pinta-ala on puolisuunnikkaan ala. Se on osan leveys kertaa osan päissä olevien voimien keskiarvo.` |
| englanti 161 | `the area is a trapezium whose height is the average of the force at the ends of the part,` | `the area is that of a trapezium: the width of the part times the average of the forces at its ends,` |

## 8. `FY3/koe/tasks.json`

Alkulämpötila ei voi olla sekä huoneen lämpötilan ylä- että alapuolella.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 900 | `alkulämpötila yhtä paljon huoneen lämpötilan ala- ja yläpuolella` | `alkulämpötila, joka on yhtä paljon huoneen lämpötilan yläpuolella kuin loppulämpötila on sen alapuolella,` |
| selkosuomi 900 | `alkulämpötila yhtä paljon huoneen lämpötilan ala- ja yläpuolella` | `alkulämpötila, joka on yhtä paljon huoneen lämpötilan yläpuolella kuin loppulämpötila on sen alapuolella,` |
| englanti 900 | `an initial temperature the same amount below and above room temperature` | `an initial temperature as far above room temperature as the final temperature is below it` |

## 9. `FY3/fy3-16/inquiry.json`

Energian yksikkö on joule. Se saadaan, kun watit kerrotaan sekunneilla.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 119 | `Energia saadaan watteina ja sekunteina, joten` | `Energia saadaan jouleina, kun watit kerrotaan sekunneilla, joten` |
| selkosuomi 119 | `Energia saadaan watteina ja sekunteina.` | `Energia saadaan jouleina, kun watit kerrotaan sekunneilla.` |
| englanti 119 | `Energy comes out in watts and seconds, so` | `The energy is in joules when watts are multiplied by seconds, so` |

## 10. `FY3/fy3-8/exercises/solutions.md`

Yksikkö mm/K kertoo asteikkovälin, ei tiheyttä.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 312 | `Asteikon tiheys on` | `Asteikossa yhden kelvinin väli on` |
| selkosuomi 308 | `Asteikon tiheys on` | `Asteikossa yhden kelvinin väli on` |
| englanti 312 | `The density of the scale is` | `The spacing of the scale is` |

## 11. `FY1/fy1-3/exercises/solutions.md`

Ajoituksen tarkistus kumosi tuloksen, joten tulosta ei todettu uskottavaksi.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 296 | `Siksi tulosta pidettiin uskottavana vasta, kun ajoituksen tarkkuus oli varmistettu.` | `Siksi ajoituksen tarkkuus piti varmistaa, ennen kuin tulokseen voitiin luottaa.` |
| selkosuomi 297 | `Siksi tulosta pidettiin uskottavana vasta, kun ajoituksen tarkkuus oli varmistettu.` | `Siksi ajoituksen tarkkuus piti varmistaa, ennen kuin tulokseen voitiin luottaa.` |
| englanti 335 | `That is why the result was taken seriously only once the accuracy of the timing had been checked.` | `That is why the accuracy of the timing had to be checked before such a result could be trusted.` |

## 12. `FY3/fy3-16/exercises/solutions.md`

Oletus ei muuta todellista arvoa.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 352 | `Oletus häviöttömyydestä tekee todellisesta arvosta hieman pienemmän.` | `Häviöitä ei otettu huomioon, joten todellinen arvo on hieman laskettua pienempi.` |
| selkosuomi 352 | `Oletus häviöttömyydestä tekee todellisesta arvosta hieman pienemmän.` | `Häviöitä ei otettu huomioon, joten todellinen arvo on hieman laskettua pienempi.` |
| englanti 405 | `The assumption of no losses makes the true value slightly smaller.` | `Because losses are neglected, the true value is slightly smaller than the calculated one.` |

## 13. `FY4/fy4-13/exercises/exercises.json`

Kiihtyvyys on kokeissa 1,96 ja 7,85 m/s². Väite pätee kummassakin, mutta arvo ei ole sama.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 301 | `Sama kiihtyvyys pätee kummassakin kokeessa, eikä se kerro,` | `Kummassakin kokeessa kappaleilla on keskenään sama kiihtyvyys, eikä se kerro,` |
| selkosuomi 301 | `Sama kiihtyvyys pätee kummassakin kokeessa.` | `Kummassakin kokeessa kappaleilla on keskenään sama kiihtyvyys.` |
| englanti 301 | `The same acceleration holds in both experiments, and it does not tell` | `In each experiment the two bodies have the same acceleration as each other, and this does not tell` |

## 14. `FY4/fy4-13/exercises/solutions.md`

Voima kiihdyttää, ei kiihtyvyys. Selkosuomessa vikaa ei ole.

| Kieli ja rivi | NYT | UUSI |
|---|---|---|
| suomi 320 | `kiihtyvyys kiihdyttää koko systeemiä: sekä kärryä että punnusta.` | `koko systeemi kiihtyy: sekä kärry että punnus.` |
| englanti 332 | `the acceleration accelerates the whole system: both the cart and the hanging mass.` | `the whole system accelerates: both the cart and the hanging mass.` |
