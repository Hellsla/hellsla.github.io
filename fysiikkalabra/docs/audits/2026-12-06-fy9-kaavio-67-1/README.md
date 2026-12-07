# 67.1: FY9:n tunnistuskaavio tiiviiksi, pilotit fy9-kaasut ja fy9-liike (2026-12-06)

PR #1155. Suunnitelma `../2026-12-06-fy9-tunnistuskaavio-tiivis.md`, päätökset B 300 ja B 301. **Odottaa opettajan
kuvahyväksyntää**: jaksojen katselmoinnit ovat vanhentuneet, kunnes uudet kuvat on hyväksytty (B-rivi) ja kirjattu.

## Koko (kaavion leveys × korkeus, px)

| Jakso | Ennen 1280 | Jälkeen 1280 | 1024 | 768 | Ennen 360 | Jälkeen 360 | Tuloste |
|---|---|---|---|---|---|---|---|
| fy9-kaasut (9 riviä) | 380 × 2110 | 1060 × 295 | 992 × 277 | 702 × 434 | 328 × 1812 | 328 × 698 | 344 × 750 |
| fy9-liike (7 riviä) | 380 × 1626 | 1060 × 283 | 992 × 266 | 702 × 363 | 328 × 1396 | 328 × 588 | 344 × 630 |

Englanniksi 1060 × 289 ja 328 × 714 (kaasut), 1060 × 332 ja 328 × 623 (liike): pitkä tunnusmerkki jakautuu kahdelle riville.

## Kuvat

| | Ennen | Jälkeen |
|---|---|---|
| fy9-kaasut 1280 | [kuva](fy9-kaasut-ennen-1280.png) | [kuva](fy9-kaasut-jalkeen-1280.png) |
| fy9-kaasut 360 | [kuva](fy9-kaasut-ennen-360.png) | [kuva](fy9-kaasut-jalkeen-360.png) |
| fy9-liike 1280 | [kuva](fy9-liike-ennen-1280.png) | [kuva](fy9-liike-jalkeen-1280.png) |
| fy9-liike 360 | [kuva](fy9-liike-ennen-360.png) | [kuva](fy9-liike-jalkeen-360.png) |

Lisäksi `<jakso>-jalkeen-1024.png`, `-768.png`, `-tuloste.png` (yksi sarake riveinä) sekä `<jakso>-en-jalkeen-…` ja
`<jakso>-fi-easy-jalkeen-…` (1280 ja 360).

![fy9-kaasut 1280](fy9-kaasut-jalkeen-1280.png)

![fy9-liike 1280](fy9-liike-jalkeen-1280.png)

## Mitä opettajan kannattaa katsoa

1. **Kirjasin.** Mockupissa tekstit olivat sivun groteskia ja tunnusmerkki puolilihava; toteutuksessa kaikki tekstit ovat
   kuvan LaTeX-etikettejä (talon sääntö), joten kirjasin on KaTeXin antiikva ja tunnusmerkki on tavallista vahvuutta
   (18 yksikköä, valinta ja kaava 17).
2. **Kuvakkeiden tunnukset ovat kaikki tummanvihreitä** (`#1a4b2e`). Mockupissa oranssin nuolen tunnus oli ruskeanoranssi
   (viides väri); neljän värin paletissa oranssi teksti olisi liian heikko kontrasti 12 px:n kirjaimelle.
3. **1024 px:n näytöllä** kolme saraketta mahtuu vain 992 px:ään, joten kuva pienenee 6 % (teksti noin 16 px);
   1280 px:stä alkaen se on täydessä koossa. Puhelimessa (360 px) teksti on noin 16–17 px ja kuvakkeiden tunnukset noin 11 px.
4. **Tabletilla (768–1023 px)** kaksi saraketta on 702 px leveä ja keskitetty sivulle, leveämpi kuin 608 px:n lukupalsta.
5. **fy9-kaasut, "tila muuttuu"**: tunnukset $p_1V_1T_1$ ja $p_2V_2T_2$ säilyivät (kuvaus sanoo "kummallakin on p, V ja
   T"), mutta ne ovat kuvakkeen pienintä tekstiä (10,5 yksikköä).
6. **fy9-liike, kuvaajakuvakkeet**: keskinopeuden murtolauseke kuvaajan sisällä on pieni; "nopeus paikkakuvaajasta" ja
   "kiihtyvyys nopeuskuvaajasta" eroavat vain akselin ja kolmion tunnuksista, kuten ennenkin.

Tekstit, kaavat ja `aria-label` eivät muuttuneet missään kielessä. fy9-lampo ja muut 12 jaksoa ovat ennallaan
(vanha korttiasettelu, `kaavio()`), kunnes 67.2–67.3 siirtää ne.
