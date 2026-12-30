# FY4: tekstiehdotukset (luonnos, odottaa opettajaa)

Ehdotukset on viety luonnos-PR:ään (#1755) vastausta odotettaessa; niitä ei ole vielä hyväksytty eikä katselmoitu. Polut ovat hakemiston `fysiikkalabra/` alla. Tiedostot: `content/{fi,fi-easy,en}/FY4/…`. Huomiot tulivat fy4-2:n tehtäväsarjan lukemisesta; C15 ja A4 ovat korjauslistan (B 557) sanamuotoja. Yksikään ehdotus ei muuta kuvaa, joten ennen–jälkeen-kuvia ei ole. `lessons/FY4/fy4-2/answers.py`:n arvot pysyvät (L1-07: 22,5; L2-06: 1,154 → 1,15); vain L1-07:n `tolerance` muuttuu.

## 1. L1-09: Jupiterilla ei ole kiinteää pintaa
`content/*/FY4/fy4-2/exercises/exercises.json`, tehtävä `fy4-2-L1-09`, ensimmäinen virke. Vain tehtävänanto; ratkaisu ja MAFY-arvo (24,79 m/s²) ennallaan.

| kieli | nyt | ehdotus |
|---|---|---|
| fi | Kivi pudotetaan levosta Jupiterissa $20\,\text{m}$:n korkeudelta kohti pintaa. | Jupiterissa kivi pudotetaan levosta, ja se putoaa $20\,\text{m}$ alaspäin. |
| fi-easy | Kivi pudotetaan Jupiterissa $20\,\text{m}$:n korkeudelta. Kivi on aluksi levossa. | Jupiterissa kivi putoaa $20\,\text{m}$ alaspäin. Kivi on aluksi levossa. |
| en | A stone is dropped from rest from a height of $20\,\text{m}$ on Jupiter toward the surface. | On Jupiter, a stone is dropped from rest and falls $20\,\text{m}$ downward. |

"Hae putoamiskiihtyvyys Jupiterin pinnalla" pysyy: se on MAFY-taulukon nimitys.

## 2. L1-04 ja L1-07: merkitsevät numerot
Molemmat lukevat samasta kuvaajasta arvot 2,0 ja 7,0 m/s (kaksi numeroa). L1-04 antaa kaksi numeroa (ennallaan), L1-07 kolme. Ehdotus: L1-07 antaa myös kaksi.

`exercises/solutions.md`, `## fy4-2-L1-07`, Vastaus-rivi:

| kieli | nyt | ehdotus |
|---|---|---|
| fi, fi-easy | $22{,}5\,\text{m}$, kolme merkitsevää numeroa, koska luetut arvot ovat tarkasti ruudukon viivoilla. | $22{,}5\,\text{m} \approx 23\,\text{m}$, kaksi merkitsevää numeroa kuten kuvaajasta luetuissa arvoissa. |
| en | $22.5\,\text{m}$, three significant figures, because the values read are exactly on grid lines. | $22.5\,\text{m} \approx 23\,\text{m}$, two significant figures like the values read from the graph. |

`exercises.json`: `tolerance` 0.02 → 0.03 (kaikki kielet), jotta 22, 22,5 ja 23 hyväksytään (23 poikkeaa 2,2 %).

## 3. L2-06: vastauksen tarkkuus
`exercises/solutions.md`, `## fy4-2-L2-06`, Vastaus-rivi. Vastauskenttä (1,15, ±5 %) pysyy; 1,2 ja 1,1 kelpaavat.

| kieli | nyt | ehdotus |
|---|---|---|
| fi, fi-easy | $1{,}15\,\text{m/s}^2$, kolme merkitsevää numeroa kuten sovitetussa kulmakertoimessa; mittausten hajonta rajoittaa kuitenkin tarkkuuden noin kahteen merkitsevään numeroon. (fi-easy: kaksi virkettä) | $1{,}15\,\text{m/s}^2 \approx 1{,}2\,\text{m/s}^2$, kaksi merkitsevää numeroa, koska mittausten hajonta rajoittaa tarkkuutta. |
| en | $1.15\,\text{m/s}^2$, three significant figures like the fitted slope; the scatter of the measurements, however, limits the accuracy to about two significant figures. | $1.15\,\text{m/s}^2 \approx 1.2\,\text{m/s}^2$, two significant figures, because the scatter of the measurements limits the accuracy. |

## 4. L2-07: valoportit
`exercises/solutions.md`, `## fy4-2-L2-07`, Mallivastaus, valoportteja koskeva virke. Päättely kestää: yhdestä arvosta ei näe, muuttuuko kiihtyvyys. Vaihtoehtojen palautteet pysyvät.

| kieli | nyt | ehdotus |
|---|---|---|
| fi | Kaksi valoporttia antaa vain yhden keskimääräisen kiihtyvyyden, vaikka aika mitataan tarkasti, joten niillä ei voi päätellä muuttuuko kiihtyvyys. | Kaksi valoporttia mittaa vain ajan porttien välillä. Vaikka aika on tarkka, siitä saadaan vain keskinopeus, joten niillä ei voi päätellä, muuttuuko kiihtyvyys. |
| fi-easy | Kaksi valoporttia antaa vain yhden keskimääräisen kiihtyvyyden, vaikka aika mitataan tarkasti. Niillä ei siis voi päätellä, muuttuuko kiihtyvyys. | Kaksi valoporttia mittaa vain ajan porttien välillä. Siitä saadaan vain keskinopeus, vaikka aika on tarkka. Niillä ei siis voi päätellä, muuttuuko kiihtyvyys. |
| en | Two light gates give only one average acceleration, even though the time is measured accurately, so they cannot show whether the acceleration changes. | Two light gates measure only the time between the gates. Even though the time is accurate, it gives only an average velocity, so they cannot show whether the acceleration changes. |

## 5. L3-05 c: kuvaaja ja data samaan aikaan
Aineisto päättyy 4,0 s:iin, tehtävä pyytää kuvaajat 5,0 s:iin.

`exercises.json`, `fy4-2-L3-05`, kohta c):

