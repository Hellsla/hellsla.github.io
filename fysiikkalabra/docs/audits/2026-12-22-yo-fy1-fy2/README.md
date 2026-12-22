# YO-hakemisto, FY1 ja FY2: kaksi lukijaa (työjono 47.5)

Päivä 2026-12-22. `yo/tehtavat.json` ei muutu tässä työssä. Koonti tehdään myöhemmin yhdessä PR:ssä.

## Tiedostot

- `rivit.json`: ensimmäisen lukijan rivit, samat kentät kuin `tehtavat.json`:ssa, kaikki `luonnos`. Alla olevia suosituksia ei ole viety tiedostoon.
- `osat.json`: rivien tehtävien kaikki osapisteet. Koonti tarvitsee ne, kun tehtävän `-`-rivi jaetaan osiin (muut osat tulevat riveiksi, joilla `luvut` on tyhjä).

## Menetelmä

- Luettiin YTL:n sivuilta kaikki 17 koekertaa (`kerrat.json`), vain Osa II:n tehtävät 2–11. Kokeista 2018-09 – 2021-03 on vain pisteytysohje, joten aihe on päätelty siitä.
- Toinen lukija oli erillinen alitekijä, joka ei nähnyt ensimmäisen luokitusta.
- Rivi otettiin, kun sen ydin onnistuu FY1:n ja FY2:n taidoilla, vaikka tilanne olisi myöhemmältä kurssilta (esimerkiksi mittausaineiston piirtäminen). Kiihtyvyyttä, E_k- tai E_p-lauseketta, työtä tai ominaislämpökapasiteettia vaativat kohdat jätettiin yleensä myöhemmille kursseille.
- Tehtävätekstiä tai pisteytysohjetta ei ole kopioitu; aiheet ovat omia.
- `yo_index.py` `validate` ja `check_online`: 0 virhettä väliaikaisessa koontikopiossa (rivit yhdistettynä `tehtavat.json`:iin).

## Täsmäys

| | Määrä |
|---|---|
| Ensimmäisen lukijan rivit | 77 |
| Toisen lukijan rivit | 111 |
| Molemmilla | 73 (95 % ensimmäisen riveistä) |
| Sama lukujen joukko | 47 (64 % yhteisistä) |
| Sama pääluku, eri sivuluvut | 20 |
| Eri pääluku | 6 |
| Vain ensimmäisellä | 4 |
| Vain toisella | 38 |

Sama pääluku yhteisistä riveistä: 92 %.

## A. Rivit, joilla lukujen joukko eroaa

E = ensimmäinen, T = toinen lukija. Sivu näyttää rivin vain sen luvuista **viimeisessä** ("Näkyy").

