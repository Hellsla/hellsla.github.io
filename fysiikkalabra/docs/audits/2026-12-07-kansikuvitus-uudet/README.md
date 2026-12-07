# Vihkojen kansikuvitus, vaihe 1 (työjono 65.1, B 293, B 295)

**Tila: teacher approved the covers (B 307 pending on main); the 29 SVGs are now in `assets/shared/vihkokuvitus/`. Merge only after B 307 is on main.**

- (SVG-tiedostot ovat nyt `assets/shared/vihkokuvitus/`) 21 uutta: FY1 osa 2, FY2 osa 2, FY3 osat 2–4, FY4 osat 2–4, FY5 osat 2–4, FY6 osat 2–4, FY7 osat 2–4, FY8 osat 2–5.
  Sama piirrostyyli ja paletti kuin hyväksytyissä (`#1a4b2e`, `#d76a10`, `#dfe6d5`, `#7d9a86`, `#f7f3ec`, viewBox `0 0 220 180`, ei tekstiä).
  Jokainen kuvaa oman osansa lukuja (katso `booklets/booklets.json` ja `curriculum.json`).
- `uudet-<kurssi>-osa<k>.png`: jokainen uusi kuva isona.
- `kaikki-kannet.png`: kaikki 29 etukantta yhdessä (esikatselu: hyväksytyt 8 + uudet 21; luvut on asetettu karkeasti, oikeat kannet ottavat otsikot sivuilta).
- `esikatselu.py <kansio>`: tekee ne ja tarkistaa, ettei mikään kansi ylity.

Sisältö osittain (fysiikka tarkistettavaksi): FY1/2 vapaa pudotus (kasvavat välit), tasainen liike, tiheys; FY2/2 polttoaine, voimalinja, jäähdytystorni, ilmasto;
FY3/2 hydrostaattinen paine (nuolet kasvavat syvyyden mukana), jää ja lämpö; FY3/3 kaasun hiukkaset, isotermit, lämpölaajeneminen; FY3/4 energiatase;
FY4/2 voimakuvio kaltevalla tasolla, kytketyt kappaleet, laskuvarjo; FY4/3 mekaaninen energia, vesipyörä; FY4/4 Newtonin kehto ja kärryt;
FY5/2 satelliitti, jousi, heiluri; FY5/3 seisova aalto, interferenssi, rako; FY5/4 kaiutin, ultraääni, seismogrammi;
FY6/2 vastus, sisäinen resistanssi, sähkömittari; FY6/3 varaukset, tasainen kenttä, kondensaattori; FY6/4 LED, diodi, aurinkokenno, sähköauto;
FY7/2 induktio, muuntaja, vaihtovirta; FY7/3 prisma, valokuitu, mustan kappaleen spektri; FY7/4 kaksoisrako, polarisaattorit, langaton lataus;
FY8/2 orbitaalit, energiatasot kuopassa, laser; FY8/3 ydin, hajoamiskäyrä (puoliintumisajat), fissio; FY8/4 säteilymerkki, suojaus, TT-rengas; FY8/5 hiukkastaulukko, spiraaligalaksi, laajeneva maailmankaikkeus.

Kun opettaja hyväksyy (B-kirjaus), hyväksytyt kuvat siirretään `assets/shared/vihkokuvitus/`-kansioon (nimi `FY<n>-osa<k>.svg`); `print_book.py` ottaa ne silloin käyttöön ja osat rakennetaan uudelleen.
