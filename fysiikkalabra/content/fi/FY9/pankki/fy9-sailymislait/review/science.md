VERDICT: PASS
CONTENT-HASH: 1966ac360e936130

Kierros 2. Git-diff (jäsennetty JSON, kaikki kolme kieltä): ainoa muutos on `\text{kg·m/s}` → `\text{kg}\cdot\text{m/s}` ja `\text{N·s}` → `\text{N}\cdot\text{s}`; mikään luku, vastaus tai teksti ei muuttunut. Kierroksen 1 tulokset pätevät.

Kierros 1. Laskin kaikki 18 numeerista tehtävää omalla Python-skriptillä (g = 9,81) ja vertasin vastauksia, toleransseja ja mistakes-arvoja: p-2 360 J, p-3 190 J, p-4 27 J, p-5 0,50 kg, p-6 2,04 kg, p-7 29,43 J, p-8 −15 J, p-10 9,905 m/s, p-13 300 kg·m/s, p-14 5,4 N·s, p-16 18 750 N, p-18 1,2 m/s, p-19 3,0 m/s, p-20 0,30 kg, p-21 0,80 kg, p-22 240 kJ, p-23 176,58 kW, p-24 40,55 %. Kaikki täsmäävät. Jokainen mistakes-arvo on laskettavissa oletetusta virheestä (esim. p-22 432 = jarruvoima · koko matka 45 m, p-24 20,3 = ½ puuttuu) ja on toleranssi-ikkunan ulkopuolella; ratkaisujen pyöristetyt arvot (9,9, 2,0, 41 %) mahtuvat ikkunaan. Kuvien luvut täsmäävät figcat-kuvauksiin: pull-steps (25 N/6 m, 10 N/4 m), pallo-ek (4 m/s; 4 J), ep-kuvaaja (1 m; 20 J), palkit-asteikko (E_p0 = 40 J, E_k = 25 J), tarkistus-kolmio (900 N, 12 ms), ex-tv-tyyny (15 m/s, A 0,060 s), ex-potku (trapetsi 48 N·s), ex-vt-kaarryt (liikemäärä 0,28 ennen ja jälkeen), ex-xt-tarra (0,60 → 0,20 m/s), ex-tv-jarrutus (20 m/s, 1,0–3,5 s), tehokayra-pisteet (1285 kW, 10 m/s). Valintatehtävissä (p-1, 9, 11, 12, 15, 17, 25–28) on tasan yksi oikea vaihtoehto ja jokaisen harhavaihtoehdon palaute on fysiikaltaan oikea. Energiaketju energia → sisäenergia → lämpö on oikein p-8, p-11, p-22, p-25 ja p-26. fi-easy ja en vastaavat fi-versiota: id, tier, kind, figure, answer, unit, tolerance, mistakes-arvot, oikeat vaihtoehdot ja luvut ovat samat (28/28).

## Blocking
Ei ole.

## Polish
- p-15 (kaikki kielet): "Pallon liike-energia katoaa" -harhan palaute on oikein; tehtävä voisi mainita, että pysäytysaika on ratkaiseva myös keskivoimalle, jo sanottu.
- p-27 vaihtoehto 0 -palaute: toinen virke ("tarvitaan liikemäärä myös törmäyksen jälkeen") on epäselvästi muotoiltu; oikeammin "tarvitaan nopeudet myös törmäyksen jälkeen".
- p-8: "kitkan ja muiden voimien" työ olettaa, että loppu-Ep = 0 (kuvauksen mukaan); sanottakoon tehtävässä "alhaalla Ep = 0".
- p-22: tehtävä sanoo voiman vakioksi, mikä riittää; "työn itseisarvo" on perusteltu, koska W < 0.
