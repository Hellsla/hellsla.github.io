VERDICT: PASS
CONTENT-HASH: 8aca5685568d836d

## Blocking

## Polish
- inquiry.json:simulaatio howto — normaali nopeus on mallissa neljäsosa todellisesta ajasta (sim.js `SLOW = 0.25`), mutta teksti sanoo vain, että nopeus "muuttaa vain esityksen tahtia". Jos opiskelija ottaa kierroksen ajan kellolla, hän saa nelinkertaisen $T$:n — lisää lause "animaatio on hidastettu; aika-akseli ja lukemat ovat mallin aikaa".
- sim-spec.md, sim.js:1-11 kommentti — "sivujen induktiovirta näkyy pisteenä tai ristinä", mutta mallissa ei ole kuormaa eikä virtaa (model-laatikko ja howto sanovat oikein "induktiojännitteen suunta") — kirjoita speksiin "induktiojännitteen suunta".

## Checked
- Sim.js:n muutos (diff origin/main) on pelkkää piirtoa: taustan liukuväri, napakappaleet, käämin varjo, akselin pää, sivujen varjo, käyrän hehku ja nykyhetken pisteen halo. Fysiikkaan, säätimiin, `simState`en ja sijainteihin ei koskettu. Laskin, että hehku ja halo leikataan samaan ±ymax-alueeseen kuin ennenkin.
- Ennen/jälkeen-kuvat (alku; N250/B0,05/f1; N1000/B0,3/f5; 390 ja 1280 px): kohdassa θ = 135° Φ = −0,42 mWb ja e = 13,3 V, kuten mallista seuraa. Nopeusnuolet ovat normaalin suuntaiset, risti on sivussa p1, kun e > 0, ja v×B (kenttä N→S, vasemmalta oikealle) antaa saman suunnan, mikä sopii Lenzin lakiin. Kenttänuolet osoittavat yhä N:stä S:ään.
- Simulaation malli: Φ = BA cos θ ja e = −NΔΦ/Δt keskusdifferenssillä; laskettu huippu 2,513 V on sama kuin NBA·2πf. Asteikot ±0,6 mWb ja ±20 V riittävät (max 0,60 mWb ja 18,85 V).
- Koe 1 ja koe 2: kokeissa on lukittu N ja B tai N ja f. Liukusäätimen askeleilla päästään arvoihin 1, 2 ja 4 Hz sekä 0,10, 0,20 ja 0,30 T, ja `simState` antaa avaimet `e0` ja `T`.
- Laskin uudelleen yhdessä skriptissä kaikki luvut: esimerkki 6,786 V → 4,8 V; siirto 15,99 V ja sen neljä virheellistä arvoa; tarkistus-2 12,30 A, 8,70 A ja 6,15 A; johtopäätöksen suhde 1,26 V·s; kokeiden huiput 1,26/2,51/5,03 V ja 1,26/2,51/3,77 V; 325 V ja 163 V; pysähdykset 0,0020 Wb, 0,050 s ja 1,4 A. Tulokset ovat samat kuin lesson-answers.py:ssä.
- Ennusteissa on kummassakin tasan yksi oikea vaihtoehto, ja palautteiden luvut pitävät paikkansa. Kertauksessa, Etsi virhe -tehtävässä ja tarkistus-1:ssä jokainen väärä vaihtoehto on todella väärä.
- Johdossa e = vBl ja v sin θ on sama θ kuin vuon kaavassa, ja derive-kuvan suunnat (v×B) ovat oikein. Φ–e-kuvassa vaiheet ja asentokuvakkeet ovat oikein.
- Tehollisarvon ehto, resistiivinen kuorma, on sanottu. Fingridin taajuuskaista sekä tuulivoiman luvut 2024 (19,8 TWh ≈ 24 %, joten kulutus ≈ 82 TWh) ovat uskottavia.
