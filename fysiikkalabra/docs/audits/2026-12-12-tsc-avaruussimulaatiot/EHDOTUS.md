# 75.G: TSC:n avaruustyyliset simulaatiot ja laajennettu animoitu aikajana (VAIHE 1: ehdotus, ei toteutusta)

Pyyntö (opettaja 2026-12-12, englanniksi): "Stuff in space style simulation for TSC - the timeline could be a bit more extensive and animated."
Tämä tiedosto on vain ehdotus. Mikään sivu, simulaatio tai jaettu tiedosto ei muutu. Toteutus alkaa vasta opettajan hyväksynnän jälkeen
(sääntö 5: hyväksyntä vain opettajan sanoin, vakiohyväksyntä A tai kirjattu B).

Mockupit (360 ja 1280 px), `mockup/`: `timeline-*.png`, `orbit-*.png`, `delay-*.png` (lähde `*.html`, ei ulkopuolisia resursseja). Ne ovat
ideakuvia: luvut Orbit Labissa on laskettu lessonin 3 kaavoista, Signal Delayn etäisyydet ovat esimerkkejä, aikajanan kuvat paikkamerkkejä.

## (a) Nykytila

### Nykyinen aikajana (queue 71.11, lesson 1)
- `assets/sims/transatlantic/space-timeline/` (`sim.js` 75 riviä, `sim.css`, `img/`): p5 ilman canvasia, `noCanvas()`; 7 tapahtumaa
  (Apollo 11 1969, Apollo 17 1972, Hubble 1990, aseman ensimmäinen osa 1998, jatkuva asuminen 2000, Ingenuity 2021, Artemis I 2022), kukin
  painike (`aria-expanded`), joka avaa kuvan, tekstin ja lähderivin. Kuvat: 3 piirrettyä SVG:tä, 3 NASA-valokuvaa (ISS, Perseverance, Artemis I).
  Staattinen `fig-timeline` jää no-JS-varaksi. Näppäimistö: nuolet siirtävät fokusta. Kevyt 0,18 s häivytys vain `prefers-reduced-motion: no-preference`.
- Puutteet: vain 7 tapahtumaa ja vain NASA/Yhdysvallat (ei ESA:a, ei muita maita, ei yrityksiä); väli ei ole ajan mittakaavassa (tekstikin sanoo
  sen); ei aikaa liikkeessä, ei suodatusta, ei kontekstia ("missä olemme nyt"), ei etäisyyttä tai suuruusluokkia; sama ISS-kuva kahdesti;
  teksti "teksteistä vain englanniksi" (oikein, kurssi on englanniksi). Teksti ja lähteet kovakoodattu sim.js:ään, ei lang-tiedostoon
  (poikkeus: `NO_CANVAS` ja ei-sim-listalla `test_sim_text.py`).
- Lähderivit ovat jo kuvakohtaisia (hyvä käytäntö, säilytetään).

### TSC:n simulaatiot
| Sim | Lesson | Mitä | Huomio |
|---|---|---|---|
| `space-timeline` | 1 | 7 painiketta + kuva | ei fysiikkaa; ei mitattavia suureita |
| `thermal-insulation` | 2 | lämmöneristys, `model.js` + `sim.js` (186 r.), p5-canvas 600×400, nopeusvalinta, edelliset ajot katkoviivana, LaTeX-tekstit `lab()`, `lang sims.thermal-insulation`, `test_thermal_insulation.py` | ainoa oikea simulaatio; malli kaikille uusille |
| muut 14 lessonia | 3–16 | ei simulaatiota | taulukko- ja paperitehtäviä |

### Mitkä lessonit hyötyisivät
- **L3 Satellites**: ydin on $v=\sqrt{GM/r}$ ja $T=2\pi r/v$, ja oppilas laskee viiden korkeuden taulukon käsin, mutta ei näe rataa, nopeuden ja
  jakson kasvua eikä Keplerin $T^2/r^3$ -vakiota. Suurin aukko.
- **L10 Apollo 13**: energiabudjetti ($P=UI$, $E=Pt$) tehdään taulukolla; järjestelmien sulkeminen ja jäljellä oleva aika olisi eläväksi
  tehtävissä.
