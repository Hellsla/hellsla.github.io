# Työjono 40.4: itsearvio ja luvun kehys (ennen ja jälkeen)

Kuvat: `ennen/` = `main` (e3a703d8), `jalkeen/` = tämä haara. Leveydet 390 px ja 1280 px. Sivut: `fy9-liike` fi, en ja fi-easy sekä `fy4-1` fi (FY1–FY8-luku).

| Tiedosto | Näyttää |
|---|---|
| `itsearvio-<sivu>-<kieli>-<leveys>.png` | itsearvion viisi tasoa, yksi taso valittuna ("Osaan") |
| `luvun-alakehys-…png` | luvun alaosa: Edellinen / Seuraava luku |
| `luvun-ylakehys-…png` | sivun ylälaita (polku ja nuolet; ei muutosta) |
| `ratkaisut-painike-…png` | Tehtävät-vaiheen ylä: "Lataa kaikki ratkaisut" |

Muutokset
- Itsearvio puhelimella (alle 40 rem): viisi tasoa yhtenä värillisenä rivinä (viisi 44 px painiketta), valittu taso saa täyden värin ja ruksin; valitun tason nimi lihavoituna rivin alla, sen alla kuten ennenkin lauseen teksti. Ruudunlukija lukee tasojen nimet kuten ennen. Alkaen 40 rem tasot ovat nimettyinä kuten ennen.
- Luvun alakehys: "Edellinen luku" / "Seuraava luku" → nuoli + luvun nimi; entiset sanat jäävät linkin nimeksi ruudunlukijalle (`lang/` `chapter_prev`, `chapter_next`). Kurssisivulle vievä linkki (ensimmäinen ja viimeinen luku) ennallaan.
- "Lataa kaikki ratkaisut" → lataussymboli + "Ratkaisut" (en "Solutions"; uusi avain `palautus_download_short`); entinen teksti on painikkeen nimi (`aria-label`).

Ei tehty (kysytään opettajalta erikseen): "Ratkaise yo-tyylinen tehtävä" → "Yo-tehtävä" jää ennalleen.
