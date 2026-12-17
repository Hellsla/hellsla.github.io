VERDICT: PASS
CONTENT-HASH: 72050bcdae1493f7

## Blocking
None.

## Polish
- Teoria sanoo "Hajonta on sama asia kuin satunnaisvirheen suuruus". Se on C-yksinkertaistus tälle tasolle. Sana "hajonta" tarkoittaa tilastotieteessä muuta, mutta teksti sanoo itse, että tarkemmat menetelmät käyttävät tilastollista hajontaa.
- Tehtävässä `check-2` avain on 2,08 (toleranssi 0,1) ja ratkaisun vastaus "2 %". Ne ovat sopusoinnussa, koska 2,08 on laskimen arvo. Vastaus voisi silti sanoa avaimen arvon selvemmin.
- Koe 3: osamäärän avain 6,2 on mallin arvo (6,18). Tehtävän toleranssi 0,03 sallii vain 6,17–6,23, joten täsmälleen 6 jää vain `mistakes`-kohtaan. Se on tarkoituksellista ja oikein.

## Checked
Laskin kaikki luvut omalla skriptillä sim.js:n kiinteästä G-sarjasta (T = 2,40 s, pyöristys 0,01 s):
- Koe 1: n = 1 antaa 2,18 s ja eron −0,22 s. n = 5 antaa puolikkaan 0,25 s. n = 40 antaa puolikkaan 0,26 s ja eron −0,0005 s (alle 0,01 s). Palaute täsmää.
- Koe 2: n = 40 antaa eron 0,2995 s eli noin 0,30 s. Mallin 2,70 s täsmää.
- Koe 3: puolikkaat ovat 0,085 s ja 0,525 s, joten suhde on 6,18 eli 6,2. Satunnaisvirheiden suhde on 6.
- Hook-luvut 2,18, 2,45, 2,68, 2,67 ja 2,40 s ovat simulaation neljän ensimmäisen lukeman tulokset. Oikea aika (T = 2,40 s) on mallin arvo, ja teksti sanoo sen.
- Karkea virhe: keskiarvo 3,35 s ja ilman poikkeavaa 3,12 s, siirtymä noin 0,2 s, puolikas 0,09 s → 0,62 s (seitsenkertainen).
- Esimerkki: summa 19,09 s, keskiarvo 3,18 s, Δt = 0,12 s, ε = 3,8 %. Väli kattaa viisi tulosta kuudesta.
- `error-types`-kuva: pisteistä lasketut keskiarvot 2,41 s ja 2,59 s, ero 0,19 s, mittakaava oikein.
- Siirto 5,44 g, virheiden arvot 5,6, 27,2, 4,8 ja 28 oikein. `check-2` 2,08 %. Poistumislipun luvut 19,9 g ja 2 % oikein.
- Jääveden aineisto: keskiarvo 1,5 °C ja puolikas 0,1 °C oikein. Systemaattinen virhe on 15-kertainen satunnaiseen verrattuna.

Fysiikka:
- Mittausvirhe, epävarmuus, resoluutio ja kolme virhelajia pidetään erillään ja sanat ovat vartioraja-ohjeen mukaiset. Käsikellon epävarmuus on 0,1 s luokkaa. Luettavan asteikon d/2 on ehdollinen.
- Karkean virheen käsittely on oikea: tarkista, poista vain perustellusta syystä ja kirjaa.
- Vaihteluvälin puolikasta ei kutsuta keskiarvon epävarmuudeksi.
- Jokaisessa ennusteessa on yksi oikea vaihtoehto, ja jokaisen väärän vaihtoehdon palaute korjaa sen virhekäsityksen.
- Kokeiden alkutilat eristävät muuttujan. Sim antaa avaimet `mean`, `puoli` ja `vir`. Simulaation rajat sanotaan (mallin arvot).
- Kurssin laajuus pysyy FY1:ssä, eikä kaavoissa ole myöhempien kurssien fysiikkaa.
