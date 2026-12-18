# FY3: simulaatioiden grafiikan inventaario (työjono 91, B 429)

Aloitettu 2026-12-17. Lähteet: `lessons/FY3/<id>/sim.js` (FY3:n simulaatiot ovat oppitunnin omassa kansiossa) ja
kuvakaappaukset rakennetusta sivusta (360 × 740, 390 × 844, 1280 px). Malli: `docs/audits/2026-12-14-sim-grafiikka-fy1/inventaario.md`.

Rajaus (B 429, B 440): vain simulaation piirtämä grafiikka, sama tyyli kuin FY1:ssä. Ei säätimiä, asettelua, tekstejä, toimintaa
eikä fysiikkaa; yhtään paikkaa tai nimiötä ei siirretä. Yksi oppitunti per pull request, kurssin työt peräkkäin.

Yksikään FY3:n simulaatio ei ole `STATIC`-listassa (`templates/sim-embed.js`). Simulaatiota ei ole luvuissa fy3-13, fy3-5, fy3-15,
fy3-12 ja fy3-16 (`curriculum.json` `"sim": false`).

| sim-id | luku | rivejä | tila | huomio |
|---|---|---|---|---|
| **fy3-1** | Voima vuorovaikutuksen mittana ja paino | 231 → 310 | **tehty tässä** (kuvat `fy3-1-*.png`) | Ks. alla. |
| fy3-2 | Työ ja energia | 104 | odottaa | Laatikko lattialla, vetävä voima. Lyhyt koodi: kohtaus todennäköisesti kurssin köyhimpiä. Ei vielä katsottu kuvista. |
| fy3-3 | Termodynaaminen systeemi, tilanmuuttujat ja lämpötila | 111 | odottaa | Hiukkasmalli laatikossa. Rajapinta riviin 58.6 (kehityskierros): sovittava koordinaattorin kanssa ennen aloitusta. |
| fy3-4 | Paine ja hydrostaattinen paine | 180 | odottaa | Painemittari altaassa ja (h, p)-kuvaaja. Rajapinta riviin 52 (mittausdatan vienti, pilotti fy3-4). |
| fy3-6 | Aineen lämpeneminen ja jäähtyminen | 164 | odottaa | Kalorimetri. |
| fy3-7 | Olomuodon muutokset | 186 | odottaa | Lämmityskäyrä. |
| fy3-14 | Lämpötasapaino olomuodon muuttuessa | 212 | odottaa | Kalorimetri ja jää; sama kuvasto kuin fy3-6:ssa, tehtävä sen jälkeen samalla tyylillä. |
| fy3-8 | Lämpölaajeneminen | 158 | odottaa | Hilamalli ja sauva. Rajapinta riveihin 53.7 ja 58.7. |
| fy3-9 | Kaasujen tilanmuutokset ja Boylen laki | | **ei tehdä** | Odottaa opiskelijatestiä (työjono rivi 53). |
| fy3-10 | Ideaalikaasun tilanyhtälö | 256 | odottaa | Hiukkaset ja seinätörmäykset. |
| fy3-11 | Kaasun tekemä työ ja lämpövoimakone | 305 | odottaa | Sylinteri, mäntä ja kiertoprosessi. |

Sarakkeen "huomio" arviot muista kuin fy3-1:stä perustuvat koodin otsikkokommenttiin ja rivimäärään, eivät kuviin: jokaisen
simulaation tekijä katsoo sen kaappaukset ennen työtä.

## fy3-1: mitä tehtiin

Lähtötila: voimamittari telineessä, punnus, painon nuoli ja palkkikaavio valitun taivaankappaleen sävyisellä taivaalla. Selkeä
mutta litteä: maa yksi liukuväripalkki tasaisin kuvioin, ei varjoja, kaavio suoraan taivaan päällä.

Tehty (vain piirros): kaukainen horisontti taivaankappaleen värissä (Kuu kraatterinreunat, Mars laakeat kukkulat, Maa kumpuileva
maa, Jupiter pilvenhuiput), pinnan kuvioihin valo ja varjo, pinnan valaistu reuna, telineen ja punnuksen pehmeä varjo pinnalla
(punnuksen varjo tiivistyy, kun punnus tulee lähemmäs pintaa), kaavio valkoiselle kortille, mitta-asteikolle ja osoittimelle varjo,
jouseen kolmas sävy, punnukseen heijastus ja tummuva alareuna, telineeseen liitoskappale ja päätytulppa, palkkeihin valo yläreunaan,
planeettakiekkoihin yöpuoli ja kiilto.

Ei muutettu: `simState`, säätimet, sovitin, jousen venymä, nuolen pituus, palkkien korkeudet, asteikot, nimiöt, värien merkitys
(punainen = paino, harmaa = massa), jousen värähtelyn vaimennus.

Yksi muutos grafiikan ulkopuolelta: desimaalimerkki luetaan sivun kielestä (`format.decimal`, sama tapa kuin fy1-2:ssa ja
fy8-6:ssa), joten englanninkielinen sivu näyttää pisteen (98.1 N). Suomenkielisillä sivuilla mikään luku ei muutu.

## Jaetut tiedostot

Ei jaettuja muutoksia. Kuvaajakortti ja varjot on kirjoitettu fy3-1:n omaan `sim.js`:ään.