| Rivi | E | T | Näkyy E / T | Suositus |
|---|---|---|---|---|
| 2021-03-26 t2 2.2 | fy1-4 | fy1-4, fy1-5 | fy1-4 / fy1-5 | E |
| 2021-09-15 t2 2.1 | fy1-4 | fy1-4, fy1-5 | fy1-4 / fy1-5 | E |
| 2021-09-15 t2 2.2 | fy1-4, fy1-5 | fy1-4 | fy1-5 / fy1-4 | E |
| 2021-09-15 t9 9.2 | fy1-4 | fy1-4, fy1-8 | fy1-4 / fy1-8 | E |
| 2022-03-30 t9 9.1 | fy2-4, fy2-5, fy1-7 | fy2-4, fy2-5 | fy2-5 / fy2-5 | E |
| 2022-03-30 t9 9.2 | fy2-5, fy2-6 | fy2-5, fy2-4 | fy2-6 / fy2-5 | T: nettotuotto lasketaan lämpöarvosta (fy2-5) |
| 2022-03-30 t9 9.3 **(eri pääluku)** | fy2-4, fy2-6 | fy2-6, fy2-5, fy2-4 | fy2-6 / fy2-6 | E |
| 2022-03-30 t9 9.4 **(eri pääluku)** | fy2-4, fy2-5, fy1-7 | fy2-5, fy2-4 | fy2-5 / fy2-5 | E |
| 2023-03-24 t2 2.1 | fy1-4 | fy1-4, fy1-5 | fy1-4 / fy1-5 | E |
| 2024-03-27 t5 5.1 | fy1-4 | fy1-4, fy1-2 | fy1-4 / fy1-4 | E |
| 2024-03-27 t8 8.3 **(eri pääluku)** | fy2-6, fy2-1 | fy2-5, fy2-1 | fy2-6 / fy2-5 | E |
| 2024-03-27 t9 9.3 | fy1-4, fy2-3 | fy1-4 | fy2-3 / fy1-4 | E |
| 2024-09-24 t11 11.1 | fy1-3, fy1-8 | fy1-3 | fy1-8 / fy1-3 | T: lukematarkkuus on fy1-3:n asia |
| 2024-09-24 t11 11.3 | fy1-4, fy1-8 | fy1-4 | fy1-8 / fy1-4 | T: kuvaajan sääntö on fy1-4:n asia |
| 2024-09-24 t11 11.4 | fy1-4, fy1-8 | fy1-4, fy1-3 | fy1-8 / fy1-4 | T: sovite on fy1-4:n asia |
| 2024-09-24 t11 11.5 | fy1-8, fy1-4 | fy1-8, fy1-3 | fy1-8 / fy1-8 | E |
| 2025-03-21 t3 3.4 | fy2-4 | fy2-4, fy2-1 | fy2-4 / fy2-4 | E |
| 2025-09-17 t2 2.1 | fy1-4 | fy1-4, fy1-5 | fy1-4 / fy1-5 | E |
| 2025-09-17 t2 2.2 **(eri pääluku)** | fy1-5, fy1-4 | fy1-4, fy1-6 | fy1-5 / fy1-6 | E |
| 2025-09-17 t3 3.1 **(eri pääluku)** | fy2-1, fy2-6 | fy2-6 | fy2-6 / fy2-6 | E |
| 2025-09-17 t3 3.3 **(eri pääluku)** | fy2-4 | fy2-1, fy2-4 | fy2-4 / fy2-4 | E |
| 2026-03-25 t2 2.1 | fy1-4, fy2-6 | fy1-4 | fy2-6 / fy1-4 | T: pelkkä kuvaajan lukeminen |
| 2026-03-25 t2 2.2 | fy1-4, fy2-6 | fy1-4 | fy2-6 / fy1-4 | T: pelkkä kuvaajan lukeminen |
| 2026-03-25 t11 11.3 | fy1-2, fy1-4 | fy1-2 | fy1-4 / fy1-2 | T: yksikkötarkastelu on fy1-2:n asia |
| 2026-09-22 t2 2.1 | fy1-4 | fy1-4, fy1-3 | fy1-4 / fy1-4 | E |
| 2026-09-22 t2 2.3 | fy1-8, fy1-3 | fy1-8 | fy1-8 / fy1-8 | E |

## B. Vain ensimmäisellä lukijalla

Suositus: pidetään kaikki neljä.

| Rivi | Luvut | Aihe |
|---|---|---|
| 2020-03-26 t6 6.2 | fy2-1 | putoamisen energiaa koskevan väitteen arviointi |
| 2020-09-29 t4 4.1 | fy1-4 | jousen vetovoiman mittausaineiston graafinen esitys |
| 2020-09-29 t9 9.2 | fy1-5 | ultraäänipulssin kesto ja pienin mitattava etäisyys |
| 2024-03-27 t9 9.4 | fy2-4, fy2-6 | aurinkopaneelin hyötysuhdetta rajoittavat tekijät |

## C. Vain toisella lukijalla

