# PR 1:n uudet näkyvät tekstit U1–U5 hyväksyttäväksi

Päiväys 2026-12-05 (päivitetty opettajan vastauksen jälkeen). Työjono 52.1. Ei ole lisätty sivustoon eikä lang-tiedostoihin; odottaa opettajan lupaa (juuren `CLAUDE.md` "General UI line").
Lähde: suunnitelma luku 5.3. Muoto vahvistettu: otsikko `h (m),p (kPa)` (tämän kansion README).
Käännökset en ja fi-easy kulkevat A1:n kautta, kun suomi on hyväksytty. `{{name}}` on tiedostonimi, esim. `ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv`.

| # | Missä | fi | en | fi-easy |
|---|---|---|---|---|
| U1 | painikkeen `aria-label` ja `title` (ei näkyvää tekstiä); **olemassa oleva avain `exp_csv`, ei uutta tekstiä** | Lataa CSV | Download CSV | Lataa CSV |
| U4 | tiedostonimen tunniste, kun viennissä ei ole hajontaa (tarkat simuloidut arvot) | simuloitu | simulated | simuloitu |
| U5 | tiedostonimen tunniste, kun viennissä on sisäänrakennettu hajonta | simuloitu-hajonta | simulated-scatter | simuloitu-hajonta |

Opettajan vastaus (2026-12-05, sanatarkasti): "Pitää olla painike vain ei tekstinä". Tulkinta: sivulle tulee vain pieni ikonipainike, ei näkyvää tekstiä.
**U2 (tilarivi latauksen jälkeen) ja U3 (virhetilarivi) on poistettu.** Numerot jäävät tyhjiksi, jotta U4 ja U5 pysyvät viitteinä.

Opettajan toinen vastaus (2026-12-05): "Pelkkä painike". **PR 1 ei lisää yhtään uutta käyttöliittymätekstiä**: U1 on olemassa oleva, jo hyväksytty `exp_csv` painikkeen `aria-label`/`title`-nimenä
(fi "Lataa CSV", en "Download CSV", fi-easy "Lataa CSV": tarkistettu kolmesta lang-tiedostosta, rivi 314). Ei näkyvää tekstiä, ei uusia lang-avaimia.

Huomioita:
- Palaute ilman tekstiä: onnistuessa painikkeen kuvake vaihtuu hetkeksi ruksiksi; virheen yhteydessä painike pysyy ennallaan. Varakeino on olemassa oleva **Kopioi taulukko** -polku (`inquiry.exp_copy`, ei uutta tekstiä).
- U4 ja U5 ovat tiedostonimen tunnisteita, eivät sivutekstiä; U5 (sisäänrakennettu hajonta) on aina käytössä, kun kokeella on `noise`-sarake (B 255).
- `exp_csv` ei nimeä Graphical Analysis Proa (B 260 P5 ei toteudu painikkeen nimessä).
- Metariviä ei viedä, ennen kuin opettaja kertoo sen toimivan (B 261); siihen ei liity tekstiä.

## Painikkeen ikoni (opettaja 2026-12-05: "ei tarvitse tekstiä vaan joku export sumboli")

Painikkeessa on vain symboli; `aria-label` ja `title` = `exp_csv`. Ikoni on yksi inline-SVG samalla tyylillä kuin Nollaa- ja Kopioi taulukko -painikkeet (24 × 24, viiva 2, `currentColor`, pyöreä kärki, 40 × 40 px painike).
Vaihtoehdot kuvina kansiossa `ikonit/`: oikea `fy3-4`-sivun Koe 1 (esikatselu, sama paikka kuin Koe 3:ssa on: painike Nollaa- ja Kopioi taulukko -painikkeiden vieressä, taulukon yläpuolella; taulukon rivit ovat esimerkkiarvoja),
`<vaihtoehto>-normaali-1280.png`, `…-360.png` ja onnistumistila (ruksi) `<vaihtoehto>-onnistui-1280.png`, `…-360.png`; SVG-tiedostot `A…`, `B…`, `C…`. Painike on ääriviivatyyliä kuten Kopioi taulukko (`exp-copy exp-icon`).

| | Ikoni | Huomio |
|---|---|---|
| A | nuoli alas lokeroon (viiva alla) | yksinkertaisin, tavallinen "lataa" |
| B | nuoli ulos laatikosta | "vie"; muistuttaa ulkoista linkkiä |
| C | taulukko ja nuoli alas | kertoo, että ladataan taulukko; hieman tiheämpi 20 px:ssä |

Suositus: A tai C (latausta tarkoittavat, ei sekoitu linkkiin). Opettaja valitsee. Onnistumistila: kuvake vaihtuu hetkeksi ruksiksi (`M5 12.5l4.5 4.5L19 7`), sama kaikilla vaihtoehdoilla.
