# PR 1:n uudet näkyvät tekstit U1–U5 hyväksyttäväksi

Päiväys 2026-12-05 (päivitetty opettajan vastauksen jälkeen). Työjono 52.1. Ei ole lisätty sivustoon eikä lang-tiedostoihin; odottaa opettajan lupaa (juuren `CLAUDE.md` "General UI line").
Lähde: suunnitelma luku 5.3. Painikkeen teksti nimeää Graphical Analysis Pron (B 260 P5). Muoto vahvistettu: otsikko `h (m),p (kPa)` (tämän kansion README).
Käännökset en ja fi-easy kulkevat A1:n kautta, kun suomi on hyväksytty. `{{name}}` on tiedostonimi, esim. `ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv`.

| # | Missä | fi | en | fi-easy |
|---|---|---|---|---|
| U1 | painikkeen `aria-label` ja `title` (ei näkyvää tekstiä) | Lataa mittaustiedosto Graphical Analysis Prolle | Download data file for Graphical Analysis Pro | Lataa mittaukset tiedostona Graphical Analysis Prolle |
| U4 | tiedostonimen tunniste, kun viennissä ei ole hajontaa (tarkat simuloidut arvot) | simuloitu | simulated | simuloitu |
| U5 | tiedostonimen tunniste, kun viennissä on sisäänrakennettu hajonta | simuloitu-hajonta | simulated-scatter | simuloitu-hajonta |

Opettajan vastaus (2026-12-05, sanatarkasti): "Pitää olla painike vain ei tekstinä". Tulkinta: sivulle tulee vain pieni ikonipainike, ei näkyvää tekstiä.
**U2 (tilarivi latauksen jälkeen) ja U3 (virhetilarivi) on poistettu.** Numerot jäävät tyhjiksi, jotta U4 ja U5 pysyvät viitteinä.

Huomioita:
- **U1 on ainoa teksti ja se on vain `aria-label`/`title`** (esteettömyys), ei näkyvää tekstiä; se kuuluu hyväksyntään kuten muidenkin ikonipainikkeiden.
- **Olemassa oleva avain:** `inquiry.exp_copy` ("Kopioi taulukko") on Kopioi-painikkeen avain; `exp_csv` ("Lataa CSV" / "Download CSV") löytyy lang-tiedostoista mutta ei nimeä ohjelmaa. Jos uutta tekstiä ei haluta lainkaan, U1 = `exp_csv`; muuten U1 on yksi uusi avain, joka nimeää Graphical Analysis Pron (B 260 P5). Opettajan valinta.
- Palaute ilman tekstiä: onnistuessa painikkeen kuvake vaihtuu hetkeksi ruksiksi; virheen yhteydessä painike pysyy ennallaan. Varakeino on olemassa oleva **Kopioi taulukko** -polku (ei uutta tekstiä).
- U4 ja U5 näkyvät vain tiedostonimessä, eivät sivulla. U5 (sisäänrakennettu hajonta) on aina käytössä, kun kokeella on `noise`-sarake (B 255).
- Metariviä ei viedä, ennen kuin opettaja kertoo sen toimivan (B 261); siihen ei liity tekstiä.