| Rivi | Luvut | Aihe (toisen lukijan) | Suositus |
|---|---|---|---|
| 2018-09-28 t2 2.1 | fy1-4 | Jäähtymistä kuvaavan lämpötilakäyrän laatiminen mittaustuloksista | lisää: pelkkä kuvaajan piirtäminen (ensimmäisen lukijan huti) |
| 2019-09-26 t2 2.2 | fy1-4 | Lämpötilan määrittäminen sovitetun suoran avulla | lisää: sovitesuoran käyttö, kuten jo mukana oleva 2.1 |
| 2021-03-26 t10 10.2 | fy1-7 | Lämpenevän veden tilavuuden muutos tiheyksien avulla | lisää: massa ja tiheys, puhdas fy1-7 (ensimmäisen lukijan huti) |
| 2022-03-30 t11 11.1 | fy2-8 | Ilmakehän absorptio Maan lähettämässä säteilyssä | lisää: kasvihuonekaasujen absorptio kuuluu fy2-8:aan (rajatapaus) |
| 2018-09-28 t11 11.6 | fy2-3 | Jäähdytyksen vuotuisen sähköenergian arviointi tehon avulla | ei: lämpöoppi (FY3) |
| 2019-03-15 t2 2.1 | fy2-7 | Lämmön johtumisen tunnistaminen lämpökamerakuvan tilanteesta | ei: lämpöoppi (FY3); fy2-7 ei opeta johtumista, konvektiota eikä säteilyä |
| 2019-03-15 t2 2.2 | fy2-7 | Lämmön kuljettumisen tunnistaminen lämpökamerakuvan tilanteesta | ei: lämpöoppi (FY3); fy2-7 ei opeta johtumista, konvektiota eikä säteilyä |
| 2019-03-15 t2 2.3 | fy2-7 | Lämpösäteilyn tunnistaminen lämpökamerakuvan tilanteesta | ei: lämpöoppi (FY3); fy2-7 ei opeta johtumista, konvektiota eikä säteilyä |
| 2019-03-15 t11 11.4 | fy1-5 | Sydämen kahden signaalin kulkuaikojen ero | ei: rajatapaus, ydin muualla |
| 2019-09-26 t2 2.3 | fy1-4 | Suoran jatkaminen paineen häviämistä vastaavaan lämpötilaan | ei: absoluuttinen nollapiste on fy3-13:n asia |
| 2019-09-26 t9 9.3 | fy2-4 | Tuulivoimalan hyötysuhteen teoreettinen yläraja | ei: vaatii liike-energian lausekkeen (FY4) |
| 2019-09-26 t10 10.1 | fy1-7, fy1-2 | Hyvin ohuen materiaalin peittämä ala tietystä massasta | ei: rajatapaus, ydin muualla |
| 2020-03-26 t10 10.1 | fy1-1, fy1-3 | Gravitaatioaaltojen suora ja epäsuora havaitseminen | ei: ydin myöhemmällä kurssilla (aallot, ydinfysiikka, kosmologia) |
| 2020-03-26 t10 10.2 | fy2-3 | Gravitaatioaaltojen tehon vertaaminen Auringon säteilytehoon | ei: ydin myöhemmällä kurssilla (aallot, ydinfysiikka, kosmologia) |
| 2020-09-29 t11 11.1 | fy1-1 | Maailmankaikkeuden ikä ja etäisen galaksin havainnot | ei: ydin myöhemmällä kurssilla (aallot, ydinfysiikka, kosmologia) |
| 2020-09-29 t11 11.2 | fy1-4 | Punasiirtymän lukeminen jakaumasta ja havaittu aallonpituus | ei: ydin myöhemmällä kurssilla (aallot, ydinfysiikka, kosmologia) |
| 2021-09-15 t9 9.3 | fy2-4 | Syyt keittotapojen erilaisiin hyötysuhteisiin | ei: rajatapaus, ydin muualla |
| 2022-03-30 t10 10.5 | fy1-4, fy1-6 | Kiihtyvyyden rajan määrittäminen nopeuden kuvaajasta | ei: kiihtyvyys tai paraabelimalli (FY4) |
| 2022-03-30 t11 11.3 | fy2-8 | Maan ulossäteilyn alueelliset erot | ei: säteilytasapainon alueellinen tulkinta on FY3:n asia |
| 2022-09-22 t2 2.1 | fy1-4, fy1-6 | Hypyn korkeus Kuussa kuvaajana ja sovitteena | ei: kiihtyvyys tai paraabelimalli (FY4) |
| 2022-09-22 t2 2.3 | fy1-6, fy1-4 | Putoamiskiihtyvyyden määrittäminen Kuussa mittausaineistosta | ei: kiihtyvyys tai paraabelimalli (FY4) |
| 2023-03-24 t10 10.2 | fy1-3 | Sulamislämmön mittauksen virhelähteet | ei: lämpöoppi (FY3) |
| 2023-09-13 t11 11.1 | fy2-4, fy2-3 | Kylmälaukun käyttöaika akulla muuntimen hyötysuhde huomioiden | ei: sähkövirta, Ah tai P = UI (FY6) |
| 2023-09-13 t11 11.2 | fy2-3, fy1-4 | Keskimääräinen teho mitatuista jännitteen ja virran arvoista | ei: sähkövirta, Ah tai P = UI (FY6) |
| 2024-03-27 t8 8.1 | fy2-4, fy2-3 | Fissioiden määrä sekunnissa voimalan tehon perusteella | ei: ydin myöhemmällä kurssilla (aallot, ydinfysiikka, kosmologia) |
| 2024-09-24 t3 3.1 | fy2-4, fy2-2 | Lämpöpumpun siirtämä lämpö suorituskyvyn avulla | ei: lämpöoppi (FY3) |
| 2024-09-24 t3 3.2 | fy2-1 | Lämpöpumpun energiavirtojen tase ulkoilman suuntaan | ei: lämpöoppi (FY3) |
| 2024-09-24 t3 3.3 | fy2-3, fy2-7 | Tarvittava sähköteho lämpötilaeron kasvaessa | ei: lämpöoppi (FY3) |
| 2024-09-24 t8 8.4 | fy1-4, fy1-1 | Teoreettisen mallin ja havaintojen vertailu kuvaajasta | ei: ydin myöhemmällä kurssilla (aallot, ydinfysiikka, kosmologia) |
| 2024-09-24 t9 9.5 | fy1-4, fy1-6 | Suurin kiihtyvyys nopeuskuvaajan jyrkkyydestä | ei: kiihtyvyys tai paraabelimalli (FY4) |
| 2025-03-21 t2 2.1 | fy1-4, fy1-2 | Akun lataustila ajan funktiona ja latausvirta sovitteesta | ei: sähkövirta, Ah tai P = UI (FY6) |
| 2025-03-21 t2 2.2 | fy2-3 | Laturin teho jännitteen ja virran avulla | ei: sähkövirta, Ah tai P = UI (FY6) |
| 2025-03-21 t2 2.3 | fy1-2 | Suuremman akun latausaika samalla virralla | ei: sähkövirta, Ah tai P = UI (FY6) |
| 2025-09-17 t10 10.3 | fy2-3, fy2-2 | Vikavirran siirtämä energia ennen suojalaitteen laukeamista | ei: sähkövirta, Ah tai P = UI (FY6) |
| 2026-03-25 t9 9.2 | fy2-7 | Laavasta poistuvan lämmön siirtymistapojen tunnistaminen | ei: lämpöoppi (FY3); fy2-7 ei opeta johtumista, konvektiota eikä säteilyä |
| 2026-03-25 t9 9.3 | fy1-4, fy2-7 | Johtumisen osuus lämpöhäviöistä kuvaajan avulla | ei: lämpöoppi (FY3); fy2-7 ei opeta johtumista, konvektiota eikä säteilyä |
| 2026-03-25 t9 9.4 | fy2-7 | Syy hitaasti virtaavan laavan hitaaseen jäähtymiseen | ei: lämpöoppi (FY3); fy2-7 ei opeta johtumista, konvektiota eikä säteilyä |
| 2026-09-22 t9 9.1 | fy1-4 | Kylläisen höyryn paineen kuvaaja ja kastepiste | ei: lämpöoppi (FY3) |

