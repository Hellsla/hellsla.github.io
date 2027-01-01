# KE1:n rutiinitehtävät: ehdotus (työjono 125.3)

Vain ehdotus: sisältöön, skripteihin, sivupohjiin, `lang/`-tiedostoihin ja työjonoon ei ole koskettu. Pohjat ovat tiedostossa `ehdotukset.md` (14 pohjaa), ja luvut laskee `laske.py`.

| # | Pohja | Taito | Luku |
|---|---|---|---|
| 1 | `ke1-r-ydin` | neutronit ja massaluku | ke1-3 |
| 2 | `ke1-r-elektronit` | ulkoelektronit, kuorien määrä | ke1-3, ke1-4 |
| 3 | `ke1-r-ionin-elektronit` | ionin elektronien lukumäärä | ke1-3 |
| 4 | `ke1-r-ionin-varaus` | tyypillinen ioni ryhmän mukaan | ke1-4 |
| 5 | `ke1-r-moolimassa` | yhdisteen moolimassa | ke1-7 |
| 6 | `ke1-r-ainemaara` | n = m/M | ke1-7 |
| 7 | `ke1-r-hiukkaset` | n = N/N_A | ke1-7 |
| 8 | `ke1-r-kidevesi` | kidevesi | ke1-7 |
| 9 | `ke1-r-massaprosentti` | massaprosentti | ke1-8 |
| 10 | `ke1-r-laimennus` | massaprosentti veden lisäämisen jälkeen | ke1-8 |
| 11 | `ke1-r-laimennus-vesi` | lisättävän veden massa (soveltava) | ke1-8 |
| 12 | `ke1-r-konsentraatio` | c = n/V | ke1-8 |
| 13 | `ke1-r-punnitus` | liuokseen tarvittava massa | ke1-8 |
| 14 | `ke1-r-rf` | Rf-arvo | ke1-6 |

## 1. Miten fysiikan rutiinitehtävät toimivat (FY2, FY4)

| Osa | Tiedosto |
|---|---|
| Pohja: muuttujat, kontekstit ja arvoalueet, vastauskaava, virhearvot, käsin lasketut testit (vähintään 4 varianttia kohti) | `rutiinit/<KURSSI>/<id>.json` |
| Tekstit: nimi, tilanne (kontekstikohtaisesti), kysymys, 7 ratkaisuvaihetta, virhepalautteet | `content/{fi,en,fi-easy}/<KURSSI>/rutiinit/<id>.json` |
| Arvonta: arvohilan kaikki yhdistelmät, kaksi laskutapaa (Fraction ja Decimal); tasapelit, monitulkintaiset luvut ja erottumattomat virhearvot pudotetaan; 300 riviä varianttia kohti siemenestä; taulukkoa ei committoida | `scripts/rutiini.py`, yksiköt `rutiinit/yksikot.json` |
| Sivu `<KURSSI>-rutiinit.html`, kortti per pohja; vain hyväksytysti katselmoidut pohjat | `scripts/rutiini_sivu.py`, `scripts/build.py` |
| Selain arpoo rivin, muotoilee luvut ja tarkistaa (±2 % tai puoli yksikköä, `tarkka` = täsmälleen); ratkaisu aukeaa ensimmäisen yrityksen jälkeen; vain laskurit laitteelle | `templates/rutiini.js`, `virhe.js` |
| Katselmointi: tiede, pedagogiikka, ulkoasu; sormenjälki = pohja + 3 tekstiä + yksikkötaulukko + generaattorin versio | `content/fi/<KURSSI>/rutiinit/<id>/review/`, `reviews.py rutiini-status` |
| Testit | `test_rutiini.py`, `test_rutiini_selain.py`, `rutiini.py check`, `rutiini_sivu.py check`, `check_i18n.py` |
| Työskentelyohje | `.claude/commands/rutiinit.md`, `docs/rutiinit.md` |

## 2. Mitä `ke/`-sivut tarvitsevat

Nykyisellään KE1:lle ei synny sivua, vaikka pohjat olisivat olemassa.

### Yhteinen muutos (oma PR ennen pohjia, ajetaan yksin)

**Generaattori (`scripts/rutiini.py`)**
- Kontekstikohtaiset `vakiot` (nimi, arvo, yksikkö), käytössä kaavassa, ehdoissa ja tekstin `{{…}}`-kohdissa: isotoopin Z ja A, aineen M, N_A. Nyt yhden muuttujan kaikilla arvoilla on oltava sama merkitsevien numeroiden määrä, eikä moolimassoilla ole (18,016; 58,44; 342,296). Myös muuttujaton lukutehtävä sallitaan.
- Pyöristämätön vastaus (`sn: "tarkka-luku"`): moolimassa sekä protonien, neutronien ja elektronien lukumäärät. Nykyinen generaattori pyöristää vastauksen annettuun numeromäärään.
- Vakio ei saa laukaista pudotusta "vastaus sama kuin lähtöarvo" (O-16: 8 neutronia ja 8 protonia).
- Vakiopohjassa liian lähellä oleva virhearvo pudottaa vain virheen, ei koko riviä.
- Yksikkö `l` (ja `ml`) generaattorin omiin yksiköihin. `yksikot.json`:iin ja `VERSION`-numeroon **ei kosketa**: ne ovat sormenjäljessä, ja kaikki fysiikan katselmoinnit vanhenisivat. Testi varmistaa, että fysiikan taulukot pysyvät tavulleen samoina.