| kieli | nyt | ehdotus |
|---|---|---|
| fi, fi-easy | hetkestä $0$ hetkeen $5{,}0\,\text{s}$ | hetkestä $0$ hetkeen $4{,}0\,\text{s}$ |
| en | from $0$ to $5.0\,\text{s}$ | from $0$ to $4.0\,\text{s}$ |

`exercises/solutions.md`, `## fy4-2-L3-05`, Vastaus-rivin loppu ($x(4{,}0\,\text{s}) \approx 3{,}2\,\text{m} > 0$):

| kieli | nyt | ehdotus |
|---|---|---|
| fi, fi-easy | joten välillä $0 \ldots 5{,}0\,\text{s}$ kuvaaja on vielä positiivinen. | joten lähdön jälkeen kuvaaja on positiivinen aineiston loppuun eli hetkeen $4{,}0\,\text{s}$ asti. |
| en | so in the range $0 \ldots 5.0\,\text{s}$ the graph is still positive. | so after the start the graph is positive until the end of the data at $4.0\,\text{s}$. |

## 6. C15: fy4-7, yhteenvedon lause
`content/*/FY4/fy4-7/lesson.md` (fi 250, fi-easy 250, en 248). "Vain paino tai jousivoima" voi kuulostaa siltä, että vain toinen saa tehdä työtä. Fysiikka sallii molemmat yhtä aikaa (kumpikin on konservatiivinen). Pelkkä "vain paino ja jousivoima" voisi puolestaan kuulostaa siltä, että molemmat tarvitaan, joten ehdotus sanotaan kieltona.

| kieli | nyt | ehdotus |
|---|---|---|
| fi | Kun kitkaa ja ilmanvastusta ei ole ja vain paino tai jousivoima tekee työtä, se pysyy samana; | Kun kitkaa ja ilmanvastusta ei ole eikä muu voima kuin paino ja jousivoima tee työtä, se pysyy samana; |
| fi-easy | Se pysyy samana, kun kitkaa ja ilmanvastusta ei ole ja vain paino tai jousivoima tekee työtä. | Se pysyy samana, kun kitkaa ja ilmanvastusta ei ole. Lisäksi muut voimat kuin paino ja jousivoima eivät saa tehdä työtä. |
| en | When there is no friction or air resistance and only the weight or a spring force does work, it stays the same; | When there is no friction or air resistance and no force other than the weight and a spring force does work, it stays the same; |

## 7. A4: fy4-14, englanti
`content/en/FY4/fy4-14/lesson.md:147`

| nyt | ehdotus |
|---|---|
| …up to about nine times when it is opened head down. | …up to about nine times when it is opened head first. |
