# Näin opiskelet -sivun rakenne: ryhmät omiksi korteikseen (2026-12-02, työjono 35, PR 1)

Opettaja (koordinaattorin chat 2.12., sanatarkasti): "I think this is https://ruukkilab.fi/en/nain-opiskelet.html abit too much
for student, I mean there is quite a lot of text and no space in between "When you are stuck" and "If you use AI" etc."

Mittaus ennen (koordinaattori, en 390 px): sivu 6 295 px, noin 1 000 sanaa, kolme H2-osiota, 21 kohtaa; ryhmäotsikot
"When you are stuck" ja "If you use AI" olivat kohtien kaltaisia H3-otsikoita ilman väliä yläpuolella.

## Mitä muuttui (jaettu, vain rakenne; ei yhtään tekstimuutosta, ei uusia näkyviä tekstejä)

- `scripts/build.py` `study_guide`: ryhmät "Kun jäät jumiin" / "When you are stuck" ja "Jos käytät tekoälyä" / "If you use AI" ovat
  kumpikin oma `<details class="study-group">`. Ryhmän otsikko on `<h3>` (osion H2:n alla) ja sen kohdat `<h4>` (ennen kaikki H3).
  Osoitteet `#jumissa` ja `#tekoaly` pysyvät (nyt `<details>`-elementin id:t).
- Puhelimella (ikkuna alle 40 rem) pieni sivun oma skripti sulkee ryhmät, joten ensin näkyvät vain otsikot; ryhmän avaa
  napauttamalla otsikkoa tai linkillä `#jumissa` / `#tekoaly`. Leveällä ikkunalla ja ilman skriptejä ryhmät ovat auki.
  Otsikkona on kielitiedoston oma ryhmäotsikko; avauksen merkki on sivuston oma ▸/▾.
- `templates/site.css`: ryhmä on kortti (reuna, pyöristys), sen yläpuolella 40 px tyhjää, otsikko serif 1,375–1,625 rem (kohtien
  otsikot 1,0625 rem lihavoituna sans).
- `scripts/check_layout.py`: uusi tarkistus `study` (väli ≥ 24 px, otsikko yhtä tasoa ylempänä ja suurempi kuin kohdat, kortti,
  otsikkorivi ≥ 40 px, puhelimella suljettu). `scripts/test_check_layout.py`: sivu läpäisee fi ja en 390 ja 1280 px:llä;
  ilman ryhmien CSS-sääntöjä tai ilman sulkevaa skriptiä tarkistus epäonnistuu.

## Sivun pituus (px, koko sivu)

| kieli | leveys | ennen | jälkeen |
|---|---|---|---|
| fi | 390 px | 6 171 | 4 864 |
| en | 390 px | 6 295 | 4 991 |
| fi-easy | 390 px | 6 097 | 4 790 |
| fi | 1 280 px | 3 521 | 3 657 |
| en | 1 280 px | 3 515 | 3 679 |

Puhelimella sivu lyhenee noin 1 300 px (21 %), kun ryhmät ovat suljettuina; leveällä ikkunalla ryhmäkortit lisäävät
noin 140 px väliä ja kehyksiä. Tekstimäärä ei muutu (se on PR 2:n luonnos, `docs/audits/2026-12-02-nain-opiskelet-lyhennys-luonnos.md`).

## Kuvat (koko sivu)

`ennen/` ja `jalkeen/`: `fi-390px.png`, `fi-1280px.png`, `en-390px.png`, `en-1280px.png`, `fi-easy-390px.png`.
Kuvat hyväksyy opettaja ennen yhdistämistä.
