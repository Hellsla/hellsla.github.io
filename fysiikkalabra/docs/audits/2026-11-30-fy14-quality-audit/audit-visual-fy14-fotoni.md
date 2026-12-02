VERDICT: FAIL
CONTENT-HASH: 45015eceb9a26a91

Auditointi (visuaalinen, koko katselmus), yksikkö fy14-fotoni (en). Hash on paketin antama; `reviews.py hash` ei tunne yksikköä (ei oppituntikansiota), joten en voinut ajaa sitä uudelleen.

## Critical
- Ei löytynyt.

## Major
- [Major] unit.md, Worked example, kuvio `fit` (kaaviokuvat stage-sovella-390-2, sovella-1280-2) — Kuvaaja on heikko opetuskäytössä. (a) Akselit alkavat katkaistuina (x noin 4, y noin 0,3) ilman merkintää, eikä origoa näy; (b) sovitettu suora jatkuu mittauspisteiden (4,80–7,40) ulkopuolelle yhtenäisenä, ei katkoviivana (extrapolaatio ei eroa interpolaatiosta); (c) esimerkki käyttää leikkauskohtaa $b = -1.34\ \text{V}$ ja $W \approx 1.34\ \text{eV}$, mutta kuvasta sitä ei voi lukea; (d) teksti "fit: slope = 3.96·10^-15 V·s" ja "example data" on asetettu itse kuvaajan alueelle ruudukon päälle, ja kuvaaja on pieni (noin kolmannes sarakkeen leveydestä). Miksi: kuvaaja on koko yksikön keskeinen opetus (suoran sovitus), ja NOTES §3 vaatii interpolaation ja ekstrapolaation erottamista. Korjaus: piirrä suora vain datan välille, jatka katkoviivalla y-akselille tai merkitse akselin katko; siirrä selitteet kuvaajan ulkopuolelle; suurenna kuva.

## Minor
- [Minor] unit.md koko teksti — Yksikkö kirjoitetaan välilyönnillä `\ ` eikä ohuella `\,` ($10\ \text{s}$, $100\text{–}300\ \text{V}$, $0.93\,\text{V}$ sekaisin); ulkoasussa tulee leveä väli (ks. tutki-390-2/4) ja kirjoitus on epäjohdonmukaista. Korjaus: `\,` kaikkialle.
- [Minor] inquiry.json, Test and assess -tehtävien otsikot ja vaihtoehdot — "Graph: which axes for e/m?" ja vaihtoehto "not exactly 6.626" ovat tavallista tekstiä, ei LaTeXia (tarkista-390-1). Korjaus: $e/m$, $6.626$.
- [Minor] Theory, "After the visit" -kortin ennusteyhteenveto (selita-1280-1) — neljä riviä "You have not answered yet: go to the prediction", mutta vain kolmella on otsikko (Prediction 4 puuttuu). Korjaus: nimeä neljäs rivi.
- [Minor] Worked example, Substitution — "B = 0.7155 · …": luku $(4/5)^{3/2}$ sijoitetaan ilman välivaihetta (sovella-390-4); esimerkin 2 ratkaisussa kerroin ilmestyy tyhjästä. Korjaus: lisää rivi $(4/5)^{3/2} = 0.7155$.
- [Minor] Worksheet-taulukot (tutki-390-7/8) — tyhjät rivit ovat matalia (noin 40 px) käsin kirjoitettavaksi tulostettuna; mittaustaulukot ovat kapeampia kuin laatikko. Pelkkä huomio.

## Checked
Avasin täysikokoisena: top-1280, intro-390, tutki-390 1, 2, 4, 5, 7, 8 ja tutki-1280-1, -3 (e/m-kuvio, taulukot), herata-390-1, ennusta-390-1, selita-390-2 ja selita-1280-1, sovella-390-1…4 ja sovella-1280-2, -3 (kuvaaja, esimerkki 2 ja ratkaisu avattuna), tarkista-390-1, fx-4-390 (järjestystehtävä), teacher-390-1. Hero ja e/m-kuvio tarkastettu; e/m-kuvion fysiikka (B ulos sivusta, v ylös, F vasemmalle elektronille) on yhdenmukainen eikä se herätä epäilystä. Kuvioiden tekstit ovat lähteessä 24–28 px (talonsääntö täyttyy).
Vain contact sheet -tasolla (en avannut yhtäkään contact-N.png:tä erikseen) tai en lainkaan: tutki-390-3, 6, 9, 10, sovella-390-5…10, sovella-1280-1, 4…8, tarkista-390-2…4 ja 1280-1…3, fx-1…3 ja fx-5, sources, credits, teacher-390-2…6, teacher-1280-*, selita-390-1, 3, 4, selita-1280-2, 3, ennusta 1280-*. Sovella-ratkaisu avattuna katsottu vain esimerkistä 2.

## Scores
illustrations 3 · typography 4 · Finnish (English text, judged in its own language) 4 · accessibility 4

Lopullinen kontekstikoko: noin 120 k tokenia (arvio).
