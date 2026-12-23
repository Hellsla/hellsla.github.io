# Esitysten tarkistus 23.12.2026 (työjono 87, vain raportti)

Sivuja, sisältöä tai koodia ei muutettu. Kaikki korjaukset ovat ehdotuksia; uudet tekstit ja kuvat tarvitsevat opettajan hyväksynnän.

## Miten tarkistettiin

- `scripts/build.py`, `site/esitykset/`: kaikki 8 esitystä, fi ja en, 1920×1080, 1280×720 ja 390×844, jokainen kalvo (ja kehitystyön 11 kohtausta) Playwrightilla. Kalvo kalvolta katsottiin 1280 fi+en, 390 fi ja 1920 fi (osin pienoiskoosteina).
- Automaattiset mittaukset (tekstikoko, päällekkäisyys, kontrasti, konsoli, puuttuvat tiedostot), tulostus PDF:ksi, QR-koodien luku, näppäimet ja pyyhkäisy.
- `scripts/test_esitykset.py --wide`: 718 läpi, 0 virhettä, 3 tunnettua. Testi ei huomaa alla olevia päällekkäisyyksiä.
- **Kunnossa:** ei konsolivirheitä, puuttuvia tiedostoja eikä ulkoisia latauksia; sisäiset linkit löytyvät; kaikki 16 QR-koodia vievät oikean esityksen osoitteeseen oikealla kielellä; laskut (mm. 248 N, 124 N, 98,1 N, heiluri 0,99 m, taksi 15 €, todennäköisyydet 100 %) pitävät.

Lyhenteet: tiedostot ovat kansiossa `assets/shared/esitykset/`. **AG** tekoalyagentit, **KT** kielitietoinen-fysiikan-opetus, **PED** ruukkilabran-pedagogiikka, **KEH** kehitystyon-organisointi, **REF** reflective-education-in-the-ai-era, **PAI** kiviruukin-lukion-painotus, **9LK** kiviruukin-lukio-9lk, **FL** flare. Kaikki korjaukset ovat **esityskohtaisia**, ellei lue *jaettu*.

---

## A. Virhe tai estää käytön

