# Pohjatiedot-linkit (2026-12-01)

Opettajan pyyntö: pohjatiedon teksti on itse linkki lukuun, erillinen "luku …" -rivi poistuu.
Toteutus: `scripts/inquiry.py` `prior_html`; linkin `title` = olemassa oleva `inquiry.prior_chapter` + luvun nimi (ei uusia käyttöliittymätekstejä). Linkki saa sivuston tavallisen linkkityylin. Jos lukua ei löydy, vanha muoto säilyy. Englanninkielisen sivun luku haetaan `content/<lang>/…/meta.json`-otsikosta.

Kuvat (Pohjatiedot-osio, fy2-2): `ennen/` ja `jalkeen/`, tiedostot `<kieli>-fy2-2-<leveys>.png`
(fi, en, fi-easy; 390 ja 1280 px). Opettaja hyväksyy kuvat ennen yhdistämistä.
