# Simulaatioiden kehityskierros FY1–FY8: suunnitelma

2026-12-05. Pelkkä suunnitelma: mitään ei ole toteutettu, yhtään tekstiä ei ole lisätty sivustoon eikä työjonoa muutettu.
Päätökset: opettaja 2026-12-05, B 280 ja sen täsmennys "ei analyysityökalua" (luku 6). Selaimeen ei tehdä analyysikomponenttia.
Lähde: opettajan toimeksianto `2026-12-05-simulaatioiden-kehityskierros-toimeksianto.md`. Liite:
`2026-12-05-sim-kehityskierros-inventaario.md` (jokainen ehdotus luokiteltuna, P0-virheet, uudet tekstit).
Jatkaa, ei toista: `2026-11-14-simulaatioiden-kayttoliittyma.md` (työjono 10), `2026-12-05-sim-auditointi-toteutus-suunnitelma.md`
(PR #1126, B 278, työjono 53.1–53.8) ja `2026-12-05-mittausdatan-vienti-suunnitelma.md` (B 245–277).
Tarkistus: staattinen koodikatselmointi (86 `sim.js`, `inquiry.json`, `lang/fi.json`, testit), haara = `main` 4166deac.
Selaimessa ei ole ajettu mitään eikä opiskelijoilla testattu mitään; "epävarma"-löydökset vaativat ajon.

## 1. Inventaarion tulos

207 ehdotusriviä (liite, luku 4): **ALREADY 39 · HIGH 16 · MEDIUM 63 · LOW 60 · NOT-REC 29**, lisäksi **11 P0-virhettä**.
NOT-REC-riveistä 16 on opettajan päätös (ei analyysityökalua selaimeen); niiden analyysi tehdään GA Prossa.

**Toimeksiannon oletus ja koodi eroavat näissä P1-kohdissa** (tarkistettu koodista, rivit liitteessä):

| P1 | Toimeksianto olettaa | Koodissa on | Jäljelle jäävä työ |
|---|---|---|---|
| 1 fy5-12 | havaintopiste, matkaero, suhde, summa ja solmuviivat puuttuvat | kaikki on jo: P liikkuu liu'ulla suoralla y = 8 cm; s₁, s₂, Δs, Δs/λ, A_P, y₁/y₂/summa ajan funktiona, solmuviivat | vain vapaa 2D-piste (raahaus + näppäimet) ja vaihe-ero |
| 2 fy7-5 | jännite lasketaan vuon muutosnopeudesta, kohina ongelma | jännite on analyyttinen paloittain vakio; ajo vain vakionopeudella, ei raahausta | uusi tila "liikuta itse"; kohina syntyy vasta siinä |
| 3 fy6-2 | yleismittari, alueet ja väärät kytkennät puuttuvat | yleismittari, neljä aluetta, sisäresistanssit, jännitemittari sarjassa, virtamittari rinnan, sulake ja OL on mallinnettu | vain johtojen raahaus, napaisuus ja "ei kytketty" |
| 4 fy8-1 | FY14:n toteutus siirrettävissä | FY14:ssä on jarrutusjännite ja virtamittari mutta ei E_k,max(f)-kuvaajaa; koodi ei ole jaettua, avain `I` tarkoittaa eri asiaa (FY8: intensiteetti, FY14: virta); Na:n irrotustyö eri (BUG 4) | malli kopioidaan (6 riviä + piiri), uusi asettelu; h kulmakertoimesta GA Prossa |
| 5 fy3-8 | mikromalli puutteellinen | pitää: hilan väli asetetaan suoraan kaavasta, amplitudi erikseen; potentiaalia ei ole (malli sanoo "näyttää että, ei miksi") | uusi laskettu kahden hiukkasen malli |
| 6 fy3-3 | "pelkkä keskinopeus" | pitää ja enemmän: kaikilla 80 hiukkasella on täsmälleen sama vauhti; fy3-10 arpoo jo Maxwell-jakauman | jakauma + histogrammi fy3-3:een |
| 7 fy7-13 | intensiteetti puuttuu | pitää: vain maksimien paikat, kirkkaus on havainnollistus | uusi tila (rakojen määrä ja leveys, I(x)) |
| 8 fy4-5 | kuvio valmiina | pitää: piirtyy automaattisesti, mitään ei raahata | rakennustila ja tarkistus |
| 9 fy7-8 | muuntajasimulaatio on | simulaatio on siirtolinjan häviömalli; muuntaja on kuvake | uusi malli samaan simulaatioon |
| 10 fy1-4 | sovitus puutteellinen | käsin asetettava suora, laskettu paras suora, poikkeamat janoina; ei origosovitusta, jäännöskuvaajaa eikä omaa aineistoa | ei tehdä selaimeen (luku 2); pienet lisät simulaatioon luku 7, kohta 1 |

**Yleishavainto:** 14 ehdotusta ("a(F) ja a(1/m)", "jousivakio kulmakertoimesta", "R kuvaajasta", "sin-kuvaaja", "Malus-kuvaaja",
"Planckin vakio", "logaritminen kuvaaja", "F(1/r²)", "ekstrapolointi", oma aineisto) ovat sama asia: kuvaaja ja suora kokeen
taulukosta. Opettajan päätöksellä niitä ei tehdä selaimeen; ne toteutuvat GA Prossa, kun kokeen taulukon vienti (mittausdatan
vienti, B 245–277) on käytössä kyseisessä kokeessa. Yksikään niistä ei vaadi `sim.js`-muutosta.

**P0-virheet** (liite, taulukko 1): varmat (1) fy7-1:n kompassin raahaus ohittaa kokeen lukitun muuttujan, (2) neljän simulaation
painikkeet eivät toimi näppäimistöllä (fy2-2, fy3-2, fy3-6, fy3-14), (8) fy4-5 katkaisee nopeuden hiljaa; todennäköiset (3) fy5-10:n
amplitudilukema riippuu ruutunopeudesta, (4) Na:n irrotustyö eri FY8:ssa ja FY14:ssä, (9) fy1-2 estää sivun vierityksen rullalla;
epävarmat (5–7, 10, 11) vaativat ajon tai tiedetarkastajan.

## 2. Yhteinen analyysikomponentti: ei toteuteta

**Päätös (opettaja 2026-12-05, B 280:n täsmennys, sanatarkasti koordinaattorin välittämänä: "Ei aksluysityökaluA"):** selaimeen ei
tehdä analyysityökalua. B 249 (12) "selaimessa toimivaa analyysityökalua ei vielä" pysyy voimassa, ja GA Pro on ainoa
analyysityökalu (vientipainike, B 276–277). Tämän suunnitelman aiempi suositus (yksi moduuli `templates/analyysi.js`, painike
kokeen taulukolla ja `analyse`-aktiviteetti, oma aineisto, kuvaajan kopiointi kuvana) **ei toteudu**; sen kuvaus on tämän PR:n
ensimmäisessä commitissa (b1d493ed), jos asiaan palataan.

**Mitä tämä tarkoittaa**
- Ei tehdä: analyysimoduuli, `analyse`-aktiviteetti, oman aineiston tuonti, kuvaajan kopiointi kuvana, analyysi kaikkiin kokeisiin,
  FY9:n yhteinen kuvaajatyökalu. Liitteen tekstit T1–T9 on poistettu.
- Kuvaaja, linearisointi, sovitus, jäännökset ja epävarmuudet tehdään GA Prossa viedystä CSV:stä. Vienti näkyy vain kokeessa, jolla
  on `export` (`2026-12-05-mittausdatan-vienti-suunnitelma.md` 5.1), joten 14 GA-rivin ehdotukset toteutuvat sitä mukaa kuin vienti
  laajenee pilotista (fy3-4) muihin kokeisiin. Se on mittausdatan viennin oma päätös, ei tämän suunnitelman työtä (luku 7, kohta 3).
- Simulaatioiden nykyiset omat kuvaajat ja sovitukset (fy1-4 paras suora, fy4-4 a sovituksesta, fy6-8 E ja R_s, pistekuvaajat
  fy5-5, fy5-8, fy6-3) säilyvät; niitä ei laajenneta yhteiseksi työkaluksi.
- **FY1.4:** simulaatio säilyy sellaisenaan. Jäännöskuvaaja ja origon kautta kulkeva paras suora voitaisiin lisätä simulaation
  omina pieninä osina (S–M, vain fy1-4:n `sim.js`); oman aineiston tuontia ei tehdä. Odottaa opettajan päätöstä (luku 7, kohta 1).

## 3. Muut jaetut osat ja P1-ratkaisut

**3.1 Jaettu raahausapu (teema A).** `sim-embed.js`: `flSimDrag(canvas, {hit, toParams, params})`. Osoitintapahtumat (hiiri ja
kosketus, `touch-action` vain tartuttaessa kuten fy7-1), nuolinäppäimet kohdistetulle kahvalle (askel = liu'un askel), kirjoittaa
aina sovittimen liukuun ja laukaisee `input`in (liuku on totuus: toistettavuus, saavutettavuus, kokeet ja testit ennallaan) ja
**ohittaa lukitun parametrin** (korjaa BUG 1). Kahvan osuma-alue vähintään 40 px. Käyttöön vain alla nimetyissä luvuissa.

**3.2 P1-luvut** (jokainen: `sim.js` = luokka `simulation`, täydet tiede- ja pedagogiikkakatselmoinnit kolmella kielellä, kuva
opettajan hyväksyttäväksi; nykyiset kokeet ja `simState`-avaimet säilyvät, ellei toisin lue)

| Luku | Ratkaisu | Työ | Riski |
|---|---|---|---|
| fy5-12 | uusi parametri `y` (liuku 2–10 cm, oletus 8) + P:n raahaus (3.1); vaihe-ero Δφ (0…1 jaksoa, askel ⅛); solmuviivat seuraavat vaihe-eroa; kokeisiin `y` vakioksi | 1 pv | k |
| fy7-5 | valinta *ajo / liikuta itse*; käsin liikutettaessa Φ lasketaan paikasta analyyttisesti ja e = −N·B·l·v, missä v on osoittimen nopeus 0,15 s:n alipäästösuodatuksella (ei erotusta vuosta: ei kohinaa); kuvaajat vierivät; käsitilan arvoja ei kirjata taulukkoon (ei toistettavia) | 1,5 pv | k |
| fy6-2 | punainen ja musta mittapää raahataan piirin solmuihin (napsahtaa); tunnistettu kytkentä päivittää nykyisen `kytkenta`-valinnan, muu = "ei kytketty"; väärin päin = negatiivinen lukema; valinta säilyy rinnalla | 2 pv | s (pienet kohteet 360 px:llä) |
| fy8-1 | jarrutusjännite U, virtamittari ja U_s FY14:n mallista (tasainen energiajakauma, kerrotaan mallissa); virralle uusi avain; irrotustyöt MAFY:sta (BUG 4); uusi koe λ → f, U_s taulukkoon; h kulmakertoimesta GA Prossa (vienti) tai käsin; ei E_k,max(f)-kuvaajaa simulaatioon (luku 7, kohta 2) | 2 pv | k (kapea asettelu) |
| fy3-3 | vauhdit 2D-Maxwell-jakaumasta (fy3-10:n tapa), histogrammi ja keskivauhdin merkki; paineen mittaus ennallaan; "2D vs. 3D" vain *Mallin oletuksiin* | 1 pv | k (testit, paineen heilunta) |
| fy3-8 | hilan tilalle tai rinnalle kahden hiukkasen sidos: epäsymmetrinen E_p(r), energiataso lämpötilasta, kääntöpisteet ja ajallinen keskietäisyys lasketaan numeerisesti; kvalitatiivinen, ei kaavaa; (T, Δl)-kuvaaja ennallaan | 2 pv | k (laajuus: päätös 6) |
| fy7-13 | valinta *hila / kaksi rakoa / yksi rako*, raon leveys b; I(x) = monirakointerferenssi × yhden raon verhokäyrä varjostimen viereen; hilatila ja kolme koetta ennallaan | 2 pv | k (mittakaava vaihtuu tilan mukana) |
| fy4-5 | valinta *valmis kuvio / rakenna itse*: voimat paletista (myös harhavoima), suunta ja pituus kahvoista (3.1, 15°:n askel); *Tarkista* vertaa malliin (voimat, suunnat ±10°, suuruusjärjestys) ja antaa palautteen jaetuilla `fbd_*`-kriteereillä | 3 pv | s |
| fy7-8 | valinta *muuntaja / siirtolinja*: ideaalimuuntaja (N₁, N₂, U₁, kuorma R → U₂, I₂, I₁, P), sydän ja vuo havainnollistuksena (kerrotaan); siirtolinja ennallaan | 2 pv | k |

**3.3 Ei tehdä (NOT-REC, suunnittelijan arvio, 13 riviä; lisäksi luvun 2 päätös):** yleinen perus-/tutkimustilakytkin (opettaja 14.11: ei uutta yleiskomponenttia; tutkimustila =
valinnaiset kokeet), vapaa piirieditori (fy6-4, fy6-5), muokattava rata (fy4-8), piirtotyökalu (fy4-12),
3D-näkymät (fy7-2, fy8-5, fy3-3), taivutettu kuitu, uudet simulaatiot fy2-6, fy2-7, fy3-16 ja fy6-15. Perustelut liitteessä.

## 4. PR-jako

Jaetut yksin ja ensin (root `CLAUDE.md` sääntö 3), kurssit rinnakkain, yhden kurssin työt peräkkäin, enintään viisi tekijää (B 196).
53.1–53.8 (B 278) on jo päätetty ja kulkee ensin; tämä suunnitelma lisää siihen vain P0-korjaukset.

| # | Sisältö | Tiedostot | Malli | Työ | Edellyttää |
|---|---|---|---|---|---|
| K0 | **P0-korjaukset 53-kurssi-PR:ien mukana** (samat katselmoinnit): FY7 → 53.5 (BUG 1 välikorjaus, 5, 6); FY5 → 53.4 (3, 10); FY2, FY1, FY3 → 53.7 (2, 7, 9, 11); FY4 oma pieni PR (8); BUG 4 → K5 | `sim.js`, testit | Sonnet | + ¼ pv / PR | 53.1 |
| K1 | **Jaettu, yksin:** raahausapu `flSimDrag`, testi (lukitus, näppäimet, kosketus); pilotti fy7-1 | `sim-embed.js`, `test_sims.py`, fy7-1 | Fable | 1 pv | 53.1, 53.2, 53.5 |
| K2 | FY5: fy5-12 | FY5 | Sonnet | 1 pv | K1, 53.4 |
| K3 | FY6: fy6-2 | FY6 | Sonnet | 2 pv | K1, 53.3 |
| K4 | FY4: fy4-5 (P1:n viimeisenä) | FY4 | Sonnet | 3 pv | K1, K2, K0 (FY4) |
| K5 | FY8: fy8-1 | FY8 | Sonnet | 2 pv | 53.6 |
| K6 | FY3: fy3-3, sitten K7 fy3-8 (kaksi PR:ää peräkkäin) | FY3 | Sonnet | 1 + 2 pv | 53.7 (FY3) |
| K8 | FY7: fy7-13, sitten K9 fy7-8, sitten K10 fy7-5 (peräkkäin) | FY7 | Sonnet | 2 + 2 + 1,5 pv | 53.5; K10: K1 |
| K11 | Viennin jatko: `export` kokeisiin fy8-1 (uusi koe), fy5-8, fy6-3, fy7-10, fy8-6 (luku 7, kohta 3) | vain `inquiry.json`, kurssi kerrallaan | Sonnet | ¼ pv / kurssi | viennin PR 1 ja pilotti fy3-4 hyväksytty |

Kurssi-PR:t, jotka eivät tarvitse K1:tä (K5, K6, K7, K8, K9), voivat alkaa heti oman 53-kurssi-PR:nsä jälkeen K1:n rinnalla.
**Arvio:** 53.1–53.8 + K0 noin 3 työpäivää (ennallaan); K1 1 työpäivä; kurssityöt rinnakkain, pisin ketju FY7 (5,5 pv). Yhteensä
noin **6–7 työpäivää** 53:n jälkeen ilman hyväksyntöjen odotusta; tekijätyötä noin 17,5 päivää (aiemmin 22: analyysin 4 päivää ja
pilotit jäävät pois). Mallit: K1 Fable (B 271), muut Sonnet, katselmoijat `lesson.md`:n reitityksen mukaan. P2 (MEDIUM, 63 riviä)
ja P3: ei työtä ennen kuin P1 on ollut opiskelijoilla (sama linja kuin B 278 kohta 4).

**Yhteys työjonoon.** 53 (53.1–53.8): edeltää tätä; K0 liitetään sen PR:iin. 10 (käyttöliittymä): teema D jatkuu sen "kurssi
kerrallaan" -päätöksellä, ei uutta hanketta. Mittausdatan vienti (B 245–277): ainoa analyysireitti; tämä suunnitelma ei muuta sitä (luku 7, kohta 3). 50 (itsearviointi rastein) ja 51 (sticky-palkki, suuruusluokkatehtävät): ei yhteisiä osia; K1 muuttaa vain `sim-embed.js`:ää, jota myös 53.1 ja 53.2 muuttavat, joten ne
kulkevat peräkkäin. K0–K11 kirjataan omaksi kohdakseen 58 (58.0–58.11; liite C).

## 5. Riskit

1. **Katselmointikuorma.** Yhdeksän P1-lukua × kolme kieltä × täydet katselmoinnit; kolmen kierroksen raja on ehdoton. Torjunta: yksi luku per PR, kuva opettajalle ennen katselmointeja.
2. **Kosketusraahaus puhelimella** (fy6-2, fy4-5): pienet kohteet, vieritys ja raahaus kilpailevat. Torjunta: liuku tai valinta säilyy aina rinnalla; 53.2:n mittari M1–M3 ajetaan näille; fy6-2 ja fy4-5 tehdään vasta, kun K1 on todettu toimivaksi fy7-1:ssä ja fy5-12:ssa.
3. **Kuvan korkeus kasvaa** (fy8-1:n piiri, fy7-13:n I(x), fy3-3:n histogrammi) ja rikkoo 45 %:n tarttumisrajan. Torjunta: toissijainen paneeli puhelimella 53.2:n vaihtopainikkeen taakse.
4. **Ilman selainanalyysia linearisointi jää luvun ulkopuolelle** (GA Pro; puhelimella CSV:n avaus epävarma, vientisuunnitelma 3). Torjunta: viennin laajentaminen kokeisiin, joissa on kulmakerroin määritettävänä (luku 7, kohta 3).
5. **Jaettujen PR:ien järjestys:** 53.1, 53.2 ja K1 muuttavat `sim-embed.js`:ää. Torjunta: yksi kerrallaan, tämä järjestys.
6. **Laajuus:** fy3-8:n potentiaali ja fy7-13:n verhokäyrä ylittävät LOPS:n kaavat. Torjunta: vain kvalitatiivisina, ei uusia kaavoja teoriaan; tiedetarkastaja ja opettaja (päätös 6).
7. **Epävarmat P0-löydökset** (5–7, 10, 11) voivat osoittautua aiheettomiksi; tekijä toistaa ne selaimessa ennen korjausta ja kirjaa tuloksen PR:ään.

## 6. Päätökset (opettaja 2026-12-05, B 280 ja täsmennys)

Opettaja vastasi koordinaattorin chatissa 5.12.2026 suunnitelman 13 kysymykseen "ok kaikki" ja täsmensi sitten kohtaa 1
sanatarkasti: "Ei aksluysityökaluA" (molemmat koordinaattorin välittämiä). Kirjaus B 280 tulee koordinaattorilta
`docs/hyvaksynnat.md`:hen, ja toteutus alkaa vasta, kun se on `main`issa (root `CLAUDE.md` sääntö 5). **Tekstit T10–T19 (liite B)
eivät ole hyväksyttyjä:** kunkin PR:n lopulliset tekstit tuodaan hyväksyttäviksi PR kerrallaan. Työjonolohko: liite C.

| # | Asia | Päätös |
|---|---|---|
| 1 | Analyysi selaimessa | **Ei.** B 249 (12) pysyy; GA Pro on ainoa analyysityökalu. |
| 2–5 | Komponentin muoto, kuvaajan luvut, oma aineisto, epävarmuudet | raukeavat kohdan 1 myötä |
| 6 | fy3-8 | laskettu epäsymmetrinen potentiaali kvalitatiivisena |
| 7 | Perus- ja tutkimustila | ei yleistä kytkintä; tilavalinta vain P1-simulaatioissa, joissa malli vaihtuu |
| 8 | fy4-5 | pilotti vain fy4-5:ssä, P1:n viimeisenä |
| 9 | fy7-8 | muuntajanäkymä samaan simulaatioon, siirtolinja säilyy |
| 10 | P0-korjaukset | 53-kurssi-PR:ien mukana (K0) |
| 11 | P2 ja P3 | ei ennen P1:n opiskelijakokeilua; uusista ehdokkaina vain fy1-7 ja fy4-16 |
| 12 | Järjestys ja mallit | luvun 4 taulukko (riippuvuuksien mukaan); K1 Fable, muut Sonnet; analyysia koskeva osa raukeaa |
| 13 | Uudet tekstit | tuodaan hyväksyttäviksi PR kerrallaan |

## 7. Jatkokysymykset: ratkaistu (opettaja 2026-12-05, B 280: "Suositusten mukaisesti", koordinaattorin välittämä)

1. **fy1-4:** simulaatio säilyy ennallaan; siihen ei lisätä origosovitusta eikä jäännöskuvaajaa.
2. **fy8-1, Planckin vakio:** uusi koe kirjaa f:n ja U_s:n taulukkoon; kulmakerroin GA Prossa tai käsin; simulaatioon ei kuvaajaa.
3. **Vienti GA Prohon:** kun viennin pilotti (fy3-4) on hyväksytty, `export` lisätään kokeisiin, joissa määritetään kulmakerroin:
   fy8-1:n uusi koe, fy5-8, fy6-3, fy7-10, fy8-6. Tämä on mittausdatan viennin jatko (K11): vain `inquiry.json` (+ `measure`-lisäykset
   fy7-10 `sin1`/`sin2` ja fy8-6 `Uk`), kurssi kerrallaan, Sonnet, noin ¼ pv / kurssi; `inquiry.json` vanhentaa luvun katselmoinnit,
   joten FY8:n osa tehdään K5:n mukana ja muut kurssin seuraavan P1-PR:n mukana tai omana pienenä PR:nään. Edellyttää viennin jaetun
   PR 1:n ja pilotin hyväksynnän. Arvio ei muutu olennaisesti: 6–7 työpäivää 53:n jälkeen, tekijätyötä noin 18,5 päivää.