**Sivu (`rutiini_sivu.py`, `templates/rutiini.js`)**
- Ratkaisuvaiheet ja kysymys kontekstikohtaisesti (nyt vain tilanne): jokaisella aineella on oma näkyvä moolimassakaavansa.
- Moolimassakaava (`aligned`) mahtumaan 360 px:n leveyteen.
- Litra näkyy pienenä l:nä (`\textsf{l}`) kuten luvuissa.
- Vihjelaatikko, jos vihjeet halutaan: nykyisellä sivulla niitä ei ole. Otsikoksi riittää nykyinen "Vihje"-teksti.

**Rakennus (`build.py`, `kemia.py`)**
- KE-kurssit rutiinisivujen silmukkaan; sivu `site/ke/KE1-rutiinit.html` (myös en ja fi-easy) mhchemin kanssa; `kemia._own()` tuntee sivun; laatta KE1:n moduulisivulle; kuvat kopioidaan.
- Lukusivujen linkit (`LINK_LUVUT` KE1:lle) vain opettajan luvalla.

**Muut**
- `ci_scope.py`: rivi `site/ke/…-rutiinit.html`-sivulle; `ci_durations.json` uusille pohjille.
- `.claude/commands/rutiinit.md`: KE-pohjien tiedekatselmoija on `chemistry-reviewer` (raportti samaan `science.md`-tiedostoon), ohjeena `docs/chemistry-guardrails.md`.

### Testit
- `test_rutiini.py`: vakiot, pyöristämätön vastaus, virheen pudotus, `l`/`ml`, fysiikan taulukot ennallaan.
- `test_kemia.py`: KE1-rutiinisivu syntyy vain, kun pohjia on; mhchem ja linkit oikein.
- `test_rutiini_selain.py`: KE-esimerkkipohja (tarkka vastaus, monivalinta, litra, kontekstin ratkaisu, `\ce{…}`).
- `check_layout.py` KE-sivulle leveyksillä 360, 390, 768 ja 1280 ratkaisut auki.
- `check_i18n.py` toimii jo KE-kansioille. `check_latex.py` ei lue rutiinitekstejä; KaTeX-virheet tarkistetaan selaintestissä.

## 3. Työjärjestys
1. Opettaja päättää alla olevat kysymykset ja pohjien valinnan.
2. Yhteinen PR (generaattori, sivu, rakennus, testit, ohje).
3. Pohjat kolmessa erässä, yksi PR erää kohti: (a) pohjat 5–8, (b) 9–13, (c) 1–4 ja 14. Jokaisessa käsin lasketut testit, kemian, pedagogiikan ja ulkoasun katselmointi.
4. Suomenkieliset tekstit opettajalle (hyväksyntä B), sen jälkeen en ja selkosuomi.
5. Taulukkokirjan atomimassat (N, Mg, K, Ba, muut) tarkistetaan ennen erää (a), samoin kaliumnitraatin liukoisuus (pohjan 12 raja 0,200 mol perustuu katselmoijan muistitietoon noin 2,7 mol/l).

## 4. Avoimet kysymykset opettajalle

1. Otetaanko kaikki 14 pohjaa vai osa?
2. Moolimassatehtävässä (pohja 5): kelpaako pyöristetty vastaus ±0,5 %:n sisällä (kuten ke1-7:n tehtävässä), vai vaaditaanko pyöristämätön arvo täsmälleen?
3. Lisätäänkö rutiinisivulle vihjelaatikko (uusi toiminto, vanha otsikko "Vihje")?
4. Tuleeko lukuihin automaattinen linkkirivi rutiiniharjoituksiin, kuten fysiikassa?
5. Atomimassat N 14,01, Mg 24,31, K 39,10 ja Ba 137,3: vahvistatko taulukkokirjasta?
6. Pohjat 10 ja 11: luvussa ke1-8 ei opeteta laimennuslaskua. Pidetäänkö ne (soveltavina), lisätäänkö asia lukuun vai jätetäänkö pois?

## 5. Katselmoinnit
`review-kemia.md` (chemistry-reviewer, Opus) ja `review-pedagogiikka.md` antoivat molemmat FAIL ensimmäisestä versiosta. Pakolliset kohdat ja useimmat suositukset on korjattu; korjattua versiota ei ole katselmoitu uudelleen.