### A1. REF k22, fi+en: esimerkkiavustaja on poistunut käytöstä (r. 430–431)
ChatGPT:n omat GPT:t poistettiin 11.12.2026 (useita verkkolähteitä, mm. [ppc.land](https://ppc.land/custom-gpts-face-a-december-11-shutdown-as-openai-moves-them-to-plugins/); OpenAI:n omaa sivua ja itse linkkiä ei avattu). Joillakin yritystileillä siirtymäaika jatkuu.
- NYT: "Tarvitaan tili, eikä linkki välttämättä toimi aina; …" ja painike "Avaa esimerkkiavustaja (ChatGPT:n oma GPT)"
- UUSI: painike pois; "ChatGPT:n omat GPT:t on poistettu käytöstä (tilanne 12/2026). Sama kehote toimii liitettynä muihinkin tekoälypalveluihin; koko kehote on aiemmilla dioilla."
- en: "Custom GPTs in ChatGPT have been retired (as of 12/2026). The same prompt works when pasted into other AI services; the full prompt is on the earlier slides."

![REF k22](kuvat/05-reflective-k22.webp)

### A2. AG k13, fi+en, 1280 ja 1920, myös PDF: tekstit päällekkäin (r. 348–353)
Alaotsikko, porraskortit, METR-laatikko ja lähde ovat päällekkäin; laatikon loppua ja lähdettä ei voi lukea.
- UUSI (esityksen `<style>`, sääntö `@media (min-width:760px){…}` sisään; kokeiltu selaimessa ilman käärettä): `#agentit-pystyvat-yha .stairs .card:nth-child(2){padding-top:1.2em}#agentit-pystyvat-yha .stairs .card:nth-child(3){padding-top:1.6em}#agentit-pystyvat-yha .kpi{font-size:1.4em!important}#agentit-pystyvat-yha .lead{font-size:1.05em}#agentit-pystyvat-yha .callout{font-size:.82em}#agentit-pystyvat-yha .main{gap:.6em}`

![AG k13](kuvat/01-agentit-k13.webp)

### A3. KEH, fi+en: esitys ei etene esityskaukosäätimellä (r. 906–908)
Vain nuoli oikealle, välilyönti ja nuoli vasemmalle toimivat. PageDown/PageUp (useimpien kaukosäätimien näppäimet), Home ja End eivät tee mitään. Testattu.
- UUSI: PageDown = eteenpäin, PageUp = taaksepäin, Home/End ensimmäinen/viimeinen kohtaus; muokkausnäppäimen (Alt, Ctrl, Cmd) kanssa ei tehdä mitään (ks. B2).

### A4. PED k8 (kaappaukset s12–s14), fi+en, 1280 ja 1920: ryhmäkartan ruudut peittävät luvut (r. 44)
Ruudut levenevät sarakkeidensa yli, ja "2/10", "3/10" jäävät osin piiloon.
- UUSI: `.hm .c{aspect-ratio:1.5;width:100%;min-width:0;…}` (kokeiltu 1280 ja 390).

![PED k8](kuvat/02-pedagogiikka-k8.webp)

### A5. KEH kohtaukset 3 ja 7 sekä sanasto, fi+en: "agentti ei voi julkaista" ei pidä paikkaansa
Koordinaattori on agentti ja yhdistää mainiin (juuren `CLAUDE.md`, Roles), josta sivusto julkaistaan. Englanninkielinen merkkijono on myös käännöksen avain: muutetaan avain ja arvo.
| Rivi | NYT | UUSI |
|---|---|---|
| 514, 648 | "Rajat ovat teknisiä. Sen oikeudet eivät riitä julkaisemiseen." | "Työagentti ei työnnä suoraan yhteiseen versioon eikä yhdistä. Yhdistäminen kuuluu koordinaattorille opettajan luvalla." |
| 586, 651 | "Uloin raja: agentti ei voi julkaista. …" | "Uloin raja: julkaisulupa tulee agentin ulkopuolelta, opettajalta. …" |
| 479, 585 | "ei voi julkaista: lupa tulee ulkopuolelta" | "julkaisulupa tulee ulkopuolelta" |
| 413 | "Sen sisällä oleva agentti ei voi julkaista." | "Julkaisulupa tulee valjaiden ulkopuolelta." |
| 498 | "saa ajaa tarkistuksia ja tallentaa, ei julkaista" | alkuun "työagentti" |
| 589, 783 | "Mitään ei yhdistetä ilman tiedostoon hyvaksynnat.md kirjattua hyväksyntää." | "Mitään ei yhdistetä ilman opettajan lupaa. Lupa voi olla pysyvä, ja se kirjataan tiedostoon hyvaksynnat.md." |

---

## B. Selvä korjattava

### Ohjaus ja tulostus
- **B1. PED, tulostus: PDF:ään tulee vain 1. kalvo** (1 sivu, Letter; ei `@media print` -sääntöä). KEH tulostuu 2 sivuna, ei kalvoina. Muissa kuudessa sivu per kalvo. UUSI: tulostustyyli, jossa jokainen kalvo on oma 16:9-sivunsa (PED); KEH:iin kohtaukset tai arkkitehtuurikaavio sivuittain.
- **B2. PED ja KEH, muokkausnäppäimet** (PED r. 265–266, KEH r. 906–908; testattu): PED:ssä Ctrl+F/Cmd+F (haku) kutsuu koko näytön tilaa ja Alt+← (selaimen Takaisin) vaihtaa myös kalvon; KEH estää Alt+←:n kokonaan. UUSI: käsittelijän alkuun `if(e.ctrlKey||e.metaKey||e.altKey)return;`. PED:ssä ei myöskään toimi nuoli alas/ylös.

### Asettelu
- **B3. KT k6, k9, k11, 1280 ja 1920: sisältö menee otsikon päälle**, k9 en:n alin laatikko leikkautuu (r. 123, 265, 350). UUSI: `#jokaisella-oppitunnilla-on .cols>.stack{font-size:.86em}` · `#fysiikan-kasitteita-taytyy>.cols{font-size:.88em}` · `#vaihtuvat-ryhmat-tarjoavat>.cols{font-size:.86em}`

![KT k9 en](kuvat/03-kielitietoinen-k9-en.webp)

- **B4. REF k18, fi: sana vuotaa laatikosta ja "+" on sen päällä** (r. 340). "Lukion opetussuunnitelman perusteet" → `Lukion opetus&shy;suunnitelman perusteet`. Samalla kalvolla fi+en otsikko "Sovellus (esim. …)" hajoaa kahdeksi palstaksi (r. 335–336): `<h3><span>…</span></h3>`.

![REF k18](kuvat/04-reflective-k18.webp)

- **B5. PAI k12, en, 1280/1920: "Source: Green Line Espoo" painuu listan päälle** (r. 245). "Appendix: the local innovation ecosystem, the whole diagram" → "Appendix: the whole ecosystem diagram".

![PAI k12 en](kuvat/06-painotus-k12-en.webp)

- **B6. KEH, en: tekstit leikkautuvat tai osuvat päällekkäin**: arkkitehtuurikaavion "approved by the teacher" (r. 412, 592) → "teacher-approved"; kohtauksen 1 "rules, permission" opettajalaatikon päällä (r. 227, 580) → kaksi riviä "rules," / "permission".

![KEH k1 en](kuvat/07-kehitystyo-k1-en.webp)

- **B7. 9LK k15, 390 px: loppukutsu kapeana palstana** (r. 195–197). UUSI mobiilisääntöön: `.ask2{position:static;max-width:none;padding:1em 1.3em 1.3em}`

![9LK k15](kuvat/08-9lk-k15-390.webp)

- **B8. PAI k1 ja k7, 390 px**: otsikko puristuu ja säteet menevät puhujien nimien päälle (r. 60, 84) → `#tiede-teknologia-ja .main{max-width:none!important}.rays{width:45%;opacity:.3}`; k7:n kurssilista menee kortin yli (r. 181) → `.cl{columns:1}`.
- **B9. KT k11, 390 px fi:** vastausnapit B ja D yli tumman laatikon (r. 385): `@media (max-width:759px){.slide .quiz ul{grid-template-columns:minmax(0,1fr)}}` (ei kokeiltu).
- **B10. Liian pieni takariviin:** FL k8 (6 laatikkoa, otsikot noin 10 px leveydellä 1280, r. 195–202); 9LK k3 (kurssilista noin 11 px, koodien kontrasti 4,4:1, r. 77–83); PED k9 ja k7 (kuvakaappauksen rivit muutaman pikselin, r. 179); KT k8, k12, k13 (esimerkkiarkit). Liitekalvot (PAI k12, REF k28) toimivat vain lukumateriaalina. 390 px:llä PED:n kuvien teksti on pienimmillään 7–9 px (k2, k5, k11).

### Faktat ja sisältö
- **B11. REF k3, fi+en** (r. 43): "kesällä 2025" → "keväällä 2025" ("In spring 2025"). Suositukset julkaistiin 31.3.2025 (valtioneuvoston tiedote, luettu vain hakutiivistelmänä).
- **B12. PAI k2 (ja k1)** (r. 97): "Kiviruukin lukiolle on ehdotettu … painotusta." Hakutiivistelmän mukaan lautakunta päätti 28.10.2026. **Epävarma, opettaja vahvistaa.** UUSI: "Kiviruukin lukion painotus on tiede, teknologia ja yrittäjyys (lautakunnan päätös 28.10.2026)."
- **B13. PAI k7** (r. 176): "Lukiomme opettajakunta on pitkään toteuttanut…", vaikka koulu aloittaa 2027. UUSI: "Tulevan lukiomme opettajat ovat jo pitkään toteuttaneet nykyisessä työssään poikkitieteellisiä, oppiainerajat ylittäviä opintojaksoja." **Epävarma, opettaja vahvistaa.**
- **B14. REF k6** (r. 88): "Halinen ym. 2016" linkittää EK:n Oivallus-sivulle, joka ei osoitteen perusteella ole tämä teos. UUSI: linkki pois ja k28:aan "Halinen, I., Hotulainen, R., Kauppinen, E., Nilivaara, P., Raami, A. & Vainikainen, M.-P. (2016). Ajattelun taidot ja oppiminen. PS-kustannus." Myös k8:n "Brown & Harris, 2014" puuttuu luettelosta: "Brown, G. T. L. & Harris, L. R. (2014). The future of self-assessment in classroom practice. Frontline Learning Research, 2(1), 22–30." **Viitetiedot epävarmoja (muistinvaraisia).**
- **B15. REF k24** (r. 461–463): kalvolla vain linkki. Otsikko: "Arvioi itse: miten hyvin osaat väittämän?" / "Try it: rate yourself on the statement" (lomaketta ei avattu). Linkistä pois `&ouid=…` (tilitunniste julkisella sivulla).
- **B16. REF k20 ja k25** (r. 389, 474, 476): kehote tuottaa 3-portaisen asteikon, k25 käyttää a–d:tä ja "opiskelijoita 1–4", taulukossa on 3. UUSI (r. 476): "Havainnollinen esimerkki. Asteikko a–d on sama kuin taulukossa aiemmin; kehote tuottaa vaihtoehtoisesti kolmiportaisen asteikon."
- **B17. REF k26** (r. 488) ja **FL k10** (r. 229): "tuettu suomi" → "selkeä suomi" (sivuston nimi; en "Plain Finnish (Selkeä suomi)" säilyy).
- **B18. FL k8, fi+en** (r. 194; hyväksytty sanamuoto): "dian 4 vedenkeitin askel askeleelta" – kalvolla 4 ei ole vedenkeitintä. UUSI: "Havainnollinen esimerkki, ei dokumentoitu oppitunti: dian 4 energiansiirtotavoite vedenkeittimen avulla askel askeleelta."
- **B19. FL k8** (r. 198): kehote "Selitä energian siirtyminen sähkökeittimessä." tuottaa luonnoksessa kysymyksen. → "Laadi kysymys energian siirtymisestä sähkökeittimessä." Samalla kalvolla fi "oppilas" → "opiskelija" (r. 196, 200).
- **B20. FL k5** (r. 143–145): selitteestä puuttuvat vaaleat ruudut ja turkoosi rivi; "x" on kartassa musta, asteikossa valkoinen. UUSI: selite myös näille (merkitys opettajalta).
- **B21. PED k5** (r. 149–154): "Olen tehnyt ratkaisun" ei vastaa nykyistä sivua (ruutu jäi vain Sovella- ja koetehtäviin, `templates/lesson.js`). UUSI: "Laskutehtävä odottaa ensin yhtä yritystä: ratkaisu aukeaa, kun oma vastaus on kerran tarkistettu. Vihjeet ovat auki koko ajan ja avautuvat järjestyksessä. Kirjallisen tehtävän mallivastaus aukeaa, kun opiskelija on kirjoittanut oman ratkaisunsa."; laatikko "Tarkista tai kirjoita". (`fysiikkalabra/CLAUDE.md` ja `README.md` kuvaavat vanhaa sääntöä.)
- **B22. KEH, vanhentuneet luvut:**
  - "enintään kymmenen (kerrallaan)" (r. 412, 534, 564, 592, 699, 705) → "enintään noin 30 kerrallaan" (päätös 22.12.2026).
  - CI (r. 547, 591, 756): "Kurssin muutos testaa vain sivut, joita se voi muuttaa; jaettu muutos koko sivuston." Jo testattua samaa puuta ei testata uudelleen (r. 288, 546).
  - "seitsemän komentoa" (r. 374, 571, 578, 777) → "kahdeksan komentoa".
- **B23. AG k13** (r. 351, 353): "noin tunti, alkuvuosi 2025" on lähes kaksi vuotta vanha. Toissijaisten hakutulosten mukaan METR:n marraskuun 2026 päivitys antaa selvästi pidemmät aikahorisontit. **Epävarma: metr.org on tarkistettava ennen kuin uusia lukuja kirjoitetaan.**
- **B24. AG, muistiinpanot:** k13 (r. 356) "Tarkista METR:n tuoreimmat luvut ennen esitystä." näkyy yleisölle → "Luvut vanhenevat nopeasti; päivämäärä kertoo, mistä arviosta on kyse." Askeleet eivät vastaa muistiinpanoja: k9 (r. 265) → "Ensin kolme vanhaa kerrosta alhaalta ylöspäin: konekieli, assembly, ohjelmointikielet. Napsauta: luonnollinen kieli."; k16 (r. 425) → "Napsauta: tarkistuskysymykset näkyviin ja sitten johtopäätös."; k17 (r. 439) → "Kertaus portaina: kaksi porrasta, taas kaksi ja lopuksi harness."

### Kieli
- **B25. FL k7** (r. 184): "jossa en ole varma, osuiko" → "Yksi kohta, josta en ole varma, osuiko tekoäly oikeaan".
- **B26. 9LK k9** (r. 435): "Painotus on myös tapahtumia: …" → "Painotukseen kuuluu myös tapahtumia: …" (en "The emphasis also includes events: present your own work and guide younger pupils.").
- **B27. AG k6** (r. 196): "Malli lukee kaiken sanoista tähän asti" → "Malli lukee koko tähänastisen tekstin". **AG k2 ja k1:n muistiinpano** (r. 102, 116): "Kulkulanka" → "Punainen lanka".
- **B28. Toisto en-kalvoilla:** KT k16 (r. 526, 528) ja FL k10 (r. 235, 237): sama lause vastuusta kahdesti; poista ensimmäinen "The teaching decisions … stay with me." (FL hyväksytty B 519). Sama REF k26 (r. 494).
- **B29. 9LK k15 ja animaatio:** fi- ja en-sanat eroavat (`kiviruukki/meilla-taotaan.html` r. 220) → en `["futures.","ideas.","prototypes.","solutions.","together."]`; kehyksen otsikko (r. 510) samaksi.
- **B30. 87.14 merkitty tehdyksi, mutta nämä ovat ennallaan** (uudet sanamuodot vaativat hyväksynnän): REF k1 (r. 17) "Generating self-assessment guidelines" → "Writing self-assessment statements with AI" (B 519 kirjaa hyväksytyksi); REF k10 (r. 151) "next subject" → "next topic"; k17 (r. 316) "Energy and the community" → "Energy and society"; PAI k3 (r. 117) "Show" → "Present" (fi "Näytä" → "Esittele"); PAI k7–8 (r. 176–198) "study units" → "courses"; PAI k11 (r. 240) "Wishes?" → "Ideas?".
- **B31. REF k16 en** (r. 280): "views on the whole" → "views with the topic as a whole".

### 9LK: opettaja vahvistaa
- **B32. k13** (r. 488): "Tunnustuksia lukiolle: Erasmus+ -akkreditointi, EITA-palkinto, …" – lukio aloittaa vasta 2027, joten yleisö ei ymmärrä, kenen tunnustukset ovat. **Epävarma**; jos ne ovat toisen koulun, sen nimi näkyviin.

---

## C. Pienet

| Esitys, kalvo, rivi | NYT → UUSI |
|---|---|
| AG k1, r. 99 (myös meta) | "kääntää luvun toiseksi" → "muuttaa luvun toiseksi" |
| AG k6/k19, r. 191, 462 | yhtenäistä "tekstistä tekstiksi" |
| AG k13 en, r. 353 | "50 % success rate" → "50% success rate" |
| AG k14, r. 376 | "Harness tekee kaiken muun." → "Harness toteuttaa, rajaa ja kirjaa ne." |
| KT k9, r. 309–311 | F:n ja G:n päällä viiva → sama vektorimerkintä kuin sivustolla (`fysiikkalabra/CLAUDE.md`: yläviiva on talon tapa, joten tämä on vain tarkistettava, ettei viiva irtoa kirjaimesta) |
| KT k12, r. 408 | en-versiossa "(2,0 s)" → "2.0"; kalvolta puuttuu tehtävänanto |
| KT k2, r. 67 | "suunniteltu sen viemistä käytäntöön" → "pohdittu, miten se viedään käytäntöön" |
| REF k2, r. 32 | "yksilöllisyys" → "yksilöllistäminen" |
| REF k11, r. 176 | "metaanalyysi" → "meta-analyysi" |
| REF k23, r. 451 | "en voi näyttää siitä todistetta" → "en pysty osoittamaan sitä näytöllä" |
| REF k5 en, r. 73 | lainaus alkaa "Research has shown that assessment guides…" |
| PAI k3, r. 128 | "2 op:n diplomityö" → "2 op:n lukiodiplomi" |
| PAI k9/k10/k12 | "CleanTech Garden" / "Cleantech Garden" yhtenäiseksi |
| PAI k11, 390, r. 60 | luettelopallot kiinni reunassa: `.ask` marginaali |
| PAI k12 fi, r. 253–262 | englanninkieliset palstaotsikot suomeksi |
| FL k1 en, r. 62 | "at University of Helsinki" → "at the University of Helsinki" |
| FL k9, r. 218 | "Arviolta noin 40" → "Arviolta 40" |
| FL k10, r. 223 | "Sama periaate rakentaa Ruukkilabraa." → "Sama periaate on Ruukkilabran pohjana." |
| 9LK k4, r. 382 | "…jos ostaisit sen osamaksulla?" → "…jos se ostaisi sen osamaksulla?" |
| 9LK k4 en, r. 379–383 | "Both national courses and the school's own courses"; "Carry out your own investigation" |
| 9LK k8 en, r. 427 | "school party" → "school celebration" |
| 9LK k10, r. 450–451 | "kasvin solut" → "kasvisolut"; "tunnistaisit kaksi väritöntä liuosta" → "erottaisit kaksi väritöntä liuosta toisistaan" |
| 9LK k12 en, r. 468–480 | "What could you do near Kiviruukki?"; "companies are nearby"; "the school's partners" |
| 9LK k13, r. 487, 492 | "FY15 / FY14 / FY11" → maiden nimet; "fuusiotutkimusympäristössä" → "tutkimuskeskuksessa, jossa tutkitaan fuusiota" |
| 9LK k16, r. 525 | "Kenen kanssa alueella tehdään yhteistyötä?" → "Keitä alueella toimii?" (k12: kartta ei ole kumppaniluettelo) |
| PED k4, r. 135 | "Maan 98,1 N:iin verrattuna" → "Maassa mitattuun 98,1 N:iin verrattuna" |
| PED k8 | selite puuttuu kehykselle ja ▲:lle: "Kehys: vähintään 3/10 harjoittelee vielä. ▲: opiskelija harjoittelee vielä vähintään kahta tavoitetta." 390 px:llä tavoitteiden nimet puuttuvat (r. 59) |
| PED k10, r. 235 | "Pedagogiikka-asiakirja §18" → "Ruukkilabran pedagoginen ohje" |
| PED k11, r. 192 | "Talon säännöt" → "Ruukkilabran suunnitteluperiaatteet" |

## Mitä en tarkistanut

- **Ulkoiset linkit:** verkkoasetukset estivät useimmat (oph.fi, doi.org, ek.fi, journal.fi, EU, MIT, FIT, Espoo); vain finlex.fi ja Yliopistopedagogiikka vastasivat. Google-dokumentti- ja -lomakelinkkejä, ChatGPT:tä ja LinkedIniä ei avattu (kirjautuminen).
- **Ulkopuoliset tiedot:** sitaattien ja lähteiden bibliografiset tiedot, LOPS-sivunumerot, lukiolain 37 §, J. A. Hollon sitaatti, FLAREn osallistujamäärät, yritysten sijainnit, kurssikoodit, kehitystyön luvut ("mediaani 2 kierrosta", "96/114") ja valokuvien käyttöluvat.
- **Laitteet:** ei oikeaa puhelinta, projektoria, kaukosäädintä eikä ruudunlukijaa; kosketus ja näppäimet emuloitu Chromiumissa; koko näytön tilaa, lukutilaa ja tummaa teemaa ei käyty läpi.
- 390 px englanniksi ja 1920 en -kuvat vain osin; kehitystyön animaation välivaiheet vain kohtauksessa 7. Puhujan muistiinpanot on vain AG:ssa (PED, KEH ja muut: ei muistiinpanoja).
- Jo tunnettuja ja päätettyjä kohtia (E-backlog, 87.10 B, iframe-esilataus) ei toistettu.
