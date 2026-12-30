# 86.10 (vaihe 1): FY6:n numerotehtävien virhevihjeet, ehdotus opettajalle (2026-12-22)

**Ehdotus. Sivuille ei ole muutettu mitään.** Hyväksytyt vihjeet lisättäisiin tehtävien `mistakes`-kenttään (fi, en, fi-easy) erillisessä PR:ssä, kuten FY4:ssä (#1750).

Yhteensä **204 vihjettä 142 tehtävään** (luvut fy6-1–fy6-16, vain harjoitustehtävät; ei sovella- eikä koetehtäviä). PR #1766 (haara `claude/5d-fy6`) ei muuta yhtään `exercises.json`-tiedostoa, joten tehtävien luvut pysyvät.

Vihje näkyy, kun oppilaan luku on virhearvo (tehtävän toleranssilla). Arvot on laskettu koodilla (4 merkitsevää numeroa) ja tarkistettu: jokainen on yli 5 %:n ja hyväksymisrajan päässä oikeasta vastauksesta (muuten sivu sanoisi "lähellä" eikä vihje näkyisi), eikä saman tehtävän kaksi virhearvoa osu toistensa toleranssiin.

Sama syy saa saman tekstin eri tehtävissä, joten tekstin voi hyväksyä kerran. Arvot ovat samat kaikilla kielillä. Tehtävän teksti on `content/fi/FY6/<luku>/exercises/exercises.json`.

## Tehtävät ja virhearvot

| Tehtävä | Oikea vastaus | Virhearvo | Virhe | Teksti |
|---|---|---|---|---|
| fy6-1-L2-01 | 108 C | 0,03 C | tunnit sekunteina | T1 |
| fy6-1-L2-01 | 108 C | 1,08 · 10^5 C | mA ampeereina | T2 |
| fy6-1-L2-01 | 108 C | 1,8 C | minuutit sekunteina | T3 |
| fy6-1-L2-04 | 11 C | 24 C | kuvaaja: 0,40 A koko ajan | T4 |
| fy6-1-L2-08 | 140 J | 200 J | kuvaaja: kolmio suorakulmiona | T5 |
| fy6-1-L2-08 | 140 J | 80 J | kuvaaja: kolmio pois | T6 |
| fy6-1-L2-08 | 140 J | 35 J | jännite unohtui | T7 |
| fy6-1-L3-02 | 1,2  | 0,2  | vain varaukset | T8 |
| fy6-1-L3-02 | 1,2  | 6  | vain jännitteet | T9 |
| fy6-3-L1-04 | 0,17 Ω | 1,7 · 10^-7 Ω | mm² muuntamatta | T10 |
| fy6-3-L1-08 | 0,3 A | 1,2 A | virta kaksinkertaiseksi | T11 |
| fy6-3-L1-08 | 0,3 A | 0,6 A | virta ennallaan | T12 |
| fy6-3-L2-01 | 0,38 A | 0,1667 A | kääntäen verrannollinen | T13 |
| fy6-3-L2-02 | 6,7 Ω | 0,15 Ω | I : U | T14 |
| fy6-3-L2-04 | 8 Ω | 1,989 Ω | halkaisija säteenä | T15 |
| fy6-3-L2-04 | 8 Ω | 25 Ω | π puuttuu | T16 |
| fy6-3-L3-01 | 3,2 Ω | 1,6 Ω | vain pituus | T17 |
| fy6-4-L1-02 | 24 Ω | 100 Ω | sarjaan | T18 |
| fy6-4-L1-02 | 24 Ω | 0,04167 Ω | 1/R | T19 |
| fy6-4-L1-05 | 110 Ω | 990 Ω | sarjaan | T18 |
| fy6-4-L1-05 | 110 Ω | 0,009091 Ω | 1/R | T19 |
| fy6-4-L1-08 | 60 Ω | 54 Ω | sarjaan | T18 |
| fy6-4-L1-08 | 60 Ω | 0,01667 Ω | 1/R | T19 |
| fy6-4-L2-01 | 4,8 mA | 20,74 mA | rinnan | T20 |
| fy6-4-L2-01 | 4,8 mA | 7,5 mA | vain 1,2 kΩ | T21 |
| fy6-4-L2-01 | 4,8 mA | 13,24 mA | vain 680 Ω | T21 |
| fy6-4-L2-02 | 35 Ω | 60 Ω | koko jännite vastukselle | T22 |
| fy6-4-L2-02 | 35 Ω | 25 Ω | lampun resistanssi | T23 |
| fy6-4-L2-03 | 20 Ω | 12 Ω | kokonaisresistanssi | T24 |
| fy6-4-L2-04 | 1,3 kΩ | 5,5 kΩ | sarjaan | T18 |
| fy6-4-L2-04 | 1,3 kΩ | 0,7576 kΩ | 1/R | T19 |
| fy6-4-L2-09 | 500 mA | 120 mA | sarjaan | T18 |
| fy6-4-L2-09 | 500 mA | 300 mA | vain R₁:n haara | T21 |
| fy6-4-L2-09 | 500 mA | 200 mA | vain R₂:n haara | T21 |
| fy6-4-L3-01 | 50 mA | 150 mA | kokonaisvirta | T25 |
| fy6-4-L3-01 | 50 mA | 54,55 mA | kaikki sarjassa | T26 |
| fy6-4-L3-02 | 4 kertaa | 0,25 kertaa | suhde väärin päin | T27 |
| fy6-4-L3-03 | 150 Ω | 100 Ω | pienempi vastus | T28 |
| fy6-5-L1-08 | 3 V | 6,6 V | vain R₁ | T29 |
| fy6-5-L1-08 | 3 V | 15 V | potentiaali kasvaa | T30 |
| fy6-5-L1-08 | 3 V | 6 V | vain jännitehäviö | T31 |
| fy6-5-L2-01 | 3,5 V | 5,5 V | vain jännitehäviö | T31 |
| fy6-5-L2-01 | 3,5 V | 14,5 V | potentiaali kasvaa | T30 |
| fy6-5-L2-02 | 8 V | 4 V | 200 Ω:n jännite | T32 |
| fy6-5-L2-04 | 60 Ω | 180 Ω | kokonaisresistanssi | T24 |
| fy6-5-L2-07 | -3 V | 6 V | R₂:n jännite, nollakohta väärä | T33 |
| fy6-5-L3-01 | -9 V | -12 V | koko lähdejännite | T34 |
| fy6-5-L3-01 | -9 V | -4 V | vain R₃ | T35 |
| fy6-5-L3-03 | 1,8 V | 9 V | uusi potentiaali | T36 |
| fy6-5-L3-05 | 250 Ω | 71,43 Ω | rinnankytkennän R | T37 |
| fy6-6-L1-02 | 1,88 W | 9,4 W | RI ilman neliötä | T38 |
| fy6-6-L1-03 | 1,996 kW | 8,679 kW | U : R ilman neliötä | T39 |
| fy6-6-L1-05 | 5 Ω | 10 Ω | P : I | T40 |
| fy6-6-L1-08 | 7,2 W | 2,4 W | verrannollinen U:hun | T41 |
| fy6-6-L2-02 | 3,2 W | 7,2 W | koko jännite | T42 |
| fy6-6-L2-02 | 3,2 W | 1,6 W | R₁:n teho | T43 |
| fy6-6-L2-02 | 3,2 W | 4,8 W | kokonaisteho | T44 |
| fy6-6-L2-03 | 15,8 V | 250 V | neliöjuuri puuttuu | T45 |
| fy6-6-L2-04 | 17,9 K | 0,2983 K | minuutit | T3 |
| fy6-6-L2-09 | 780 kJ | 13 kJ | minuutit | T46 |
| fy6-6-L2-09 | 780 kJ | 1200 kJ | akselin lukemat kestoina | T47 |
| fy6-6-L3-01 | 20,4 W | 40 W | nimellisteho | T48 |
| fy6-6-L3-01 | 20,4 W | 8,163 W | 100 W:n lamppu | T43 |
| fy6-6-L3-01 | 20,4 W | 28,57 W | kokonaisteho | T44 |
| fy6-6-L3-02 | 287,5 Ω | 5750 Ω | koko sarja | T24 |
| fy6-6-L3-03 | 12 Ω | 4 Ω | kokonaisresistanssi | T24 |
| fy6-7-L1-08 | 25 h | 40 h | opiskelijan kaava | T49 |
| fy6-7-L2-01 | 0,8 kWh | 1,35 kWh | akselin lukemat kestoina | T47 |
| fy6-7-L2-04 | 75,92 kWh | 87,6 kWh | vain hehkulamppu | T50 |
| fy6-7-L2-08 | 0,45 € | 2,5 € | energia hinnan sijaan | T51 |
| fy6-7-L2-08 | 0,45 € | 0,612 € | akselin lukemat kestoina | T47 |
| fy6-7-L3-02 | 371,3 kWh | 428 kWh | perusmaksu mukana | T52 |
| fy6-7-L3-02 | 371,3 kWh | 484,7 kWh | perusmaksu lisätty | T52 |
| fy6-7-L3-03 | 4,991 kWh | 1,996 kWh | teho energian sijaan | T53 |
| fy6-8-L1-01 | 1,38 V | 0,2 V | vain Ir | T54 |
| fy6-8-L1-01 | 1,38 V | 1,78 V | lisätty | T55 |
| fy6-8-L1-04 | 0,15 Ω | 1,35 Ω | sarjaan | T124 |
| fy6-8-L1-08 | 0,38 Ω | 2,62 Ω | U : I | T56 |
| fy6-8-L1-08 | 0,38 Ω | 3 Ω | E : I | T57 |
| fy6-8-L2-01 | 1 Ω | 21,5 Ω | U : I, 1. mittaus | T56 |
| fy6-8-L2-01 | 1 Ω | 4,625 Ω | U : I, 2. mittaus | T56 |
| fy6-8-L2-03 | 3 W | 6,75 W | ilman sisäistä R | T58 |
| fy6-8-L2-03 | 3 W | 4,5 W | E·I | T59 |
| fy6-8-L2-04 | 1 A | 1,25 A | ilman sisäistä R | T58 |
| fy6-8-L2-04 | 1 A | 1,111 A | yksi sisäinen R | T60 |
| fy6-8-L2-09 | 0,02 Ω | 0,22 Ω | U : I pisteestä 50 A | T56 |
| fy6-8-L2-09 | 0,02 Ω | 0,028 Ω | U : I pisteestä 250 A | T56 |
| fy6-8-L3-01 | 0,75 A | 1,5 A | lampun virta | T61 |
| fy6-8-L3-02 | 0,3158 A | 0,9474 A | kaikki samaan suuntaan | T62 |
| fy6-8-L3-02 | 0,3158 A | 0,375 A | ilman sisäistä R | T58 |
| fy6-9-L1-02 | 10800 C | 3000 C | mAh-luku | T63 |
| fy6-9-L1-02 | 10800 C | 3 C | Ah-luku | T63 |
| fy6-9-L1-05 | 4 Ah | 5 Ah | 2,0 A koko ajan | T4 |
| fy6-9-L1-05 | 4 Ah | 5,5 Ah | akselin lukemat kestoina | T47 |
| fy6-9-L2-01 | 5 A | 36 A | lähdejännite puuttuu | T64 |
| fy6-9-L2-01 | 5 A | 5,556 A | sisäinen R puuttuu | T65 |
| fy6-9-L2-02 | 0,2 Ω | 1 Ω | kokonaisresistanssi | T66 |
| fy6-9-L2-02 | 0,2 Ω | 3,367 Ω | lähdejännite puuttuu | T64 |
| fy6-9-L2-03 | 97,5 min | 150 min | 0–100 % | T67 |
| fy6-9-L2-03 | 97,5 min | 120 min | 0–80 % | T67 |
| fy6-9-L2-04 | 84 % | 119 % | väärin päin | T68 |
| fy6-9-L2-06 | 1,5 Wh | 12,6 Wh | opiskelijan väite | T69 |
| fy6-9-L2-06 | 1,5 Wh | 11,1 Wh | lähdejännitteen osa | T70 |
| fy6-9-L2-08 | 61,05 Wh | 5,5 Wh | varaus energian sijaan | T7 |
| fy6-9-L2-08 | 61,05 Wh | 94,35 Wh | akselin lukemat kestoina | T47 |
| fy6-9-L3-01 | 1,28 kertaa | 2,564 kertaa | koko kapasiteetti | T71 |
| fy6-9-L3-02 | 33,3 % | 50 % | vertailu loppuvirtaan | T72 |
| fy6-9-L3-03 | 3,24 kJ | 1,62 kJ | RIt ilman neliötä | T38 |
| fy6-10-L1-02 | 2,107 mN | 0,08426 mN | r ilman neliötä | T73 |
| fy6-10-L1-02 | 2,107 mN | 2,107 · 10^-4 mN | cm muuntamatta | T74 |
| fy6-10-L1-05 | 0,2876 N | 0,1438 N | r ilman neliötä | T73 |
| fy6-10-L1-09 | 0,2247 mN | 0,008988 mN | r ilman neliötä | T73 |
| fy6-10-L2-01 | 6,36 cm | 0,4045 cm | neliöjuuri puuttuu | T45 |
| fy6-10-L2-02 | 0,576 mN | 1,44 mN | r ilman neliötä | T73 |
| fy6-10-L2-02 | 0,576 mN | 22,5 mN | väärin päin | T75 |
| fy6-10-L2-03 | 0,2022 mN | 0,6067 mN | alkuvaraukset | T76 |
| fy6-10-L2-03 | 0,2022 mN | 0,8089 mN | ei jaettu | T77 |
| fy6-10-L2-04 | 36,94 nC | 11,79 nC | massa painona | T78 |
| fy6-10-L2-07 | 0,9587 mN | 0,02876 mN | opiskelijan kaava | T69 |
| fy6-10-L2-09 | 30 nC | 150 nC | r ilman neliötä | T73 |
| fy6-10-L3-01 | 0,719 mN | 0,3595 mN | vain yksi voima | T79 |
| fy6-10-L3-01 | 0,719 mN | 0 mN | voimat kumoutuvat | T80 |
| fy6-10-L3-03 | 8 cm | 4 cm | etäisyys toisesta | T81 |
| fy6-10-L3-04 | 33,85 cm | 7,293 cm | varausten välissä | T82 |
| fy6-10-L3-05 | 40,88 nC | 20,44 nC | r = L sin θ | T83 |
| fy6-11-L2-01 | 2 mN | 0,018 mN | d puuttuu | T84 |
| fy6-11-L2-02 | 15 kV | 300 kV | E jännitteenä | T84 |
| fy6-11-L2-03 | 20,39 kertaa | 200 kertaa | massa painona | T85 |
| fy6-11-L2-04 | 0,45 mN | 0,05 mN | kääntäen | T86 |
| fy6-11-L2-04 | 0,45 mN | 1,35 mN | neliöllinen | T87 |
| fy6-11-L2-06 | 0,12 mN | 0,48 mN | opiskelijan d | T69 |
| fy6-11-L3-01 | 337,5 V | 600 V | suoraan verrannollinen | T88 |
| fy6-11-L3-02 | 4194 km/s | 2965 km/s | kerroin 2 puuttuu | T89 |
| fy6-11-L3-03 | 23,06 nC | 130,8 nC | kulma puuttuu | T90 |
| fy6-11-L3-05 | 1,667 mm | 3,333 mm | ½ puuttuu | T91 |
| fy6-12-L1-04 | 0,18 mJ | 0,24 mJ | vain V_A | T92 |
| fy6-12-L1-04 | 0,18 mJ | 0,3 mJ | potentiaalit yhteen | T92 |
| fy6-12-L1-08 | 900 eV | 450 eV | +e | T93 |
| fy6-12-L2-02 | -120 eV | -300 eV | koko jännite | T94 |
| fy6-12-L2-03 | 4,392 · 10^5 m/s | 3,105 · 10^5 m/s | +e | T93 |
| fy6-12-L2-04 | 284,3 V | 568,6 V | ½ puuttuu | T89 |
| fy6-12-L3-01 | 6,798 · 10^6 m/s | 7,764 · 10^6 m/s | V_B erona | T95 |
| fy6-12-L3-02 | 42,86  | 1837  | neliöjuuri puuttuu | T96 |
| fy6-12-L3-03 | 4,335 mm | 15,66 mm | kuljettu matka | T97 |
| fy6-12-L3-04 | 2,78 mm | 5,56 mm | ½ puuttuu | T91 |
| fy6-13-L1-03 | 0,2816 J | 0,5632 J | ½ puuttuu | T125 |
| fy6-13-L1-03 | 0,2816 J | 0,0176 J | neliö puuttuu | T99 |
| fy6-13-L1-05 | 360 µJ | 720 µJ | QU | T98 |
| fy6-13-L1-08 | 144 mJ | 72 mJ | ½C(ΔU)² | T100 |
| fy6-13-L1-08 | 144 mJ | 162 mJ | loppuenergia | T101 |
| fy6-13-L2-03 | 100 µF | 50 µF | kerroin 2 puuttuu | T125 |
| fy6-13-L2-03 | 100 µF | 2 · 10^5 µF | neliö puuttuu | T99 |
| fy6-13-L2-04 | 72,9 s | 145,8 s | ½ puuttuu | T125 |
| fy6-13-L2-04 | 72,9 s | 27 s | neliö puuttuu | T99 |
| fy6-13-L2-07 | 63,4 mJ | 127 mJ | opiskelijan väite | T69 |
| fy6-13-L2-08 | 367,5 µJ | 735 µJ | ½ puuttuu | T98 |
| fy6-13-L2-08 | 367,5 µJ | 420 µJ | Q suoran päästä | T102 |
| fy6-13-L2-09 | 72 mJ | 144 mJ | ½ puuttuu | T125 |
| fy6-13-L3-01 | 15 µJ | 30 µJ | loppuenergia | T101 |
| fy6-13-L3-01 | 15 µJ | -7,5 µJ | U vakiona | T103 |
| fy6-13-L3-02 | 1,518 µC | 1,848 µC | loppuvaraus | T104 |
| fy6-13-L3-04 | 48,6 kW | 97,2 kW | ½ puuttuu | T125 |
| fy6-14-L1-02 | 95 Ω | 250 Ω | koko jännite vastukselle | T22 |
| fy6-14-L1-03 | 8,3 mA | 9 mA | diodin jännite puuttuu | T22 |
| fy6-14-L2-01 | 9 V | 0 V | ei virtaa → ei jännitettä | T105 |
| fy6-14-L2-02 | 250 Ω | 350 Ω | yksi LED | T106 |
| fy6-14-L2-02 | 250 Ω | 450 Ω | LEDit puuttuvat | T22 |
| fy6-14-L2-07 | 386,7 Ω | 600 Ω | opiskelijan väite | T69 |
| fy6-14-L3-01 | 36 % | 20 % | LEDin jännite puuttuu | T22 |
| fy6-14-L3-01 | 36 % | 56,25 % | vertailu loppuarvoon | T72 |
| fy6-14-L3-03 | 25 % | 75 % | LEDien osuus | T107 |
| fy6-2-L1-01 | 0,0823 V | 0,0623 V | numerot puuttuvat | T108 |
| fy6-2-L1-02 | 1,663 mA | 1,463 mA | numerot puuttuvat | T108 |
| fy6-2-L1-05 | 0,009935 V | 0,007935 V | numerot puuttuvat | T108 |
| fy6-2-L1-08 | 0,0499 V | 0,0299 V | numerot puuttuvat | T108 |
| fy6-2-L2-01 | 10,57 % | 2 % | numerot puuttuvat | T108 |
| fy6-2-L2-02 | 0,001075 A | 8,75 · 10^-4 A | numerot puuttuvat | T108 |
| fy6-2-L2-04 | 9 V | 0 V | lamppu pimeä → 0 V | T109 |
| fy6-15-L1-05 | 51,2 W | 3,2 W | RI ilman neliötä | T38 |
| fy6-15-L2-01 | 480 W | 3680 W | koko ryhmän teho | T110 |
| fy6-15-L2-02 | 22,68 W | 1,763 · 10^5 W | verkkojännite johdon yli | T111 |
| fy6-15-L2-02 | 22,68 W | 2,609 W | RI ilman neliötä | T38 |
| fy6-15-L3-01 | 4,84 kertaa | 2,2 kertaa | neliö puuttuu | T121 |
| fy6-15-L3-02 | 2,266 mA | 153,3 mA | vain keho | T112 |
| fy6-15-L3-05 | 6,167 kΩ | 7,667 kΩ | kehoa ei vähennetty | T66 |
| fy6-16-L1-01 | 41,6 kWh | 51,2 kWh | 80 % koko akusta | T113 |
| fy6-16-L1-03 | 15,94 A | 47,83 A | yksi vaihe | T114 |
| fy6-16-L1-05 | 88 % | 113,6 % | väärin päin | T68 |
| fy6-16-L1-08 | 64 W | 4 W | RI ilman neliötä | T38 |
| fy6-16-L2-01 | 27,5 kWh | 33 kWh | 11 kW koko ajan | T115 |
| fy6-16-L2-02 | 10,87 h | 9,783 h | hyötysuhde puuttuu | T116 |
| fy6-16-L2-02 | 10,87 h | 8,804 h | hyötysuhde väärin päin | T117 |
| fy6-16-L2-02 | 10,87 h | 18,12 h | koko akku | T67 |
| fy6-16-L2-03 | 11,5 A | 13,04 A | kiukaan virta | T118 |
| fy6-16-L2-04 | 6,528 V | 3,264 V | yksi johdin | T119 |
| fy6-16-L2-06 | 5,288 h | 8,108 h | opiskelijan lasku | T69 |
| fy6-16-L2-06 | 5,288 h | 4,865 h | hyötysuhde puuttuu | T116 |
| fy6-16-L2-09 | 2,72 € | 17 € | energia hinnan sijaan | T51 |
| fy6-16-L3-01 | 59,65 € | 45 € | hyötysuhteiden erotus | T120 |
| fy6-16-L3-02 | 156 % | 60 % | verrannollinen I:hin | T121 |
| fy6-16-L3-02 | 156 % | 256 % | uusi/vanha | T122 |
| fy6-16-L3-03 | 7,157 A | 21,47 A | yksi vaihe | T114 |
| fy6-16-L3-03 | 7,157 A | 6,441 A | hyötysuhde puuttuu | T116 |
| fy6-16-L3-05 | 7,609 A | 17,39 A | muiden laitteiden virta | T123 |

## Tekstit

| Teksti | fi | en | fi-easy |
|---|---|---|---|
| T1 | Aika on sijoitettu tunteina. Ampeeri on coulombia sekunnissa: missä yksikössä ajan pitää olla? | The time went in as hours. An ampere is a coulomb per second: which unit must the time be in? | Laitoit ajan tunteina. Ampeeri on coulombia sekunnissa. Missä yksikössä ajan pitää olla? |
| T2 | Katso virran yksikköä. Onko se ampeeri vai milliampeeri? | Look at the unit of the current. Is it amperes or milliamperes? | Katso virran yksikköä. Onko se ampeeri vai milliampeeri? |
| T3 | Aika näyttää olevan minuutteina. Missä yksikössä sen pitää olla, kun virta on ampeereina tai teho watteina? | The time seems to be in minutes. Which unit must it be in when the current is in amperes or the power in watts? | Aika näyttää olevan minuutteina. Missä yksikössä ajan pitää olla? |
| T4 | Käytit yhtä virran arvoa koko ajalle. Lue kuvaajasta, kuinka kauan kukin virta kestää, ja laske osat erikseen. | You used one current value for the whole time. Read from the graph how long each current lasts and work out the parts separately. | Käytit yhtä virtaa koko ajalle. Katso kuvaajasta, kuinka kauan kukin virta kestää. Laske osat erikseen. |
| T5 | Tarkista pinta-ala siltä väliltä, jossa virta pienenee. Onko alue suorakulmio? | Check the area over the interval where the current falls. Is that region a rectangle? | Katso väliä, jossa virta pienenee. Onko alue suorakulmio? |
| T6 | Osa kuvaajan alle jäävästä alueesta puuttuu. Mitä tapahtuu sillä välillä, jossa virta pienenee? | Part of the area under the graph is missing. What happens over the interval where the current falls? | Osa alueesta puuttuu. Mitä tapahtuu, kun virta pienenee? |
| T7 | Laskit varauksen. Mitä jännite kertoo energiasta jokaista coulombia kohti? | You worked out the charge. What does the voltage tell you about the energy per coulomb? | Laskit varauksen. Mitä jännite kertoo energiasta? |
| T8 | Vertasit vain varauksia. Energiaan vaikuttaa myös se, millä jännitteellä varaus siirtyy. | You compared only the charges. The energy also depends on the voltage at which the charge moves. | Vertasit vain varauksia. Energiaan vaikuttaa myös jännite. |
| T9 | Vertasit vain jännitteitä. Paristot eivät luovuta yhtä suurta varausta. | You compared only the voltages. The batteries do not deliver the same charge. | Vertasit vain jännitteitä. Paristoista tulee eri määrä varausta. |
| T10 | Tarkista poikkipinta-alan yksikkö. Montako neliömetriä on yksi neliömillimetri? | Check the unit of the cross-sectional area. How many square metres is one square millimetre? | Tarkista pinta-alan yksikkö. Kuinka monta neliömetriä on yksi neliömillimetri? |
| T11 | Mitä resistanssille tapahtuu, kun lanka pitenee? Mitä se merkitsee virralle samalla jännitteellä? | What happens to the resistance when the wire gets longer? What does that mean for the current at the same voltage? | Mitä resistanssille tapahtuu, kun lanka on pidempi? Mitä virralle tapahtuu? |
| T12 | Virta ei pysy ennallaan, kun lanka vaihtuu. Mikä langan ominaisuus muuttui? | The current does not stay the same when the wire is changed. Which property of the wire changed? | Virta ei pysy samana. Mikä langassa muuttui? |
| T13 | Kun jännite kasvaa ja resistanssi pysyy samana, kasvaako vai pieneneekö virta? | When the voltage rises and the resistance stays the same, does the current rise or fall? | Jännite kasvaa ja resistanssi pysyy samana. Kasvaako vai pieneneekö virta? |
| T14 | Mieti, kumpi jaetaan kummalla. Mikä on resistanssin yksikkö voltin ja ampeerin avulla? | Think about which is divided by which. What is the unit of resistance in volts and amperes? | Mieti, kumpi jaetaan kummalla. Miten ohmi saadaan voltista ja ampeerista? |
| T15 | Katso, onko annettu halkaisija vai säde. Kumpaa ympyrän pinta-alan kaava käyttää? | Check whether you were given the diameter or the radius. Which one does the area formula of a circle use? | Onko annettu halkaisija vai säde? Kumpaa ympyrän pinta-ala tarvitsee? |
| T16 | Langan poikkileikkaus on ympyrä. Miten ympyrän pinta-ala lasketaan? | The cross-section of the wire is a circle. How is the area of a circle calculated? | Langan poikkileikkaus on ympyrä. Miten ympyrän pinta-ala lasketaan? |
| T17 | Pidensit lankaa, mutta tilavuus pysyy samana. Mitä silloin tapahtuu poikkipinta-alalle? | You lengthened the wire, but its volume stays the same. What happens to the cross-sectional area then? | Lanka pitenee, mutta tilavuus pysyy samana. Mitä poikkipinta-alalle tapahtuu? |
| T18 | Laskit kuin vastukset olisivat sarjassa. Katso, kulkeeko sama virta niiden läpi vai onko niillä sama jännite. | You calculated as if the resistors were in series. Check whether the same current goes through them or whether they have the same voltage. | Laskit kuin vastukset olisivat sarjassa. Ovatko ne sarjassa vai rinnan? |
| T19 | Tulos on käänteisluku. Rinnankytkennän kaava antaa ensin suureen 1/R. Mitä sille pitää vielä tehdä? | This is a reciprocal. The parallel formula gives 1/R first. What still has to be done with it? | Sait luvun 1/R. Mitä sille pitää vielä tehdä? |
| T20 | Laskit kuin vastukset olisivat rinnan. Onko virralla kytkennässä haaroja? | You calculated as if the resistors were in parallel. Does the current have branches in this circuit? | Laskit kuin vastukset olisivat rinnan. Jakautuuko virta haaroihin? |
| T21 | Laskit vain yhden vastuksen virran. Mitä muuta piirissä vaikuttaa paristosta lähtevään virtaan? | You worked out the current with only one resistor. What else in the circuit affects the current from the battery? | Laskit vain yhden vastuksen avulla. Mitä muuta piirissä on? |
| T22 | Vastukselle ei jää koko lähteen jännitettä. Mikä osa jännitteestä on jo lampulla, LEDillä tai diodilla? | The resistor does not get the whole source voltage. Which part of the voltage is already across the lamp, LED or diode? | Vastus ei saa koko jännitettä. Kuinka paljon jännitettä on lampussa, LEDissä tai diodissa? |
| T23 | Tämä on toisen komponentin resistanssi. Kysyttiin sarjaan lisättävää vastusta. Mikä jännite on sen yli? | This is the resistance of the other component. The question asks for the resistor added in series. What voltage is across it? | Tämä on lampun resistanssi. Kysytään lisävastusta. Mikä jännite on sen yli? |
| T24 | Tämä on koko kytkennän resistanssi. Kysyttiin yhden osan resistanssia. | This is the resistance of the whole circuit. The question asks for the resistance of one part. | Tämä on koko piirin resistanssi. Kysytään yhden osan resistanssia. |
| T25 | Tämä on paristosta lähtevä kokonaisvirta. Mitä virralle tapahtuu haarautumispisteessä? | This is the total current from the battery. What happens to the current at the junction? | Tämä on koko virta. Mitä virralle tapahtuu haaroituksessa? |
| T26 | Laskit kaikki kolme vastusta sarjaan. Katso kuvasta, mitkä vastukset ovat samojen haarautumispisteiden välissä. | You treated all three resistors as in series. Look in the figure for the resistors that lie between the same two junctions. | Laskit kaikki vastukset sarjaan. Katso kuvasta, mitkä vastukset ovat rinnan. |
| T27 | Suhde on väärin päin. Kummassa kytkennässä virta on suurempi? | The ratio is the wrong way round. In which connection is the current larger? | Suhde on väärin päin. Kummassa virta on suurempi? |
| T28 | Tämä on pienemmän vastuksen resistanssi. Kumpaa kysyttiin? | This is the resistance of the smaller resistor. Which one was asked for? | Tämä on pienempi vastus. Kumpaa kysyttiin? |
| T29 | Tämä on potentiaali vasta ensimmäisen vastuksen jälkeen. Mitä tapahtuu ennen pistettä C? | This is the potential after the first resistor only. What happens before point C? | Tämä on potentiaali ensimmäisen vastuksen jälkeen. Mitä tapahtuu ennen pistettä C? |
| T30 | Mihin suuntaan potentiaali muuttuu vastuksessa, kun kuljetaan virran suuntaan? | Which way does the potential change across a resistor when you go in the direction of the current? | Kasvaako vai pieneneekö potentiaali vastuksessa virran suuntaan? |
| T31 | Tämä on potentiaalin muutos. Mistä potentiaalista lähdettiin? | This is the change in potential. What potential did you start from? | Tämä on potentiaalin muutos. Mikä oli potentiaali alussa? |
| T32 | Tämä on toisen vastuksen jännite. Katso, kumman vastuksen yli johdon potentiaali nollakohdasta mitataan. | This is the voltage of the other resistor. Check across which resistor the wire's potential is measured from the zero point. | Tämä on toisen vastuksen jännite. Kumman vastuksen yli potentiaali lasketaan nollakohdasta? |
| T33 | Nollakohta on nyt lähteen plusnavassa. Minkä vastuksen yli kuljet, kun siirryt nollakohdasta kysyttyyn johtoon? | The zero point is now at the plus terminal. Which resistor do you cross when you go from the zero point to the wire asked about? | Nollakohta on plusnavassa. Minkä vastuksen läpi kuljet nollakohdasta johtoon? |
| T34 | Koko lähteen jännite ei ole nollakohdan ja miinusnavan välissä. Kulje nollakohdasta miinusnavalle: minkä vastusten läpi kuljet? | The whole source voltage is not between the zero point and the minus terminal. Walk from the zero point to the minus terminal: which resistors do you pass? | Kulje nollakohdasta miinusnavalle. Minkä vastusten läpi kuljet? |
| T35 | Tämä on vain yhden vastuksen jännite. Kulje nollakohdasta miinusnavalle: mitkä vastukset ovat välissä? | This is the voltage of one resistor only. Walk from the zero point to the minus terminal: which resistors are in between? | Tämä on vain yhden vastuksen jännite. Mitkä vastukset ovat välissä? |
| T36 | Tämä on uusi potentiaali. Kysyttiin, kuinka paljon se muuttuu. | This is the new potential. The question asks how much it changes. | Tämä on uusi potentiaali. Kysytään muutosta. |
| T37 | Tämä on rinnankytkennän yhteinen resistanssi. Mikä on kuorman resistanssi, jos R₂ on sen rinnalla? | This is the combined resistance of the parallel part. What is the load resistance if R₂ is in parallel with it? | Tämä on rinnankytkennän yhteinen resistanssi. Kysytään kuormaa, joka on R₂:n rinnalla. |
| T38 | Tehon kaavassa virta on toisessa potenssissa. Tarkista, että huomioit neliön. Mikä yksikkö tuloksellesi tulisi ilman neliötä? | The current is squared in the power formula. Check that you included the square. What unit would your result have without it? | Tehon kaavassa virta on potenssissa kaksi. Muistitko neliön? |
| T39 | Tehon kaavassa jännite on toisessa potenssissa. Muistitko neliön? | The voltage is squared in the power formula. Did you include the square? | Tehon kaavassa jännite on potenssissa kaksi. Muistitko neliön? |
| T40 | Teho riippuu virran neliöstä. Kokeile kahta kuvaajan pistettä: saatko samalla laskulla saman resistanssin? | The power depends on the square of the current. Try two points of the graph: does your calculation give the same resistance? | Teho riippuu virran neliöstä. Laske kahdesta pisteestä. Saatko saman tuloksen? |
| T41 | Jännite kolminkertaistuu. Kasvaako teho samassa suhteessa, kun myös virta muuttuu? | The voltage triples. Does the power grow in the same ratio when the current changes too? | Jännite on kolme kertaa suurempi. Muuttuuko myös virta? |
| T42 | Käytit koko lähteen jännitettä yhdelle osalle. Kuinka suuri osa jännitteestä on juuri sen yli? | You used the whole source voltage for one part. How much of the voltage is across that part? | Käytit koko jännitettä yhdelle vastukselle. Kuinka paljon jännitettä on sen yli? |
| T43 | Tämä on toisen komponentin teho. Kumpaa kysyttiin? | This is the power of the other component. Which one was asked for? | Tämä on toisen osan teho. Kumpaa kysyttiin? |
| T44 | Tämä on koko kytkennän teho. Kysyttiin yhden osan tehoa. | This is the power of the whole circuit. The question asks for the power of one part. | Tämä on koko piirin teho. Kysytään yhden osan tehoa. |
| T45 | Ratkaisit suureen neliön. Mitä laskutoimitusta vielä tarvitaan? | You solved for the square of the quantity. Which operation is still needed? | Sait suureen toiseen potenssiin. Mitä pitää vielä tehdä? |
| T46 | Aika on sijoitettu minuutteina. Joule on wattisekunti. | The time went in as minutes. A joule is a watt-second. | Laitoit ajan minuutteina. Joule on wattisekunti. |
| T47 | Käytit kuvaajan aika-akselin lukemia vaiheiden kestoina. Kuinka kauan kukin vaihe kestää? | You used the time readings on the axis as the durations of the stages. How long does each stage last? | Käytit akselin lukemia vaiheiden kestoina. Kuinka kauan kukin vaihe kestää? |
| T48 | Lampun nimellisteho pätee nimellisjännitteellä. Saako lamppu tässä koko verkkojännitteen? | The rated power applies at the rated voltage. Does the lamp get the whole mains voltage here? | Nimellisteho pätee nimellisjännitteellä. Saako lamppu tässä koko jännitteen? |
| T49 | Tarkista opiskelijan kaava yksiköillä: antaako energia kertaa teho ajan? | Check the student's formula with units: does energy times power give a time? | Tarkista yksiköt. Saadaanko aika, kun energia kerrotaan teholla? |
| T50 | Säästö on kahden lampun energioiden ero. Laskit vain yhden lampun energian. | The saving is the difference between the energies of the two lamps. You worked out only one. | Säästö on kahden lampun ero. Laskit vain yhden lampun. |
| T51 | Tämä on energia kilowattitunteina. Kysyttiin hintaa. | This is the energy in kilowatt-hours. The question asks for the cost. | Tämä on energia. Kysytään hintaa. |
| T52 | Kaikki laskun rahat eivät ole kulutetusta energiasta. Mitä summaan kuuluu, joka ei riipu kulutuksesta? | Not all of the bill pays for energy used. What in the total does not depend on consumption? | Koko lasku ei ole energian hintaa. Mikä osa ei riipu kulutuksesta? |
| T53 | Tämä on teho kilowatteina. Kysyttiin energiaa yön ajalta. | This is the power in kilowatts. The question asks for the energy over the night. | Tämä on teho. Kysytään energiaa koko yöltä. |
| T54 | Tämä on sisäisen resistanssin jännite. Miten se liittyy lähdejännitteeseen ja napajännitteeseen? | This is the voltage across the internal resistance. How is it related to the source voltage and the terminal voltage? | Tämä on sisäisen resistanssin jännite. Kysytään napajännitettä. |
| T55 | Kun paristosta otetaan virtaa, onko napajännite suurempi vai pienempi kuin lähdejännite? | When current is drawn from the battery, is the terminal voltage higher or lower than the source voltage? | Kun paristo antaa virtaa, onko napajännite suurempi vai pienempi kuin lähdejännite? |
| T56 | Jännite jaettuna virralla antaa ulkoisen kuorman resistanssin. Sisäinen resistanssi näkyy siinä, miten napajännite muuttuu. | Voltage divided by current gives the resistance of the external load. The internal resistance shows in how the terminal voltage changes. | U : I antaa kuorman resistanssin. Katso, miten napajännite muuttuu. |
| T57 | Lähdejännite jaettuna virralla antaa koko piirin resistanssin. Mikä osa siitä on pariston sisällä? | Source voltage divided by current gives the resistance of the whole circuit. Which part of it is inside the battery? | Tämä on koko piirin resistanssi. Mikä osa on pariston sisällä? |
| T58 | Paristolla on sisäinen resistanssi. Mitä se tekee virralle? | The battery has internal resistance. What does it do to the current? | Paristolla on sisäinen resistanssi. Mitä se tekee virralle? |
| T59 | Tämä on pariston kehittämä teho. Kaikki siitä ei päädy lamppuun. | This is the power produced by the battery. Not all of it ends up in the lamp. | Tämä on pariston koko teho. Kaikki ei mene lamppuun. |
| T60 | Sarjassa on kaksi paristoa. Kuinka monen sisäisen resistanssin läpi virta kulkee? | There are two batteries in series. How many internal resistances does the current pass through? | Sarjassa on kaksi paristoa. Kuinka monta sisäistä resistanssia on? |
| T61 | Tämä on lampun virta. Miten virta jakautuu rinnakkaisille paristoille? | This is the current of the lamp. How is the current shared between the batteries in parallel? | Tämä on lampun virta. Miten se jakautuu kahdelle paristolle? |
| T62 | Yksi paristo on väärin päin. Vaikuttaako sen lähdejännite samaan suuntaan kuin muiden? | One battery is the wrong way round. Does its source voltage act in the same direction as the others? | Yksi paristo on väärin päin. Vaikuttaako se samaan suuntaan kuin muut? |
| T63 | Akun merkintä on varaus muussa yksikössä. Kuinka monta coulombia on yksi ampeeritunti? | The battery rating is a charge in another unit. How many coulombs is one ampere-hour? | Akun luku on varaus. Kuinka monta coulombia on yksi ampeeritunti? |
| T64 | Akulla on oma lähdejännite, joka vastustaa laturia. Mikä jännite jää resistanssien yli? | The battery has its own source voltage that opposes the charger. What voltage is left across the resistances? | Akun lähdejännite vastustaa laturia. Mikä jännite jää resistansseille? |
| T65 | Virtaa rajoittaa myös akun sisäinen resistanssi. | The battery's internal resistance also limits the current. | Myös akun sisäinen resistanssi rajoittaa virtaa. |
| T66 | Tämä on koko virtatien resistanssi. Mikä osa siitä kuuluu muille osille? | This is the resistance of the whole current path. Which part of it belongs to the other components? | Tämä on koko piirin resistanssi. Mikä osa kuuluu muille osille? |
| T67 | Tarkista, kuinka suuri osa akun kapasiteetista pitää ladata. Mistä varaustasosta aloitetaan ja mihin lopetetaan? | Check how much of the capacity has to be charged. At which state of charge do you start and stop? | Kuinka suuri osa akusta ladataan? Mistä aloitetaan ja mihin lopetetaan? |
| T68 | Hyötysuhde ei voi olla yli 100 %. Kumpi energia on saatu hyöty ja kumpi otettu energia? | An efficiency cannot exceed 100 %. Which energy is the useful one and which the one taken in? | Hyötysuhde ei voi olla yli 100 %. Kumpi energia jaetaan kummalla? |
| T69 | Sait saman tuloksen kuin opiskelija. Etsi hänen päättelystään kohta, joka ei pidä, ja laske se uudelleen. | You got the same result as the student. Find the step in their reasoning that does not hold and redo it. | Sait saman tuloksen kuin opiskelija. Missä hänen virheensä on? Laske uudelleen. |
| T70 | Tämä on akun lähdejännitettä vastaava energia. Kysyttiin resistansseissa lämmöksi muuttuvaa osaa. | This is the energy that goes with the battery's source voltage. The question asks for the part turned into heat in the resistances. | Tämä energia menee akkuun. Kysytään lämmöksi muuttuvaa osaa. |
| T71 | Lue ehto lyijyakun käytettävissä olevasta kapasiteetista. | Read the condition about the usable capacity of the lead-acid battery. | Lue, kuinka paljon lyijyakusta voi käyttää. |
| T72 | Mistä arvosta prosentit lasketaan, kun jokin pienenee: alkuarvosta vai loppuarvosta? | When something decreases, is the percentage taken of the starting value or the end value? | Prosentit lasketaan alkuarvosta vai loppuarvosta? |
| T73 | Coulombin laissa etäisyys on toisessa potenssissa. Tarkista kaava. | The distance is squared in Coulomb's law. Check the formula. | Coulombin laissa etäisyys on potenssissa kaksi. Tarkista kaava. |
| T74 | Tarkista etäisyyden yksikkö. Vakio k sisältää metrin. | Check the unit of the distance. The constant k contains the metre. | Tarkista etäisyyden yksikkö. Vakiossa k on metri. |
| T75 | Pallot siirtyvät kauemmas. Pitääkö voiman kasvaa vai pienentyä? | The spheres move further apart. Should the force grow or shrink? | Pallot ovat kauempana. Kasvaako vai pieneneekö voima? |
| T76 | Kosketuksen aikana varaus siirtyy pallojen välillä. Mitkä ovat pallojen varaukset sen jälkeen? | During contact charge moves between the spheres. What are their charges afterwards? | Kosketuksessa varaus siirtyy. Mitkä ovat varaukset sen jälkeen? |
| T77 | Kokonaisvaraus jakautuu kahdelle samanlaiselle pallolle. Kuinka paljon kumpikin saa? | The total charge is shared between two identical spheres. How much does each get? | Kokonaisvaraus jakautuu kahdelle pallolle. Kuinka paljon kumpikin saa? |
| T78 | Paino on voima. Missä yksikössä se on, ja miten se saadaan massasta? | Weight is a force. What is its unit, and how do you get it from the mass? | Paino on voima. Miten se saadaan massasta? |
| T79 | Laskit yhden varauksen aiheuttaman voiman. Mihin suuntiin kumpikin varaus työntää tai vetää? | You worked out the force from one charge. In which directions do the two charges push or pull? | Laskit vain yhden voiman. Mihin suuntaan toinen varaus vaikuttaa? |
| T80 | Voimat eivät kumoa toisiaan automaattisesti. Piirrä kummankin voiman suunta. | The forces do not cancel automatically. Draw the direction of each force. | Voimat eivät aina kumoa toisiaan. Piirrä niiden suunnat. |
| T81 | Tarkista, kumpaa varausta lähempänä kohta on ja kummasta varauksesta etäisyys mitataan. | Check which charge the point is closer to, and from which charge the distance is measured. | Kumpaa varausta lähempänä kohta on? Mistä etäisyys mitataan? |
| T82 | Tässä kohdassa voimat ovat samaan suuntaan. Tarkista suunnat kolmella alueella. | At this point the forces act in the same direction. Check the directions in the three regions. | Tässä voimat ovat samaan suuntaan. Tarkista suunnat kolmella alueella. |
| T83 | Piirrä kuva ja tarkista pallojen välinen etäisyys: kumpikin lanka on poikkeutettu. | Check the distance between the spheres in a sketch: both threads are deflected. | Piirrä kuva. Molemmat langat ovat vinossa. Kuinka kaukana pallot ovat? |
| T84 | Kentänvoimakkuus ei ole sama asia kuin jännite. Mikä merkitys levyjen etäisyydellä on? | The field strength is not the same as the voltage. What role does the plate separation play? | Kentänvoimakkuus ei ole sama kuin jännite. Mihin levyjen etäisyyttä tarvitaan? |
| T85 | Paino on voima, massa ei. Mitä massalle pitää tehdä? | Weight is a force, mass is not. What has to be done with the mass? | Paino on voima. Massa ei ole voima. Mitä massalle pitää tehdä? |
| T86 | Levyt siirtyvät lähemmäs ja jännite pysyy. Mitä kentälle tapahtuu? | The plates move closer and the voltage stays. What happens to the field? | Levyt ovat lähempänä. Mitä kentälle tapahtuu? |
| T87 | Tämä on tasainen kenttä, ei pistevaraus. Miten E riippuu levyjen etäisyydestä? | This is a uniform field, not a point charge. How does E depend on the plate separation? | Kenttä on tasainen. Miten E riippuu levyjen etäisyydestä? |
| T88 | Varaus kasvaa ja massa pysyy. Tarvitaanko leijumiseen suurempi vai pienempi jännite? | The charge grows and the mass stays. Is a larger or a smaller voltage needed to keep it floating? | Varaus kasvaa. Tarvitaanko suurempi vai pienempi jännite? |
| T89 | Liike-energian kaavassa on kerroin, joka näyttää puuttuvan tai tulevan väärin päin. | The kinetic energy formula has a factor that seems to be missing or applied the wrong way round. | Liike-energian kaavassa on kerroin ½. Muistitko sen? |
| T90 | Pallo on tasapainossa kolmen voiman vaikutuksesta. Piirrä ne ja katso, miten kulma vaikuttaa. | Three forces keep the ball in equilibrium. Draw them and see how the angle comes in. | Piirrä palloon vaikuttavat kolme voimaa. Miten kulma vaikuttaa? |
| T91 | Matka tasaisesti kiihtyvässä liikkeessä: tarkista kaavan kerroin. | Distance in uniformly accelerated motion: check the factor in the formula. | Kiihtyvän liikkeen matkan kaavassa on kerroin. Tarkista se. |
| T92 | Työ riippuu potentiaalierosta. Kummasta kohdasta lähdettiin ja mihin päädyttiin? | Work depends on the potential difference. Where did the charge start and where did it end? | Työ riippuu potentiaalierosta. Mistä varaus lähti ja mihin se meni? |
| T93 | Katso, kuinka monta alkeisvarausta hiukkasella on. | Check how many elementary charges the particle carries. | Kuinka monta alkeisvarausta hiukkasella on? |
| T94 | Kohta P ei ole positiivisella levyllä. Mikä on potentiaali juuri kohdassa P? | Point P is not on the positive plate. What is the potential at P itself? | Kohta P ei ole levyllä. Mikä potentiaali on kohdassa P? |
| T95 | Elektroni saa energiaa potentiaalierosta, ei loppukohdan potentiaalista. | The electron gains energy from the potential difference, not from the potential at the end point. | Energia tulee potentiaalierosta. Älä käytä vain loppupisteen potentiaalia. |
| T96 | Liike-energiat ovat yhtä suuret, ja nopeus on liike-energiassa toisessa potenssissa. | The kinetic energies are equal, and the speed is squared in the kinetic energy. | Liike-energiat ovat samat. Nopeus on kaavassa potenssissa kaksi. |
| T97 | Tämä on protonin kulkema matka. Kysyttiin, kuinka lähelle toista levyä se pääsee. | This is the distance the proton travels. The question asks how close it gets to the other plate. | Tämä on protonin kulkema matka. Kysytään etäisyyttä toiseen levyyn. |
| T98 | Kondensaattorin jännite kasvaa latauksen aikana nollasta loppuarvoon. Katso kuvaajan alle jäävän alueen muotoa. | The capacitor voltage rises from zero to its final value while charging. Look at the shape of the area under the graph. | Jännite kasvaa latauksessa nollasta. Katso alueen muotoa kuvaajan alla. |
| T99 | Energian kaavassa jännite on toisessa potenssissa. Muistitko neliön? | The voltage is squared in the energy formula. Did you include the square? | Energian kaavassa jännite on potenssissa kaksi. Muistitko neliön? |
| T100 | Energia riippuu jännitteen neliöstä. Voiko energian muutoksen laskea jännitteiden erotuksesta? | The energy depends on the square of the voltage. Can the change be worked out from the difference of the voltages? | Energia riippuu jännitteen neliöstä. Laske energia erikseen alussa ja lopussa. |
| T101 | Tämä on lopputilanne. Kysyttiin muutosta. | This is the final value. The question asks for the change. | Tämä on lopun arvo. Kysytään muutosta. |
| T102 | Lue varaus siitä kohdasta, jossa jännite on kysytty, älä suoran päästä. | Read the charge where the voltage has the value asked about, not at the end of the line. | Lue varaus kysytyn jännitteen kohdalta. Älä lue sitä suoran päästä. |
| T103 | Lähde on irrotettu. Mikä pysyy silloin vakiona: jännite vai varaus? | The source has been disconnected. What stays constant then, the voltage or the charge? | Lähde on irti. Pysyykö jännite vai varaus samana? |
| T104 | Tämä on kondensaattorin koko varaus lopussa. Kuinka paljon oli jo ennen lasia? | This is the capacitor's total charge at the end. How much was there already before the glass? | Tämä on koko varaus lopussa. Kuinka paljon varausta oli jo ennen? |
| T105 | LEDin läpi ei kulje virtaa. Mitä siitä seuraa vastuksen jännitteelle, ja minne pariston jännite jää? | No current flows through the LED. What does that mean for the resistor's voltage, and where does the battery voltage go? | Virtaa ei kulje. Mikä on vastuksen jännite? Missä pariston jännite on? |
| T106 | Sarjassa on kaksi LEDiä. Kuinka suuri jännite vastukselle jää? | There are two LEDs in series. How much voltage is left for the resistor? | Sarjassa on kaksi LEDiä. Kuinka paljon jännitettä vastukselle jää? |
| T107 | Kysyttiin vastuksen osuutta. Minkä komponenttien jännitettä käytit? | The question asks for the resistor's share. Which components' voltage did you use? | Kysytään vastuksen osuutta. Minkä osien jännitettä käytit? |
| T108 | Virherajassa on kaksi osaa. Huomioitko kummankin? | The error limit has two parts. Did you include both? | Virherajassa on kaksi osaa. Laskitko molemmat? |
| T109 | Virta on hyvin pieni, koska mittarin resistanssi on suuri. Minne pariston jännite jakautuu? | The current is very small because the meter's resistance is large. Where does the battery voltage go? | Virta on hyvin pieni. Mihin pariston jännite jakautuu? |
| T110 | Tämä on koko ryhmän suurin teho. Mitä ryhmässä on jo päällä? | This is the maximum power of the whole circuit. What is already switched on? | Tämä on koko ryhmän suurin teho. Mitä on jo päällä? |
| T111 | Verkkojännite ei ole johdon yli. Mikä on johdon läpi kulkeva virta? | The mains voltage is not across the cord. What current flows through the cord? | Koko verkkojännite ei ole johdossa. Mikä virta johdossa kulkee? |
| T112 | Virta kulkee muunkin kuin kehon läpi. Mitä virtatiellä on sen kanssa sarjassa? | The current passes through more than the body. What is in series with it on the current path? | Virta kulkee muunkin kuin kehon läpi. Mitä muuta on sarjassa? |
| T113 | Akussa on jo energiaa latauksen alussa. Kuinka suuri osa pitää lisätä? | The battery already holds energy at the start. Which share has to be added? | Akussa on jo energiaa. Kuinka suuri osa lisätään? |
| T114 | Latausasemassa on kolme vaihetta. Miten teho jakautuu niille? | The charging station has three phases. How is the power shared between them? | Vaiheita on kolme. Miten teho jakautuu? |
| T115 | Käytit yhtä tehoa koko latauksen ajan. Lue kuvaajasta, muuttuuko teho latauksen aikana. | You used one power value for the whole charging time. Check in the graph whether the power changes. | Käytit yhtä tehoa koko ajalle. Katso kuvaajasta, muuttuuko teho. |
| T116 | Hyötysuhde ei ole mukana. Ottaako asema verkosta enemmän vai vähemmän energiaa kuin akkuun varastoituu? | The efficiency is missing. Does the station take more or less energy from the grid than the battery stores? | Hyötysuhde puuttuu. Ottaako asema verkosta enemmän energiaa kuin akku saa? |
| T117 | Hyötysuhde on käytetty väärin päin. Verkosta otettu energia on suurempi kuin akkuun varastoitu. | The efficiency is applied the wrong way round. The energy taken from the grid is larger than the energy stored. | Hyötysuhde on väärin päin. Verkosta otetaan enemmän energiaa kuin akku saa. |
| T118 | Tämä on kiukaan virta yhdessä vaiheessa. Kuinka paljon pääsulakkeelle jää? | This is the stove's current in one phase. How much is left for the main fuse? | Tämä on kiukaan virta. Kuinka paljon virtaa jää latausasemalle? |
| T119 | Virta menee asemalle ja palaa. Kuinka pitkä on koko virtatie kaapelissa? | The current goes to the station and returns. How long is the whole path in the cable? | Virta menee ja palaa. Kuinka pitkä matka on kaapelissa? |
| T120 | Hyötysuhteiden erotus ei anna säästöä suoraan. Laske kummallekin erikseen verkosta otettu energia. | The difference of the efficiencies does not give the saving directly. Work out the energy from the grid for each case separately. | Laske verkosta otettu energia erikseen kummallekin tavalle. |
| T121 | Lämpenemisteho riippuu virran neliöstä. Kasvaako se samassa suhteessa kuin virta? | The heating power depends on the square of the current. Does it grow in the same ratio as the current? | Lämpöteho riippuu virran neliöstä. Kasvaako se yhtä paljon kuin virta? |
| T122 | Tämä kertoo, kuinka suuri uusi teho on vanhaan verrattuna. Kysyttiin kasvua. | This compares the new power with the old one. The question asks for the increase. | Tämä on uusi teho verrattuna vanhaan. Kysytään kasvua. |
| T123 | Tämä on talon muiden laitteiden virta. Kuinka paljon pääsulakkeelle jää? | This is the current of the other appliances. How much is left for the main fuse? | Tämä on muiden laitteiden virta. Kuinka paljon jää latausasemalle? |
| T124 | Laskit sisäiset resistanssit kuin paristot olisivat sarjassa. Miten paristot on tässä kytketty? | You added the internal resistances as if the batteries were in series. How are the batteries connected here? | Laskit kuin paristot olisivat sarjassa. Miten ne on kytketty? |
| T125 | Kondensaattorin jännite kasvaa latauksen aikana nollasta loppuarvoon. Minkä muotoinen alue jää jännitteen ja varauksen kuvaajan alle? | The capacitor voltage rises from zero to its final value while charging. What shape is the area under a graph of voltage against charge? | Jännite kasvaa latauksessa nollasta. Minkä muotoinen alue on jännitteen ja varauksen kuvaajan alla? |

## Avoimet kysymykset

1. **Laajuus.** Hyväksytäänkö kaikki kerralla? Suositus: kyllä, tekstit kerran (taulukko "Tekstit") ja arvot sellaisinaan.
2. **"Opiskelijan väite" -arvot** (tehtävät, joissa pyydetään korjaamaan annettu virheellinen ratkaisu). Suositus: pidetään; vihje kertoo vain, että tulos on sama kuin tehtävän virheellisessä ratkaisussa.
3. **Nolla virhearvona** (fy6-10-L3-01, fy6-14-L2-01, fy6-2-L2-04). Suositus: pidetään; toteutuksen PR:n pitää testata selaimessa, että vihje näkyy syötteellä 0.
4. **Jätetyt pois:** tehtävät, joissa virheen syy olisi arvaus, kaksi syytä antaisi saman luvun (esim. fy6-10-L1-04: 8,0 nC), virhe jäisi "lähellä"-alueelle (esim. fy6-12-L3-01 ilman alkunopeutta, 4 %) tai yleinen kymmenpotenssiviesti riittää. Suositus: ei lisätä vihjettä.
