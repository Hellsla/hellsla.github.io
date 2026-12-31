# ke1-2 Kemia työelämässä ja jatko-opinnoissa: kuvakaappaukset (fi, 2026-12-31)

Puhelin 390 px (2×) ja kannettava 1280 px, rakennetusta esikatselusivusta (`preview/ke/ke1-2.html`).

- `sivu-<leveys>-osaNN.jpg`: koko luku ylhäältä alas, kaikki laatikot, vaiheet, vastaukset ja ratkaisut auki.
- `tehtavat-<leveys>-osaNN.jpg`: tehtäväosio, kaikki 20 ratkaisua auki.

**Katselmointi (avoimesti):** kierros 1 oli täysi (kemia, pedagogiikka, ulkoasu); oppitunti ja tehtävät saivat FAIL-arvion, paitsi että kemian arvio tehtävistä oli PASS.
Kierros 2 oli samojen kolmen arvioijan **delta-tarkistus** (koordinaattorin päätös 2026-12-31, arvioijien kontekstiraja 600 k): he lukivat korjausten diffin
ja korjausten jälkeiset kaappaukset (ulkoasu vain muuttuneet kohdat), eivät koko lukua uudelleen, vaikka `reviews.py` ehdotti täyttä katselmusta. Kaikki kuusi
raporttia ovat PASS (luku `e40f5fa44a5dadfb`, tehtävät `255e7c245f64979a`). L2-02 ja L2-05 arvioitiin kokonaan, koska ne kirjoitettiin uudelleen.
Kierros 3 (koordinaattorin palaute: ihmisfiguurit B 1106 -tyyliin, tekstikorjaukset; raja 680 k) oli samoin delta: kemia ja pedagogiikka lukivat
tekstin muutokset, ulkoasu muuttuneet kuvat. Kaikki PASS (luku `15ff93dc85f56138`, tehtävät `7fd1c95c9f640b79`).
Kierros 4 (koordinaattorin Polish-erä: siirtotehtävä, L1-04, lääkärin käsivarsi) oli pieni delta, kaikki PASS (luku `aa040a61165be61e`, tehtävät `2a4f758c5a5d7555`).
Huomio: kierroksen 4 diffitiedosto sisälsi vahingossa rivejä muiden arvioijien raporteista (ulkoasuarvioija huomasi sen), joten arvioijien riippumattomuus ei ollut täysi tällä kierroksella.
Uudet ihmiskuvat: `nyt-uusi-ihmiskuvat.jpg` (NYT/UUSI, opettajalle). Turvallisuuslauseet odottavat opettajan hyväksyntää.

## Käännökset (en, fi-easy, 2026-12-31)

`en/` ja `fi-easy/`: koko luku 1280 px, kaikki avattuna (opettajalle ennen julkaisua). Katselmointi: kierros 1 täysi (kemia, pedagogiikka, ulkoasu kumpaankin kieleen),
korjaukset yhtenä eränä, kierros 2 delta samoilla arvioijilla (diff, ei koko lukua, vaikka `reviews.py` ehdotti osalle täyttä). Kaikki raportit PASS.
Sama erä korjasi L3-01:n ratkaisun lauseen kaikilla kielillä (B 1192) ja lisäsi "mrd":n `check_i18n.py`:n sanayksiköihin (jaettu rivi tässä PR:ssä, koordinaattorin lupa).
