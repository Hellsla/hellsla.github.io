VERDICT: PASS
CONTENT-HASH: 5499af1baa0bf417

## Blocking

## Polish
- inquiry.json:simulaatio howto — normaali nopeus on mallissa neljäsosa todellisesta ajasta (sim.js `SLOW = 0.25`). Teksti sanoo vain, että nopeus "muuttaa vain esityksen tahtia", joten kellolla ajastettu kierros antaa nelinkertaisen $T$:n. Lisää: "Animaatio on hidastettu. Aika-akseli ja lukemat ovat mallin aikaa."
- sim-spec.md ja sim.js:n kommentti — niissä sanotaan "sivujen induktiovirta näkyy pisteenä tai ristinä", vaikka mallissa ei ole kuormaa eikä virtaa. Model-laatikko ja howto sanovat oikein "induktiojännitteen suunta". Yhtenäistä speksi tähän.

## Checked
- Sim.js:n muutos (diff origin/main) on pelkkää piirtoa: tausta, napakappaleet, käämin varjo ja kiilto, akselin pää, sivujen varjo, käyrän hehku ja pisteen halo. Fysiikka, säätimet, `simState` ja sijainnit ovat ennallaan.
- Ennen- ja jälkeen-kuvat sekä tämän sivun sim 390 px:n leveydellä. Kun θ = 170°, Φ = −0,394 mWb ja e = 0,44 V, mikä vastaa lausekkeita BA cos θ ja e₀ sin θ. Risti on yläsivussa p1, kun e > 0, ja v×B (N→S) sekä Lenzin laki antavat saman suunnan. Nopeusnuolet ovat normaalin suuntaiset.
- Mallissa Φ = BA cos θ ja e = −NΔΦ/Δt keskusdifferenssinä, joten huipuksi tulee 2,513 V = NBA·2πf. Asteikot ±0,6 mWb ja ±20 V kattavat ääriarvot 0,60 mWb ja 18,85 V.
- Koe 1: lukitut N ja B, alkuarvot 500, 0,2 T ja 1 Hz. Koe 2: lukitut N ja f, alkuarvot 500, 0,1 T ja 2 Hz. Säätimen askelilla saavutetaan pyydetyt arvot, ja `simState` antaa avaimet `e0` ja `T`.
- Laskin luvut uudelleen yhdellä skriptillä: esimerkki 6,786 V → 4,8 V; siirto 15,99 V ja neljä mistake-arvoa; tarkistus-2 12,30, 8,70 ja 6,15 A; suhde 1,26 V·s; huiput 1,26/2,51/5,03 V ja 1,26/2,51/3,77 V; 325 V ja 163 V; pysähdykset 0,0020 Wb, 0,050 s ja 1,4 A. Kaikki vastaavat lesson-answers.py:tä.
- Kummassakin ennusteessa on tasan yksi oikea vaihtoehto. Kertauksen, Etsi virhe -tehtävän ja tarkistus-1:n vaihtoehdot ja palautteet ovat fysiikaltaan oikein.
- Selkokielinen teksti ("jaksonaika eli yhden kierroksen kesto", "homogeeninen eli joka kohdassa samanlainen", "jännitteen kuvaaja on siniaallon muotoinen") ei muuta fysiikkaa. Kaikki luvut ja väitteet ovat samat kuin suomenkielisessä versiossa.
- Johto vBl:stä, derive-kuvan suunnat, Φ–e-kuvan vaiheet ja tehollisarvon ehto (resistiivinen kuorma, tehokerroin mainittu) ovat oikein.
- Paketin tarkistustuloksissa lukee "check_lesson.py has not been run". En ajanut tarkistuksia uudelleen.
