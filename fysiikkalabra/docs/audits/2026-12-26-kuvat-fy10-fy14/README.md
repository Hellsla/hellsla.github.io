# FY10- ja FY14-kuvat, vaihe 1 (työjono 117.10)

Opettaja 2026-12-26: "could you check the quality of the drawn images after 8?" ja ihmisistä "Use the detailed style".
Tämä on NYT/UUSI-näyttö; mitään ei ole hyväksytty eikä julkaistu. Tekstit eivät muutu.

- `a-ihmiset.png`: fy10-hyppy, fy14-fusion-debate ja fy10-hissi. Uudet hahmot: `lessons/FY10/people.py`
  (tyyli fy10-aanennopeuden avauskuvan opiskelijasta). Hissikuva on rasterikuva, jonka päälle hahmot piirrettiin
  (`hissi_hero.py`).
- `b-piirrosvirheet.png`: kytkentäkaavion kaksi plusmerkkiä, voimakuvion G-merkinnät, Cadarachen kartta.
  Kartan rantaviiva ja Étang de Berre: Natural Earth 1:10m (public domain), npm-paketti world-atlas 2.0.2.
  Durance ja Rhône on piirretty käsin paikkakuntien koordinaattien kautta (likimääräisiä).
- `c-taustat.png`: taustasääntö: kuvalla on aina sivun beige tausta, myös vihreässä tukilaatikossa
  (`.inv-tuki`, työtavat O/OO; yksi rivi `templates/site.css`), eikä kuviin piirretä valkoisia pohjia.
- `e-taustat.png`: säännön mukaan muutetut FY14-kuvat: budjetti ja Thomsonin sironta (valkoinen pohja pois),
  lorentz (kentän selitteen valkoinen laatikko) ja ionisaatio (kolme vaaleaa ruutua). Valkoiseksi jäivät
  esineet (näytöt, kytkentäalusta). Cadarachen pohjapiirroksen lattia (#fbf8f1) jäi ennalleen: se on
  piirroksen lattia, ei kuvan tausta.

## Vaihe 2: muut ihmiskuvat (d-ihmiset-2.png)

Vain piirrostyyli muuttuu; kuvan sisältö, sommittelu, fysiikka ja sanat ovat samat. Uudet päät, kaulukset,
sormiviivat ja kengänpohjat on piirretty vanhan kuvan päälle (`faces.py`, `lessons/FY10/people.py`).

- fy14-fotoni, avauskuva: kahdelle opiskelijalle kasvot, hiukset ja sormet.
- fy14-fr-bonjour, avauskuva: kahdelle tervehtijälle kasvot, hiukset, kaulukset, sormet ja kengänpohjat.
- fy14-fr-cafe, avauskuva: asiakkaille ja tarjoilijalle kasvot, hiukset, sormet ja kengänpohjat.
- fy14-fr-cadarache, avauskuva: kahdelle tulijalle kasvot, hiukset, kaulukset, sormet ja kengänpohjat.
- fy14-fr-nombres, avauskuva: myyjälle ja ostajalle kasvot, hiukset, sormet ja ostajalle kengänpohjat.
- fy10-muotokerroin, avauskuva: opiskelijan koko pää on piirretty uudelleen (ääriviiva, nenä, suu, korva, hiukset).

Opettaja ei ole vielä hyväksynyt kuvia.
