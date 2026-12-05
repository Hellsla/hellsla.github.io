# PR 1:n uudet näkyvät tekstit U1–U5 hyväksyttäväksi

Päiväys 2026-12-05. Työjono 52.1. Ei ole lisätty sivustoon eikä lang-tiedostoihin; odottaa opettajan lupaa (juuren `CLAUDE.md` "General UI line").
Lähde: suunnitelma luku 5.3. Painikkeen teksti nimeää Graphical Analysis Pron (B 260 P5). Muoto vahvistettu: otsikko `h (m),p (kPa)` (tämän kansion README).
Käännökset en ja fi-easy kulkevat A1:n kautta, kun suomi on hyväksytty. `{{name}}` on tiedostonimi, esim. `ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv`.

| # | Missä | fi | en | fi-easy |
|---|---|---|---|---|
| U1 | painikkeen `aria-label` ja `title` (ei näkyvää tekstiä) | Lataa mittaustiedosto Graphical Analysis Prolle | Download data file for Graphical Analysis Pro | Lataa mittaukset tiedostona Graphical Analysis Prolle |
| U2 | tilarivi latauksen jälkeen | Tiedosto ladattu: {{name}}. Avaa se Graphical Analysis Prossa. | File downloaded: {{name}}. Open it in Graphical Analysis Pro. | Tiedosto on ladattu: {{name}}. Avaa tiedosto Graphical Analysis Prossa. |
| U3 | tilarivi epäonnistuessa | Lataus ei onnistunut. Valitse taulukko tekstikentästä ja kopioi se itse. | The download did not work. Select the table in the text box and copy it yourself. | Lataus ei onnistunut. Valitse taulukko tekstikentästä ja kopioi se itse. |
| U4 | tiedostonimen tunniste, kun viennissä ei ole hajontaa (tarkat simuloidut arvot) | simuloitu | simulated | simuloitu |
| U5 | tiedostonimen tunniste, kun viennissä on sisäänrakennettu hajonta | simuloitu-hajonta | simulated-scatter | simuloitu-hajonta |

Huomioita:
- U1 ja U2 nimeävät Graphical Analysis Pron. U2 on ohjerivi ("Avaa se …"): ei lupausta, että tiedosto aukeaa itsestään (suunnitelman R3).
- U4 ja U5 näkyvät vain tiedostonimessä, eivät sivulla. U5 (sisäänrakennettu hajonta) on aina käytössä, kun kokeella on `noise`-sarake (B 255).
- Metariviä ei viedä, ennen kuin opettaja kertoo sen toimivan (B 261); siihen ei liity tekstiä.
