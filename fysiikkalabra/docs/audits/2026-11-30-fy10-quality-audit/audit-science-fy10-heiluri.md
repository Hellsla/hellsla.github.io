VERDICT: PASS
CONTENT-HASH: 2b5163f052f69f7c

# Tiedeauditointi: fy10-heiluri (Putoamiskiihtyvyyden määrittäminen heilurin avulla)

Tiedostot: `content/fi/tutkimukset/fy10-heiluri/{investigation.json,investigation.md,teacher.md}`, kuvat `fy10-heiluri-setup.webp` ja SVG `model`. Hash tarkistettu alussa ja lopussa (`investigations.py hash`): 2b5163f052f69f7c.

## Critical
Ei yhtään.

## Major
Ei yhtään.

## Minor
1. **Merkintä: sama symboli suureelle ja sen arvolle** (investigation.md, Epävarmuus ja luotettavuus, Raportoi). Lainaus: "Ilmoita putoamiskiihtyvyys muodossa $g = (g \pm \Delta g)\,\text{m/s}^2$". Yhtälön kummallakin puolella on $g$, joten merkintä on kehämäinen. Korjaus: $g = (\bar{g} \pm \Delta g)\,\text{m/s}^2$ tai sanallisesti "muodossa $g = (\ldots \pm \ldots)\,\text{m/s}^2$".
2. **Opettajan ohjeessa ei ole odotettua tulosta** (teacher.md). Ohje sanoo oikein, mitä tyypilliset virheet tekevät tulokselle ("$g$ tulee nelinkertaisena", vakiotermi mutta sama kulmakerroin), mutta siinä ei kerrota, mitä huolellisella mittauksella saadaan. Korjaus: lisää yksi lause, esimerkiksi: Suomessa $g \approx 9{,}82\,\text{m/s}^2$; kun $l = 0{,}20$–$1{,}0\,\text{m}$, $T \approx 0{,}9$–$2{,}0\,\text{s}$. Huolellisella kymmenen heilahduksen ajanotolla tulos osuu tyypillisesti noin 1–2 %:n päähän taulukkoarvosta.
3. **Ajanoton epävarmuus kolmesta toistosta** (investigation.md, tuki O OO). Lainaus: "Ajanoton epävarmuuden voit arvioida toistojen hajonnasta, esimerkiksi suurimpana poikkeamana keskiarvosta." Kolmen toiston hajonta voi sattumalta olla hyvin pieni. Suojakaiteiden esimerkin mukaan käsin otetun ajan epävarmuus on noin $0{,}2\,\text{s}$. Kyseessä on C-tason yksinkertaistus. Halutessa lisätään: "kuitenkin vähintään oman reaktioaikasi suuruinen".

## Tarkistettu
- Malli $T = 2\pi\sqrt{l/g}$ ja sen neljä ehtoa (pieni kulma, pistemäinen kuula, kevyt venymätön lanka, pieni ilmanvastus, liike yhdessä tasossa) on kerrottu siinä kohdassa, jossa mallia käytetään. Linearisointi $T^2 = (4\pi^2/g)\,l$, kulmakertoimen yksikkö $\text{s}^2/\text{m}$, $g = 4\pi^2/a$ sekä $\Delta g/g = \Delta a/a$, $\Delta T = \Delta t/N$ ja $\Delta(T^2)/T^2 = 2\,\Delta T/T$ ovat oikein.
- Omalla skriptillä laskettu: sivusiirtymä $l/10$ vastaa kulmaa $5{,}7^\circ$ ja $l/6$ kulmaa $9{,}6^\circ$, joten väite "noin kymmenen astetta" pitää. $T_0(1+\theta^2/16)$ verrattuna tarkkaan elliptiseen ratkaisuun: $10^\circ$: 1,00190 / 1,00191; $45^\circ$: 1,0386 / 1,0400. Malli on siis hyvä "kohtalaisilla kulmilla". Kun $l = 1\,\text{m}$ ja $\Delta T = 0{,}02\,\text{s}$, jaksonajan kasvu ylittää epävarmuuden noin $23^\circ$:n kulmassa, mikä on johdonmukaista pienten kulmien rajan kanssa. Laajennuksen akselit ($T$ ja $\theta^2$, vakiotermi $T_0$, kulmakerroin $T_0/16$) ja $\sin\theta = x/l$ ovat oikein.
- Väärästä kohdasta mitattu pituus antaa positiivisen vakiotermin eikä muuta kulmakerrointa (rivi 164 ja teacher.md). Puolikkaan jaksonajan mittaaminen antaa kulmakertoimeksi $a/4$, jolloin $g$ tulee nelinkertaisena. Kumpikin väite on oikein.
- `setup`-kuva: lanka on yhtä pitkä molemmissa kuulan asennoissa (noin 662 px), $l$ on mitattu ripustuskohdasta keskipisteeseen ja kulma on noin $20^\circ$. Kuvateksti kertoo, että kulma on piirretty suurennettuna. `model`-kuva: origon kautta kulkeva suora ja kulmakerroin $\Delta(T^2)/\Delta l = 4\pi^2/g$ ovat oikein.
- Epävarmuus noudattaa suojakaiteita: jyrkin ja loivin suora ovat arvio, ja tuloksen yhteensopivuus taulukkoarvon kanssa todetaan välien avulla. Tarkistusmittaus (massa ja kulma) verrataan epävarmuuteen. Turvallisuusohjeet ovat asianmukaiset.

## Scores
| Ulottuvuus | Pisteet | Peruste |
|---|---|---|
| 1 Fysiikka ja matematiikka | 5 | Jokainen väite ja luku laskettiin uudelleen, ja mallin ehdot on kerrottu käyttökohdassa. |
| 6 Kokeellinen päättely (fysiikan malli ja epävarmuus) | 4 | Kokeellinen osa on vahva. Opettajan ohjeesta puuttuu odotettu tulos, ja $g = (g \pm \Delta g)$-merkintä on kehämäinen. |