- **L4 / L8 / L9**: aikaero ja viive (`time-gap.svg`, kumppanin viestit), toistomittaukset.
- **L2**: paino vs. massa (`weight-70kg.svg`), keinopaino pyörivässä asumismoduulissa; lämpö on jo kattavasti.
- **L1**: aikajana (c-kohta).

## (b) Ehdotetut simulaatiot (5)

Yhteiset reunaehdot: koodi `assets/sims/transatlantic/<nimi>/` (`sim.js`, `model.js`), merkkijonot `lang/fi.json` `sims.<nimi>`, kaikki
canvas-tekstit LaTeXina `lab()`-apurilla (kopioidaan `thermal-insulation`ista), nopeusvalinta hidas · normaali · nopea, tauko/alusta, vain
muistissa (ei tallennusta, ei verkkoa), `simulaatio`-lohko olemassa (`jaksot.py` ei muutu), kolme suljettua laatikkoa (Käyttöohje, Mallin
oletukset, Laskennan selitys), testi mallin suureille (`test_<nimi>.py`) ja `test_sims.py`. Hyväksytty simulaatio ei lisää tehtäviä lessoniin;
se korvaa tai tukee olemassa olevaa taulukkotehtävää (UI-linja: ei uutta ohjetekstiä ilman lupaa).

| # | Simulaatio | Lesson | Fysiikka | Työmäärä* |
|---|---|---|---|---|
| 1 | **Orbit Lab** (rataliike, kiertonopeus, jakso) | 3 | $v=\sqrt{GM/r}$, $T=2\pi r/v$, $g_h=GM/r^2$, Kepler $T^2/r^3$ | 2 PR, ≈ 2–3 pv |
| 2 | **Signal Delay** (valon ja signaalin viive) | 4 (+3, 8–9) | $t=s/c$, edestakainen matka $2t$, c=$3{,}00\cdot10^8\,\text{m/s}$ | 1–2 PR, ≈ 1,5 pv |
| 3 | **Power Budget** (Apollo 13: energia ja teho) | 10 | $P=UI$, $E=Pt$, jäljellä oleva aika $t=E/P$ | 1–2 PR, ≈ 1,5–2 pv |
| 4 | **Spin Habitat** (keinopaino pyörivässä moduulissa) | 2 (+3) | $a_n=v^2/r=\omega^2 r$, $F=ma$, paino vs. massa | 1–2 PR, ≈ 2 pv |
| 5 | **Rocket & ΔV** (rakettiyhtälö) | 3 "Go further" / 16 | liikemäärä, $\Delta v=v_e\ln(m_0/m_1)$ | 2 PR, ≈ 2–3 pv; **valinnainen**, ei suositella ennen 1–3 |

