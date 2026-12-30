# FY9, osa 2: korjaukset opettajalle (2026-12-23)

Raportin [FY9-2.md](https://github.com/hellsla/hellsla.github.io/pull/1980) virheet ja epäselvät kohdat on korjattu suomeksi, englanniksi ja selkosuomeksi.
Numero viittaa raportin kohtaan. Alla on suomenkielinen teksti; muut kielet sanovat saman. Mitään ei ole yhdistetty.

## Vastauskentät

| Nro | Kohta | NYT | UUSI |
|---|---|---|---|
| 1 | Aallot, Sovella 2 c | Kenttä hyväksyy väärän tuloksen 30,5 kHz (oikea 31,08 kHz) | Kohdassa c ei ole vastauskenttää; malliratkaisu ja pisteytys ennallaan |
| 2 | Aallot, Sovella 1 c | Kenttä hyväksyy arvon 110,0 Hz (oikea 108,5 Hz) | Kohdassa c ei ole vastauskenttää |
| 3 | Ympyräliike, puhelin kaarteessa | Oikea vastaus 27,62 km/h: kenttä hyväksyy myös 28 km/h, jolla puhelin liukuu | Oikea vastaus 27 km/h: 28 ei enää kelpaa |

## Tekstit

| Kohta | NYT | UUSI |
|---|---|---|
| Säilymislait, opettajan ohje | "(kuusi 15 ja yksi 14 pistettä), yhteensä 124" | "(15 pistettä kukin), yhteensä 125 pistettä" |
| Säilymislait, Sovella 5 a | "Kuinka monta prosenttia kokonaisliikemäärä muuttui kokeessa 2?" Vastaus: "Kokonaisliikemäärä pieneni noin 6,3 %" | Lisätty "Anna vastaus etumerkin kanssa." Vastaus: "Kokonaisliikemäärän muutos on noin −6,3 % eli se pieneni noin 6,3 %" |
| Säilymislait, pankki 8 | "Laske kitkan ja muiden voimien yhteenlaskettu työ W" | "Laske muiden voimien kuin painon, esimerkiksi kitkan, yhteenlaskettu työ W" |
| Ympyräliike, pankki 8 | "noin kolmasosa putoamiskiihtyvyydestä" | "noin 40 % putoamiskiihtyvyydestä" |
| Ympyräliike, geostationaarinen satelliitti | "Vastaa tunteina ja tarkista, vastaako tulos ehtoa, josta radan säde 42 200 km saatiin." | "Vastaa tunteina. Miten tulos selittää, että satelliitti näyttää pysyvän paikallaan?" Ratkaisuun lisätty: "joka kiertää päiväntasaajan yläpuolella Maan pyörimissuuntaan" |
| Kaasut, pankki 19 | "Laske nesteen paine kilopascaleina." | "Laske, kuinka suuren paineen mäntä aiheuttaa nesteeseen (ylipaine) kilopascaleina." |
| Kaasut, Sovella 5 b | Tulos 27 g/mol annettiin ilman laskua | Lasku näkyy: p₂ = 311 kPa, n₂ = p₂V/(RT₂) = 0,1852 mol, Δn = 0,1232 mol, tulos 3,28 g : 0,1232 mol ≈ 27 g/mol |
| Kaasut, englanti | "overpressure", "Core idea" | "gauge pressure", "Key idea" (samat sanat kuin muualla sivulla) |
| Kaasut, selkosuomi | "Astian muoto ei vaikuta siihen" oli väärän lauseen perässä | Lause on heti lauseen "Se riippuu vain syvyydestä ja tiheydestä." jälkeen |
| Lämpö, tarkistus 1 | "Eristetyssä astiassa 0 °C:n jää sulaa 0 °C:n vedeksi." | "Astiassa olevaan 0 °C:n jäähän tuodaan lämpöä, ja jää sulaa 0 °C:n vedeksi." |
| Lämpö, opettajan ohje | "lukee käyrästä yhden vaiheen ajan ja lämpötilat" | "lukee käyrästä yhden vaiheen energian ja lämpötilat" |
| Aallot, Pysähdy ja mieti | "Kaksi samassa vaiheessa värähtelevää lähdettä on havaintopisteestä matkaeron ½λ päässä." | "Kahdesta samassa vaiheessa värähtelevästä lähteestä havaintopisteeseen kuljettujen matkojen ero on ½λ." |
| Aallot, opettajan ohje | "palataan Tutki-tehtävässä ja Pohdinnan vastauksessa" | "palataan Pohdinnan vastauksessa" |

## Kuvat

Ennen ja jälkeen: `fy9-2-kuvaluonnokset/ennen-jalkeen.png`.

- **Kohta 4, kartan kaarrekortti:** ei muutosta tässä haarassa. `main`-haaran uudessa tunnistuskaaviossa (B 764) nopeusnuoli on jo radan tangentin suuntainen ja voima osoittaa kaarteen keskipisteeseen. Arkin luonnos on piirretty vanhaan kaavioon ja on vanhentunut.
- **Kohta 5, `fy5-2/hylly`:** ei tässä haarassa. Kuva on korjattu FY5:n haarassa `claude/kuvakorjaukset-fy5` (h/2 ja d/2), ja FY9:n pankki käyttää sitä. Arkin alempi luonnos on vanhentunut.

## Ei korjattu

- **Kohta 6:** kuvan `fy3-9/kelvin-points` englannin ja selkosuomen alt-teksti on FY3:n tiedostossa, joka ei kuulunut tähän työhön.
- **39 pientä ja 2 epävarmaa kohtaa:** ne ovat raportissa.