## D. Opettajalle päätettävää

1. Kohta C: lisätäänkö neljä "lisää"-riviä?
2. Kohta A: otetaanko T:n luvut seitsemälle riville, joilla suositus on T?
3. Kiihtyvyys (nopeuskuvaajan kulmakerroin): 2023-03 t2 2.3 ja 2024-09 t2 2.1 ovat mukana (fy1-4, fy1-6), vaikka yleinen kiihtyvyys on FY4:n asiaa. Pidetäänkö? (suositus: kyllä)

## E. Luvut ja rivimäärät

`rivit.json`, rivi laskettu siihen lukuun, jossa se näkyy. Sivu näyttää luvussa enintään kuusi uusinta.

| Luku | Rivejä |
|---|---|
| fy1-1 | 1 |
| fy1-2 | 0 |
| fy1-3 | 0 |
| fy1-4 | 24 |
| fy1-5 | 14 |
| fy1-6 | 2 |
| fy1-7 | 0 |
| fy1-8 | 7 |
| fy2-1 | 1 |
| fy2-2 | 0 |
| fy2-3 | 3 |
| fy2-4 | 6 |
| fy2-5 | 2 |
| fy2-6 | 13 |
| fy2-7 | 2 |
| fy2-8 | 2 |

Luvut ilman rivejä: fy1-2, fy1-3, fy1-7, fy2-2. Alle kolme riviä: fy1-1, fy1-6, fy2-1, fy2-5, fy2-7, fy2-8. fy1-7:ään ja fy1-2:een viittaa myös rivejä, jotka näkyvät myöhemmässä luvussa.

## F. Koontiin huomattavaa

- 2025-03 t3 3.3 on jo `tehtavat.json`:ssa (fy6-6). Lukujen yhdistäminen antaa fy6-6, fy2-4, fy2-3, jolloin rivi näkyy vain fy6-6:ssa.
- Muut kurssit voivat lisätä samoille osatehtäville lukuja. Silloin rivi siirtyy näkymään myöhempään lukuun, ja yllä olevat rivimäärät pienenevät.
- Kaikki rivit ovat `luonnos`, joten sivulla ei näy mitään ennen opettajan päätöstä.
