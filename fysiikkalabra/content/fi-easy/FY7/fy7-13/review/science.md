VERDICT: PASS
CONTENT-HASH: f347023c5c14d367

## Blocking


## Polish
- lesson.md:22, lesson.md:233, inquiry.json:423 — "kun rako on suunnilleen yhtä leveä kuin aallonpituus" voi kuulostaa siltä, että ehto rajaa kapeammat raot pois. Sanasto sanoo "aallonpituuden suuruusluokkaa tai pienempi". Harkitse muotoa "suunnilleen aallonpituuden levyinen tai kapeampi" (C, ei virhe; edellisestä kierroksesta).

## Checked
- sim.js-diff origin/mainiin: vain piirto muuttui (taustan ja varjostimen liukuvärit, laser ja hila, säteen hehku, pisteen kehä). `state()`, `x = L tan θ`, varjostimelle osumisen ehto, mittakaava 160 px/m ja `simState` ovat ennallaan. Sisempi `sg` (±1) peittää liukuvärin `sg`:n, joten säteet piirtyvät edelleen molemmille puolille.
- Varjostimen ohi menevät säteet päättyvät nyt kohtaan `(p.__H || 400) − 14` eli kankaan reunaan (400/450 px). Jälkeen-kaappauksissa 390 px leveydellä alemmat säteet ovat symmetrisiä ylempien kanssa (1000/mm, 650 nm, 2,00 m: θ₁ = 40,5°, x₁ = 171 cm, varjostimen ohi). Säde ei koskaan ylitä varjostimen linjaa.
- Kaappausten paikat vastaavat mallia: oletus antaa 0, ±19,9, ±42,4 ja ±72,1 cm sekä neljä himmeää sädettä (k = ±4, ±5). Hehku ei tee pisteistä leveitä maksimeja.
- Mallilaatikko kertoo rajat: kohtisuora tulo, yksi aallonpituus, himmeneminen vain havainnollistus, raon leveys jätetty pois ja lukemat mallin arvoja.
- Yksi skripti laski uudelleen kaikki selkokielisen tekstin ja inquiry.jsonin luvut, ja ne täsmäävät: 14,5°; 2,56 → viisi maksimia; 18,6° ja 33,7 cm; 6,9° ja 12,1°; kertaluvut 2 ja 3 menevät päällekkäin; esimerkki 11,20°, 647 nm ja tangentilla 660 nm; koe 1 11,24/22,95/40,54° ja 650 nm (virhe 705,9); koe 2 15,66/18,61/22,95° (virhe 17,70°); mittaus 533 ± 3 nm, k = 1 526–536 nm, virheet 1065/932/562; Etsi virhe 0,022°; DVD 61,45°, CD 23,97° ja tangentilla 41,3°; natrium 36,09°; exit 4,00 µm.
- Kokeet lukitsevat oikeat parametrit, ja mitattavat avaimet theta1, x1 ja x2 ovat simStatessa. x₂ = 84,7 cm osuu varjostimelle, kun L = 2,00 m.
- Jokaisessa valintatehtävässä on täsmälleen yksi oikea vaihtoehto. Väärien vaihtoehtojen palaute nimeää todellisen mekanismin.
- Geometriakuvan alt-teksti: kohtisuora jana alemmasta raosta ylemmän raon säteeseen erottaa matkaeron ylemmän säteen osalta, kuten kuvassa.
- Selkokieliset määritelmät (matkaero, vaihe-ero, kertaluku eli järjestysnumero) ovat oikein. Ehdot on kirjattu: kohtisuora tulo, kohtisuora varjostin ja kλ < d.
- Hash f347023c5c14d367 alussa ja lopussa.