\* Työmäärä = mallin, canvasin, merkkijonojen, testien ja kolmen katselmoinnin kanssa; arvio, perusteena `thermal-insulation` (#1211, 2 PR).
Jokainen PR kulkee omana CI-jonona (≈ 30 min); ei jaettuja muutoksia.

### 1. Orbit Lab (lesson 3) — suositus nro 1
- **Fysiikka**: satelliitin ainoa voima on gravitaatio, $G\dfrac{Mm}{r^2}=m\dfrac{v^2}{r}$; massa supistuu. Mittakaavassa piirretty Maa ja
  rata ($R=6371\,\text{km}$), "Newtonin tykki" -tila: lähtönopeus 3–11 km/s näyttää putoamisen, ympyrän, ellipsin ja pakenemisen (pakenemisnopeus
  kuuluu kurssin laajuuteen vain nimeämisenä; ellipsi voidaan jättää pois ensimmäisestä PR:stä).
- **Mitattavat suureet**: korkeus $h$, säde $r=R+h$, nopeus $v$, jakso $T$ (ja näkyvä kello), $g_h$ ja $T^2/r^3$ (vakio, $4\pi^2/GM$).
- **Oppilas säätää**: korkeuden liukusäädin 200–36 000 km, pikavalinnat (ISS, polaarinen, navigointi, geostationaarinen: sama lista kuin lessonin
  taulukossa). **Tutkii**: ennustaa ensin (lessonin Predict first), sitten ajaa 4 korkeutta ja täyttää lessonin taulukon; kuvaaja $T(r)$ saa
  pisteet; kaksi edellistä ajoa katkoviivana. **Päättelee**: miksi nopeus pienenee korkeuden kasvaessa; miksi geostationaarisella radalla
  $T\approx24\,\text{h}$; miksi $T^2/r^3$ on vakio.
- **Lessoni**: L3 "The speed and the period of a circular orbit" ja työosan taulukko (`readings`); sim tarkistaa oppilaan käsinlaskun, ei korvaa
  sitä (laskeminen pysyy tehtävänä).
- **Uudelleenkäyttö**: `thermal-insulation`: `lab()`, nopeus/tauko/alusta-rivi, edelliset ajot, kuvaajan akselit, merkkijonomalli; uusi: `model.js`
  ratamalli (puhdas, testattava), Maa-grafiikka.
- **Rajaus**: ei yhden kappaleen ongelman N-kappaleen laajennusta, ei ellipsejä ensimmäisessä versiossa.

### 2. Signal Delay (lesson 4, 3, 8–9) — suositus nro 2
- **Fysiikka**: $t=s/c$; viesti ja vastaus $2t$. Kohteet: geostationaarinen satelliitti, Kuu, Aurinko, Mars (vaihteleva etäisyys), Voyager 1
  (NASA: yhden valopäivän etäisyys 18.11.2026, ks. lähteet).
- **Suureet**: etäisyys $s$, yhdensuuntainen viive $t$, vastauksen viive $2t$, "viestejä tunnissa". **Oppilas säätää** kohteen ja Marsin
  etäisyyden (lähin-kaukaisin), **tutkii** valopulssin etenemistä ajan skaalauksella (×1, ×60, ×3600), **päättelee**: miksi Mars-keskustelu ei
  ole puhelu, mitä ensimmäisen viestin pitää sisältää (3 viestin rajoitus), miten viive vaikuttaa tiimityöhön (lesson 4 aikaero on eri ilmiö kuin
  signaaliviive, ja sim erottaa nämä).
- **Lessonit**: L4 aikaero- ja viestintäosa (`time-gap.svg`), L3 geostationaarinen satelliitti ($\approx 0{,}24\,\text{s}$ ylös–alas), L8–9
  toistomittaukset eivät tarvitse sitä. **Uudelleenkäyttö**: sama kuin edellä; kuva `time-gap.svg` tyylimallina.
- **Rajaus**: ei Doppleria, ei kaistanleveyttä. Etäisyydet "esimerkkiarvoja" mockupissa; toteutuksessa NASA-sivun arvo ja tarkistuspäivä.

### 3. Power Budget (lesson 10)
- **Fysiikka**: $P=UI$, $E=Pt$; akun energia $E$ (Wh), järjestelmien tehot; jäljellä oleva aika. **Suureet**: kokonaisteho, jäljellä oleva
  energia, kestoaika. **Oppilas** kytkee järjestelmiä päälle/pois (lessonin esimerkkialuksen taulukko, kuvitteelliset luvut), **tutkii** mitä
  säästyy, **päättelee** priorisoinnin ("mitkä pitää sulkea ensin"). Tuki lessonin `budget-table`/`budget-record`-tehtävälle.
- **Huomio**: Apollo 13:n todellisia lukuja ei lisätä ilman NASA-sivun lähderiviä; lessonin esimerkki on kuvitteellinen ja pysyy sellaisena.
- Uudelleenkäyttö: kytkinrivi, energiapalkki, aika-akseli; vähän grafiikkaa, joten helppo.

### 4. Spin Habitat (lesson 2)
- **Fysiikka**: pyörivän renkaan "paino" $a_n=\omega^2 r$; keinopaino $g_\text{eff}=a_n/g$. **Säätö**: säde ja kierrosnopeus (rpm).
  **Päättely**: miksi pieni säde tuntuu pahalta (pää/jalat); nopeus ja $g$ eri säteillä. Liittyy `weight` ja `fig-weight`.
- **Huomio**: vaatii ympyräliikkeen ($a_n$), jonka oppilas kohtaa vasta L3:ssa; ehdotus: kuuluu L3:n "Go further" -osaan tai L2:n valinnaiseen.
  Fysiologiset rajat ("rpm" turvallinen) vain lähteellä; muuten jätetään pois.

### 5. Rocket & ΔV
- Hyödyllinen "Go further" L3:een tai L16:n pitchiin, mutta $\ln$ ja massasuhde ylittävät lessonien tason (16–19-v ilman FY:n pitkää
  matikkaa); mallinnus liikemäärän säilymisenä ilman integraalia on mahdollinen (askelsimulaatio). Ei suositella ennen 1–3, ellei opettaja halua.

### Harkittu mutta ei ehdoteta
- **Ääni vs. tyhjiö**: ei lessonia, jossa ääni on keskiössä; heikko yhteys. Kuuluisi FY1-aaltoihin, ei TSC:hen.
- **Lämpötasapaino avaruudessa (säteily)**: laajentaisi `thermal-insulation`ia (jo `moon`-ympäristö); jaettu malli ja korkeampi tutkintotaso; voi tulla
  myöhemmin yhtenä tilana, kun nykyinen sim on käytössä.
- **Laukaisuikkuna / Hohmann**: vaatii ellipsiratoja; seuraa Orbit Labia vasta, jos se käy hyvin.

### Suositusjärjestys
1. Aikajana (c) — suoraan opettajan pyyntö, vain kurssin omat tiedostot. 2. Orbit Lab (L3). 3. Signal Delay (L4). 4. Power Budget (L10). 5. Spin Habitat.
Jokainen eri lessoni: voidaan tehdä rinnan (sääntö 3: sama kurssi peräkkäin, joten käytännössä jonossa yksi kerrallaan).

## (c) Laajennettu ja animoitu aikajana ("Timeline 2")

**Tavoite**: 24–28 virstanpylvästä 1957–2026, joista kaksi kolmasosaa robotteja/teknologiaa ja ihmisiä; ESA, Neuvostoliitto/Venäjä, Kiina/Intia
mukana lähdetyllä tavalla; yrityksiä (Falcon 9 -laskeutuminen, Crew Dragon Demo-2). **Ei** henkilökuvia (ei muotokuvia), ei logoja; nimet vain tekstissä
tarvittaessa ("ensimmäinen ihminen avaruudessa" riittää).

### Tapahtumat (ehdotus 26; päivämäärät vahvistetaan sivutason NASA/ESA-lähteistä, ks. "Lähteet ja tarkistus")
1957 Sputnik 1 · 1961 Vostok 1 (ensimmäinen ihminen avaruudessa) · 1965 ensimmäinen avaruuskävely · 1966 Luna 9 (pehmeä laskeutuminen Kuuhun) ·
1968 Apollo 8 (Kuun kiertäminen) · 1969 Apollo 11 · 1970 Apollo 13 (yhteys lessoniin 10) · 1971 Salyut 1 (ensimmäinen asema) · 1972 Apollo 17 ·
1977 Voyager 1 laukaisu · 1981 STS-1 (ensimmäinen Space Shuttle) · 1990 Hubble · 1997 Sojourner/Mars Pathfinder · 1998 ISS:n ensimmäinen moduuli ·
2000 asuttu ISS jatkuvasti · 2004 Spirit ja Opportunity · 2005 Huygens Titanilla (ESA) · 2012 Curiosity · 2012 Voyager 1 tähtienväliseen avaruuteen ·
2014 Rosetta/Philae (ESA) · 2015 New Horizons ja Pluto · 2015 Falcon 9:n ensimmäinen vaihe laskeutuu (yritys) · 2020 Crew Dragon Demo-2 (yritys) ·
2021 Perseverance ja Ingenuity · 2021–2022 James Webb · 2022 Artemis I · 2023 Chandrayaan-3 (Intia, lähde NASA/ESA jos löytyy, muuten jätetään pois) ·
2026 Artemis II (NASA: 1.–10.4.2026) · 2026 Voyager 1 yhden valopäivän etäisyydellä (NASAn tiedote 19.11.2026).

### Käyttäytyminen
- **Aika-akseli ja skrollauksen mukana etenevä animaatio**: pystysuuntainen aikajana; skrollattaessa kohdistin (vuosi, suuri luku) siirtyy ja
  tapahtumat "saapuvat" (kortti häivyy ja liukuu 12 px) – CSS `animation-timeline` ei tueta kaikkialla, joten IntersectionObserver +
  `requestAnimationFrame`; ei ulkopuolisia kirjastoja (vanilla JS, p5 ei tarvita; kuten nykyinen sim).
- **Kellotila ("Play")**: aika juoksee 1957 → 2026 (oletus ≈ 40 s; hidas ≈ 80 s, nopea ≈ 20 s), vuosinumero juoksee, kortit avautuvat kunkin vuoden
  kohdalla, tauko/jatka/alusta, "Seuraava/edellinen tapahtuma". Kello ei estä lukemista: tauko pysäyttää; klikattu kortti pysäyttää kellon.
- **Suodatus teemoittain** (viisi, painikkeet `aria-pressed`): Kuu · Robotit ja luotaimet · Asemat · Teleskoopit · Yritykset; tapahtuma voi kuulua
  kahteen. Toimii ilman kelloa; väri ei yksin (teksti + kuvio).
- **Konteksti**: kapea yleiskuvapalkki (kaikki tapahtumat pisteinä, nykyinen vuosi merkittynä), "Era" (Kuukilpa · Asemat ja sukkula · Robotit ja
  yritykset), laskuri "12 / 26 tapahtumaa". Lisäanimaatiot ("etäisyysennätys"-palkit: kauimpana ihmiset / luotain) vain jos aikaa; ne vaativat
  tarkistetun etäisyysluvun jokaiselle riville.
- **Kortti** (napautus tai Enter): kuva (valokuva tai piirros) + 2–3 lausetta + lähderivi ("kuva: NASA/JPL, pvm; teksti: NASA, sivu, tarkistettu pvm") +
  lisenssi. Nykyinen 7 tapahtumaa säilyvät sellaisinaan (aineisto ja alt-tekstit siirtyvät `events.json`iin tai lang-tiedostoon).
- **Saavutettavuus**: kaikki tieto luettavissa listana ilman JS:ää (progressiivinen parannus, kuten nykyinen); painikkeet ≥ 44 px (≥ 24 px
  sääntö); `prefers-reduced-motion`: ei liukumista eikä automaattista kelloa, "Play" muuttuu "Step"-painikkeeksi, palkit hyppäävät;
  näppäimistö: Tab, Enter/Space avaa, ←/→ edellinen/seuraava tapahtuma, Home/End, Esc sulkee, Space kellolle kun fokus kellopainikkeessa;
  `aria-live` vain "N/26 tapahtumaa" (polite, ei sekunnin välein); fokus ei hyppää kellon aikana. 360 px: yksi sarake, kortit täysleveät,
  sticky-ylärivi (vuosi + Play); 1280 px: sivupalkki (suodattimet) + aikajana. Tarkistus `check_layout.py` 360/390/768/1280 ja reduced-motion-testi.
- **Ei oppilastietojen keräystä**: ei tallennusta, ei analytiikkaa, ei verkkopyyntöjä muille domaineille (kuvat omalla sivustolla).

### Kuvat ja lisenssit
- Piirretyt SVG:t (omat), jotka ovat yksinkertaisia ja läpinäkyvällä taustalla (opettajan 2026-12-12 päätös: kuvat pieniä). Valokuvat vain kun
  sivutason lähde ja lisenssi on tarkistettu: **NASA**: "NASA content ... generally are not subject to copyright in the United States"; NASAa ei saa
  esittää tukijana, NASA-tunnus ja logo eivät ole vapaita; lähde mainittava (NASA Media Usage Guidelines, tarkistettu 2026-12-12, `nasa.gov/nasa-brand-center/images-and-media/`).
  **ESA**: kuvien lisenssi ja poikkeukset luetaan ESA:n omalta sivulta ennen käyttöä (tarkistusta ei ole vielä tehty, ks. alla); kuva ilman
  vahvistettua lisenssiä jätetään pois. Ei henkilökuvia, ei logoja (emme kuvaa tehtävämerkkejä).
- Laskelma: 26 tapahtumaa × kortti: ≈ 8 piirrettyä SVG:tä + 6–8 valokuvaa (nykyiset 3 + uudet); kuvan koko ≤ 640 px leveä, webp ≤ 60 kt;
  yhteensä ≈ 1 Mt.
- Työmäärä: **3 PR** (1: sisältö `events.json` + tarkistetut lähteet + kuvat, 2: UI ja suodatus + no-JS, 3: kello, reduced motion,
  testit ja kolme katselmointia), ≈ 4–5 pv. Vain `assets/sims/transatlantic/space-timeline/` ja lesson 1 -JSON (kurssin omat); ei jaettuja tarpeita
  (`test_sim_text.py` NO_CANVAS-listalla nykyinen sim on jo; uusi tapahtumatiedosto `events.json` vaatii ehkä rivin hakemiston testissä — **erikseen ilmoitettava jaettu tarve, jos CI vaatii**).

## (d) Mockupit
Kolme kiinnostavinta ideaa, kullekin kaksi leveyttä:
- A Aikajana: `mockup/timeline-360.png`, `mockup/timeline-1280.png`
- B Orbit Lab: `mockup/orbit-360.png`, `mockup/orbit-1280.png`
- C Signal Delay: `mockup/delay-360.png`, `mockup/delay-1280.png`
(`mockup/*.html` + `mock.css` ovat lähteet; avattavissa selaimessa; ei ulkoisia resursseja, ei kirjastoja.)

## Lähteet ja tarkistus (sivutason; tarkistettu 2026-12-12)
**Luettu ja vahvistettu** (sivun otsikko, URL; pvm sellaisena kuin sivu sen antaa):
- Apollo 8: laukaisu 21.12.1968, laskeutuminen mereen 27.12.1968, "first humans to orbit the Moon"; NASA, "Apollo 8", `https://www.nasa.gov/mission/apollo-8/`.
- Apollo 11: laskeutuminen 20.7.1969 (otsikossa ja kuvatekstissä; laukaisu 16.7., mereen 24.7.); NASA, "Apollo 11", `https://www.nasa.gov/mission/apollo-11/`.
- Apollo 13: laukaisu 11.4.1970, mereen 17.4.1970; NASA, "Apollo 13", `https://www.nasa.gov/mission/apollo-13/`.
- Apollo 17: laukaisu 7.12.1972, mereen 19.12.1972, "last lunar landing mission"; laskeutumispäivää sivulla ei ole; NASA, "Apollo 17", `https://www.nasa.gov/mission/apollo-17/`.
- Voyager 1: laukaisu 5.9.1977, tähtienvälinen avaruus elokuussa 2012 (25.8.2012 heliopaussi); NASA Science, "Voyager 1: The Farthest Spacecraft", `https://science.nasa.gov/mission/voyager/voyager-1/`.
- Voyager 1 yhden valopäivän etäisyydellä 18.11.2026 (tiedote 19.11.2026, RELEASE26-098; ≈ 25,9 mrd km; Maa–Kuu-valoaika ≈ 1,3 s); NASA, "NASA's Voyager 1 Makes History Reaching One Light-Day From Earth", `https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/`.
- STS-1: laukaisu 12.4.1981; NASA, "STS-1", `https://www.nasa.gov/mission/sts-1/`.
- Hubble: laukaisu 24.4.1990, `https://science.nasa.gov/mission/hubble/`; Webb: laukaisu 25.12.2021 ja ensimmäiset kuvat heinäkuussa 2022 (päivää ei vahvistettu), `https://science.nasa.gov/mission/webb/`, `.../webbs-first-images/`.
- Mars: Pathfinder laskeutui 4.7.1997 (`science.nasa.gov/mission/mars-pathfinder/`); Spirit **3.1.2004** ja Opportunity **24.1.2004** NASAn sivun mukaan, eli eri kuin yleinen UTC-päivä 4.1. ja 25.1. (päivämäärä riippuu aikavyöhykkeestä; käytetään sivun päivää ja merkitään "Yhdysvaltain aika"; `.../mars-exploration-rovers-spirit-and-opportunity/`); Curiosity 6.8.2012 (`.../msl-curiosity/`); Perseverance 18.2.2021 (`.../mars-2020-perseverance/`); Ingenuity ensimmäinen lento 19.4.2021 (`.../ingenuity-mars-helicopter/`).
- New Horizons: Pluto 14.7.2015, `https://science.nasa.gov/mission/new-horizons/`.
- Artemis I: laukaisu 16.11.2022, mereen 11.12.2022, `https://www.nasa.gov/mission/artemis-i/`. Artemis II: laukaisu 1.4.2026, mereen 10.4.2026, neljä hengen miehistö, `https://www.nasa.gov/mission/artemis-ii/` (sivu päivitetty 6.10.2026).
- ISS: jatkuva asuminen "since November 2000", 25 vuotta 2.11.2025; nopeus "five miles per second" (≈ 8 km/s), kierros "about every 90 minutes"; NASA, "International Space Station" ja "Facts and Figures", `https://www.nasa.gov/international-space-station/` ja `.../space-station-facts-and-figures/`. Zarya: sivulla vain "marraskuu 1998" (20 v marraskuussa 2018); päivä ei vahvistettu.
- Etäisyydet: Maa–Kuu 384 400 km (`https://science.nasa.gov/moon/facts/`); Maa–Aurinko ≈ 150 milj. km (`https://science.nasa.gov/sun/facts/`); Aurinko–Mars valo ≈ 13 min (`https://science.nasa.gov/mars/facts/`); geostationaarinen 35 786 km, ESA "Types of orbits", `https://www.esa.int/Enabling_Support/Space_Transportation/Types_of_orbits`.
- NASA-kuvien käyttö (päivitetty 27.10.2026): `https://www.nasa.gov/nasa-brand-center/images-and-media/`: sisältö yleensä ei tekijänoikeuden alaista Yhdysvalloissa, NASA mainittava lähteenä, NASA-tunnus ja logo eivät ole vapaita, koulut saavat käyttää ohjeiden mukaan.

**Ei vielä vahvistettu** (sivutason lähde puuttuu; toteutuksen ensimmäinen PR hakee ne, tapahtuma jätetään pois ellei lähdettä löydy): Sputnik 1, Vostok 1, ensimmäinen avaruuskävely, Luna 9, Salyut 1, Huygens, Rosetta/Philae, Crew Dragon Demo-2, Falcon 9 -laskeutuminen, Chandrayaan-3 (NASAn tai ESA:n sivua ei löytynyt), Webbin ensimmäisten kuvien päivä, ISS:n korkeus, Maa–Mars-etäisyyden vaihteluväli ja valoaika, Auringon valoaika, ESA:n kuvalisenssi (ESA:n ehtosivu ei nimeä kuvalisenssiä; kuvalisenssisivu puuttuu → ESA-kuvia ei käytetä ennen kuin lisenssi on luettu). Listan tapahtumat ovat siis ehdotus, eivät vielä väitteitä. Mockupin Marsin "12 min" ja "215 milj. km" ovat selvästi merkittyjä esimerkkejä.

## Riskit ja avoimet kysymykset opettajalle
1. Haluatko aikajanan ensin (suositus) vai Orbit Labin ensin?
2. Sallitaanko ESA-, Intia- ja Kiina-tapahtumat (lähteet NASA/ESA-sivut) vai pelkkä NASA/ESA-tarina?
3. Aikajanan kello: oletusnopeus ≈ 40 s koko jana; sopiiko, vai pitäisi olla ainoastaan skrollauspohjainen?
4. Orbit Lab: sallitaanko "Newtonin tykki" -tila (lähtönopeus, pako)? 
5. Onko Spin Habitat L2:n valinnainen vai L3:n Go further?
6. Kuvat: sallitaanko ensimmäisessä PR:ssä uudet NASA-valokuvat (lähderivi per kuva), vai vain piirretyt?
