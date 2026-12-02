# FY14 quality audit, kolmas otos (vaihe 1, vain raportti) — 2026-12-02

`/quality-audit` ilman `--fix`-valitsinta. Vain tämä raportti ja katselmoijien raakaraportit (`2026-12-02-fy14-quality-audit-3/`) lisätään; sisältöä, `lang/`-tiedostoja, skriptejä tai pohjia ei muuteta. Opettaja: "Audit + fix all courses" (2026-11-30) ja 2026-12-02 (kiintiön käyttö). Aiemmat otokset: `2026-11-30-fy14-quality-audit.md` (fotoni, atom-models), `2026-12-01-fy14-quality-audit-2.md` (nucleus, iron-curtain, inside-iter). Korjaukset ovat vaiheessa 2 (oma PR).

## Rajaus (otos)
**Kieli.** Tehtävänanto pyysi suomenkielisiä yksiköitä ja yhtä myös en- ja fi-easy-versiona. FY14 on paikallinen kurssi, jonka yksiköt ovat vain englanniksi (`content/en/units/`; `content/fi` ja `content/fi-easy` sisältävät vain FY9-yksiköt, kuten toinen otos totesi), joten auditoitiin englanninkieliset yksiköt. Raportit ovat suomeksi, lainaukset englanniksi. Kieliversioiden vertailua ei ollut. Kurssin ranskankieliset `fy14-fr-*`-sivut eivät ole otoksessa.

Kolme yksikköä, yksi kurssin jokaisesta kolmanneksesta (luvut 1–3, 4–6, 7–10), ei yksikään aiempien otosten yksiköistä:

| kohde | kurssin osa | sisältö | hash (`units.py hash --lang en`) |
|---|---|---|---|
| `fy14-binding-energy` | luku 2 Inside the Atom | massavaje, sidosenergia, B/A-käyrä, Binding Energy Explorer | `4c6b53fed45fe3e4` |
| `fy14-magnetic-confinement` | luku 4 Plasma | Lorentzin voima, gyroradius, peili, toruksen ajautuminen, simulaatio | `0fb5ed28dd755d9a` |
| `fy14-fusion-society` | luku 8 Fusion, Energy and Society | energiajärjestelmä, väitteiden arviointi, polttoaine ja jäte | `188acab6cfacd0b5` |

Kaikki kolme katselmoijaa kullekin: visual & editorial ensin (kolme rinnakkain), sitten pedagogia ja tiede rinnakkain; kukin täytenä auditointina (nykyisiin PASS-raportteihin ei nojattu). Mallit: visual ja pedagogia Sonnet medium, tiede Opus medium. Jokaisen raportin hash oli alussa ja lopussa sama (visual: binding-energy ajoi hashin vain alussa).

Rajoitteet:
- Yhdelläkään kolmesta yksiköstä ei ole `sovella/tasks.json`-tiedostoa; itsenäistä moduulin lopun tehtäväsarjaa ei ollut arvioitavana ("Sovella" tarkoittaa yksikön Esimerkit-vaihetta). Pedagogia-arvioijat pitivät puutetta Major-tason kapeutena (binding-energy M2, magnetic-confinement M4); se on päätös opettajalle (ks. Opettajalle).
- Visual avasi kaikki viisi contact-arkkia ja 8–13 täysikokoista kaappausta yksikköä kohti (luettelot raakaraporteissa); loput nähtiin vain contact-arkeilla. Pedagogia ja tiede arvioivat pelkän paketin, eivät avanneet kaappauksia tai simulaatiota (magnetic-confinementin tiede ajoi simulaation `model.js`:n omalla skriptillä).
- Visual ei saanut erillisiä `fig-N-390`-kaappauksia (binding-energy); kuvat arvioitiin vaihe- ja intro-kaappauksista.
- `reviews.py hash` ei tunne yksiköitä; hash on `units.py hash`.
- Desimaalipistehuomio: kaikki kolme yksikköä ovat englanninkielisiä, joten desimaalipiste on oikein; yksikään löydös ei koske desimaalimerkkiä.

## Edellytykset
- **Avoimet PR:t** (2026-12-02, `gh api` search): avoimia FY14-PR:iä on #1001 (toisen otoksen Major-korjaukset: nucleus, iron-curtain, inside-iter) ja jaettu #1020 (itsearvio/luvun nuolet, `40.4`). Kumpikaan ei koske `fy14-binding-energy`-, `fy14-magnetic-confinement`- tai `fy14-fusion-society`-tiedostoja. Vaiheen 2 PR voi edetä (ks. Edellytys alla jaetusta komponentista).
- **`main`-CI**: kaksi viimeisintä valmista `fysiikkalabra-ci`-ajoa `mainissa` onnistui (`a72a4fce`, `4a8691cb`); kaksi uusinta (`407e4cc1`, `276850cd`) olivat tarkistettaessa kesken. Ei punainen `main`.
- **Deterministiset tarkistukset**: `units.py check` ok (77 yksikköä); kaappaukset otettu (51/56/59 kuvaa).

## Tulos

| kohde | visual & editorial | pedagogia | tiede |
|---|---|---|---|
| fy14-binding-energy | PASS (0 Major, 4 Minor) | PASS-suositus, 2 Major | **FAIL** (1 Major) |
| fy14-magnetic-confinement | **FAIL** (1 Major) | 4 Major (ei erillistä verdictiä; kuuluu FAIL) | **FAIL** (1 Major) |
| fy14-fusion-society | **FAIL** (1 Major) | 4 Major | PASS (0 Major, 4 Minor) |

Löydökset: **Critical 0 · Major 14 reviewerien laskuin (13 yksittäistä: magnetic-confinementin M1 pedagogialta ja tieteeltä on sama löydös) · Minor noin 50** (kahden katselmoijan samat löydökset lasketaan kummankin kohdalla; Minor-luku on likimääräinen). Audit-FAIL ei poista sisältöä julkaisusta eikä ole portin raportti.

### Pisteet (1–5, vain annetut)
| kohde | katselmoija | pisteet |
|---|---|---|
| binding-energy | visual | kuvat 4, typografia 5, englanti 5, saavutettavuus 4 |
| binding-energy | pedagogia | dim 2 = 4, dim 3 = 4, dim 4 = 3, dim 5 = 3, dim 6 = 3 |
| binding-energy | tiede | dim 1 = 3, dim 6 = 4 (dim 1 kirjaimellisella luennalla 2; arvioija antoi 3, koska virhe on palautteessa eikä tehtävässä) |
| magnetic-confinement | visual | kuvat 3, typografia 4, englanti 4, saavutettavuus 4 |
| magnetic-confinement | pedagogia | dim 2 = 3, dim 3 = 4, dim 4 = 3, dim 5 = 3, dim 6 = 4 |
| magnetic-confinement | tiede | dim 1 = 3, dim 6 = 4 |
| fusion-society | visual | kuvat 4, typografia 3, englanti 4, saavutettavuus 4 |
| fusion-society | pedagogia | dim 2 = 3, dim 3 = 3, dim 4 = 3, dim 5 = 4, dim 6 = 3 |
| fusion-society | tiede | dim 1 = 4, dim 4 = 4, dim 6 = 4 |

## Critical
Ei löytynyt.

## Major

Jokaisella: kohde · todiste · ehdotettu korjaus. Ei oletettuja virheitä; todisteet ovat raakaraporteissa. Merkintä **[P2]** = korjataan vaiheessa 2 yksikön omissa tiedostoissa; **[O]** = vaatii opettajan päätöksen (uusi tehtäväsarja, uusi piirros tai jaettu komponentti).

### fy14-binding-energy
1. **Tiede (A): `mass-data`n virhearvo ei vastaa palautetta** [P2] (`inquiry.json`, `mass-data`, `question.mistakes[1]`). Virheen `value` on `0.014165`, palaute: "You used one hydrogen atom and one neutron. Helium-4 has two of each." Tarkistin itse: yksi H + yksi n antaa 2,016490 u, jolloin Δm = −1,986113 u (tai 0,015189 u, jos He-massa puolitetaan); lukua 0,014165 ei saa millään kokonaislukuyhdistelmällä (a·H + b·n − c·He, a,b ∈ 0…3, c ∈ 0…2). Palaute ei siis koskaan osu kuvattuun virheeseen, ja luvulle `0.014165` kerrotaan väärä syy. Korjaus: vaihda arvo todelliseen yleiseen virheeseen (esim. `0.029280`: paljas protoni vetyatomin sijaan, `2·H`:n sijasta elektronien massa vähennettynä; sama virhe kuin `find-error`issa) ja sovita palaute siihen, tai poista rivi.
2. **Pedagogia: oppilas ei laske itse B:tä eikä B/A:ta; He-4 toistuu neljä kertaa** [P2] (`mass-data`, Worked example, `pred-mass`, `find-error`; `check-2`, `dt-q`). Muunnos B = Δm · 931,5 MeV/u ja jako A:lla on vain monivalinnassa `check-2` (Δm annettu); `dt-q`:n vihje 1 antaa kaavan ja vihje 2 summan. Korjaus: yksi osittain ohjattu avoin laskutehtävä toiselle ytimelle (esim. ³H tai ⁵⁶Fe annetuista massoista: Δm → B → B/A ja paikka käyrällä) ja `find-error` toiseen ytimeen.
3. **Pedagogia: itsenäistä soveltamista ja datan tulkintaa ei tason 4 verran; Sovella-tehtäviä ei ole** [P2 osin, O osin] (`sovella/tasks.json` puuttuu; `check-explain` ainoa siirto; `explorer-text` nimeää vertailtavat ytimet valmiiksi: "silver-107 or tin-120"; AME-datan epävarmuutta ei käsitellä). Korjaus P2:ssa: yksi monivaiheinen tehtävä aitoon aineistoon (kolmen ytimen B/A-taulukko, päättele energiaa vapauttavat reaktiot, laske Q yhdelle) ja `explorer-text` ilman valmiiksi nimettyjä ytimiä. Erillinen `tasks.json` on opettajan päätös [O].

### fy14-magnetic-confinement
4. **Visual: kuva `torus` pieni ja ei näytä kappaleen pointtia** [P2 jos `figures.py` ohjaa kuvaa; muuten O] (`unit.md` 180–184; `stage-selita-390-4`, `stage-selita-1280-3`). 390 px:ssä tekstit noin 9 px; vasemman putken päiden karkaavat kierteet ovat pieniä "W"-muotoja, jotka koskettavat kuvan reunaa; kuva ei näytä, että kelat ovat tiheämpää sisäreunalla ("coils are closer together on the inside, field stronger near the centre"), vaikka viereinen kappale puhuu siitä. Korjaus: isompi teksti (≥ 24 px viewBoxissa), luettavat kierteet tai ne pois, merkintä "stronger/weaker B" sisä- ja ulkoreunalle.
5. **Tiede (B) ja pedagogia M1: virhekäsitysosio on ristiriidassa peilin kanssa** [P2] (`unit.md`, *Common misconception*). "A magnetic field cannot stop motion *along* the field lines at all" vs. *Mirror*-osio ja `pred-mirror`-palaute: kasvava kenttä pysäyttää ja kääntää v∥:n. Korjaus: "A uniform magnetic field cannot stop motion *along* the field lines; only a field that grows stronger, as in a mirror, can turn some particles back, and never those in the loss cone."
6. **Pedagogia: lauseenaloitus "The period did not depend on …" ilman dataa** [P2] (`lang-conclusion`; koe 1 lukitsee v:n ja vaihtaa vain B:tä). Korjaus: muotoile "When we doubled the field, the period …" tai lisää koe, jossa vain v vaihtuu.
7. **Pedagogia: peilin ja toruksen ajautumisen mekanismi väitetään, ei selitetä** [P2] (`unit.md` *Mirror*, *Torus*). Kuka/mikä pakottaa v⊥:n kasvamaan peilissä; miksi ionit ja elektronit ajautuvat eri suuntiin ja miksi E×B vie ulos. Simulaation "Electric field" -ruudulle ei ole tehtävää. Korjaus: yksi virke kummallekin ja sim-tehtävä ("Tick Electric field: which way does the centre drift for a proton and for an electron?").
8. **Pedagogia: tehtävävalikoima kapea** [P2 osin] (`alpha-task` ainoa pakollinen lasku, sama kaava kuin esimerkissä; kaikki kolme Tarkista-tehtävää monivalintoja; ei peili-, kuvaaja- eikä aineistotehtävää). Korjaus: yksi peilitehtävä (häviökartio B_max/B₀ = 9: pakeneeko 25° proton?) ja kokeen taulukkoon verrattava aineistotehtävä; ei lisää kokonaistyömäärää, jos korvaa valinnaisen.

### fy14-fusion-society
9. **Visual: D–T-reaktioyhtälö leikkautuu 390 px:llä** [P2] (`unit.md` rivi 49, "Fuel: deuterium, lithium and tritium"; `stage-selita-390-1`). Yhtälö on inline; se katkeaa kohtaan "(14.1" ja yksikkö jää näkymättömiin; 1280 px:llä mahtuu. Sama virhe löytyi inside-iteristä (toinen otos, Major 5; korjaus PR #1001:ssä). Korjaus: omaksi display-kaavakseen (`$$ … $$`, tarvittaessa `aligned`) tai energiat proosaan.
10. **Pedagogia: `sort`-tehtävä ratkeaa teorian esimerkeistä ja aikamuodosta** [P2] (`inquiry.json` `sort`; teoria *Claims*, `pysahdy`). Kohteet NIF 2022, ITER 2039 ja Helion 2028 ovat samat kuin teorian esimerkit; kaikki yhdeksän ratkeavat aikamuodosta, ja `done`-viesti paljastaa säännön. Korjaus: vaihda 2–3 kohdetta tapauksiin, joissa aikamuoto johtaa harhaan; poista teoriasta samat esimerkit; poista `done`-viestin aikamuotovihje.
11. **Pedagogia: `pred-fuel` ja `pred-waste` eivät kohtaa Tutki-vaiheen aineistoa** [P2] (`reveal.after: theory-main`; väliin jäävä aineisto ei koske ennusteita). Korjaus: lyhyt aineistokohta ennen teoriaa (JET 69,26 MJ ja 0,21 mg → MJ/kg vs. bensiini) ja `pred-waste`: kysy ensin neutronin energia.
12. **Pedagogia (ja tiede Minor 1): Key ideen johtopäätös ei seuraa** [P2] (`unit.md` *Key idea*). "the public prototype plans (STEP, 2040) come after the 2030 target, so climate plans cannot count on fusion for the cuts needed by 2050": "2030 target" ei esiinny tekstissä (IPCC:n 45 % lähteen huomautuksessa), ja 2040 on ennen 2050:tä. `grid-discuss`-malli esittää toisen väitteen ("for 2030"). Korjaus: lisää Energy-osioon IPCC:n 2030-välitavoite, kirjoita Key idea kahdeksi lyhyeksi kappaleeksi ja yhdenmukaista `grid-discuss`-malli.
13. **Pedagogia: työmäärä ylittää 75 min** [P2] (viisi kirjoitettua vastausta, kuusi teoriaosiota, esimerkki, laskutehtävä, kolme tarkistusta, ranskan kulma). Korjaus: `hook-discuss` suulliseksi, ranskan kulma `optional`, `check-explain` merkitään kotitehtäväksi (teacher.md tekee jo osan).

(Löydöksen 5 pedagogia-kaksoiskappale on laskettu kerran; reviewerien laskuissa 14.)

## Minor (tiivistettynä; täydet luettelot raakaraporteissa)

**fy14-binding-energy** — Visual: Example 2 -tehtävässä "in MeV" tavallisena tekstinä; `qbars`-kuvan kahden paneelin eri mittakaavat näyttävät vertailukelpoisilta; `ladder`-kuvan nimiöt pieniä 390 px:llä, Δm nimeämättä; Explorerin käyrä sahaa ja ²H/⁴He-nimiöt peittävät pisteitä (A < 10; jaettu komponentti). Pedagogia: `pred-iron` pyytää perustelua ennen käyrää; `check-3` "Graph" ilman kuvaa; `find-error` valinnainen vaikka teacher.md nimeää sen yleisimmäksi vaikeudeksi; reasonableness-kohdan lukuton kemiavertailu ja kehämäinen merkitsevien numeroiden perustelu; `check-explain`-mallin "heavier" kahdessa merkityksessä; Q = B_after − B_before ilman perustelua. Tiede: sanasto "1/12 of a carbon-12 atom" → "of the mass of"; merkitsevien numeroiden perustelu sekava (data riittäisi neljään, 28,30 MeV); `mass-data`-ratkaisun epävarmuusväite ohittaa taulukon kuuden desimaalin pyöristyksen (±5·10⁻⁷ u); teacher.md "1 %" on 1,2 % ja "ruins it" liioittelee; `find-error`-palaute sanoo "subtracted" vaikka protonin massa laskettiin yhteen.

**fy14-magnetic-confinement** — Visual: `lorentz`-kuvan kaksi \(\overline{F}\)-nimeä lähellä toisiaan, liikenuoli koskettaa selitelaatikkoa; `mirror`-kuvassa v∥-nimi kaukana katkoviivasta, vihreä katkoviiva kuten kenttäviivat, teksti pieni; "Initial state" -rivit ilman yksiköitä ("v = 2 000 000", "B = 1", "θ = 60"; jaettu `inquiry.py`); `\ ` vs. `\,` ja teacher.md:ssä tavalliset kulmat; "Example 2: Apply: …" kaksoisotsikko ja sim-ruudun asettelu. Pedagogia: koukun viimeinen virke paljastaa `review`-vastauksen; ennuste 2 arvausta; 30° kynnys ohitetaan ehdotetuissa kulmissa; "2 m" vs. "4 m" ($a = 2{,}0$ m → halkaisija 4 m); kaksoispiste jakomerkkinä yksikkövaiheessa; viimeiset 13 min tiukat. Tiede: `pred-mirror` "θ ≥ 30° trapped" mutta mallin `stepAlong` päästää 30°:n hiukkasen pakoon kahden heijastuksen jälkeen (väittämä "≥" → ">"); *Magnetic mirror* -valintaruutu lukitsematta `exp-mirror`issa (`trapped` false kaikilla kulmilla jos ruutu poistetaan); `mirror`-kuvan kierukan silmukat eivät pienene ($r \propto B^{-1/2}$); revontulilause heti säteilyvyöhykkeiden jälkeen antaa ymmärtää, että vyöhykkeiden hiukkaset aiheuttavat revontulet.

**fy14-fusion-society** — Visual: `\ ` vs. `\,`; rahamäärät (£, USD, EUR) osin tavallista tekstiä, teacher.md:ssä "25 kg", "1 GW"; `cycle`-kuvassa tritiumnuoli voiman punaisella eikä heliumin poistumisnuolta; pieni tyhjä alue `cycle`-kuvan vieressä 1280 px:llä ja "8.9 %" -solu irti 390 px:llä; sähkötaulukon lähdemuistiinpano katkeaa "…". Pedagogia: `tritium-task` toistaa esimerkin rakenteen; Tarkistus 1 toistaa `pysahdy`-kysymyksen; `grid-data`-palaute väittää taulukon ulkopuolista ("all renewables together"); `check-explain`-kriteerit eivät mittaa tieteellinen Q vs. sähkö -erottelua; `hook-discuss`-kriteeri 2 nojaa opettamattomaan sanastoon; JET- ja tritium-lajittelukohteiden palaute; `find-error`-vaihtoehto "8.6 MJ" ilman lähdettä; `{fr}le{/fr}`-merkintä näkyy mahdollisesti raakana ranskan kulman vihjeessä; `hook-help` ja `sort-help` päällekkäiset. Tiede: worked examplessa "masses of the nuclei" 2,014 u / 3,016 u ovat atomimassoja ("electrons … left out" ristiriidassa, vaikutus < 0,02 %); `check-2`: $(1/2)^{10/12{,}3} = 0{,}569$, ei 0,570; "about 5 % a year" on 5,5 %; "over 300 MW", NIF 8,6 MJ (2025) ja Helion 2024 ilman lähdettä `unit.json`issa.

## Mikä piti
Tiede laski kaikki luvut uudelleen omilla skripteillään (ei lisätty repoon). Binding-energy: He-4 Δm 0,030377 u, 28,30 MeV, 7,074 MeV/nukleoni, D–T 17,59 MeV, U-235 Q = 173,3 MeV, deuteroni 2,22 MeV, `qbars` oikeassa mittakaavassa, teacher.md:n 3,4·10¹⁴ J/kg ja 18,4 MeV; kaikissa monivalinnoissa täsmälleen yksi oikea vaihtoehto; `binding.js` laskee Q:n oikein. Magnetic-confinement: esimerkki $r = 4{,}17$ mm ja $T = 26{,}2$ ns, protoni 20,9/10,4 mm, deuteroni 41,7 mm, alfa 41,5 mm, elektroni 0,011 mm, 1836; alfatehtävä $v = 1{,}299\cdot10^{7}$ m/s ja $r = 5{,}08$ cm, virheet 10,2 ja 0,0508; häviökartio 30°; Lorentzin voiman suunnat (kuva ja `check-2`) oikein; toruksen ajautumisen mekanismi oikein. Fusion-society: esimerkki 3,375·10¹⁴ J/kg ja suhde 7,27·10⁶, JET-energiatiheys, tritiumtehtävä 56,07 kg (ja virhearvot 93,5 kg, 1,78·10⁻⁶ kg), sähkötaulukon summa 100,0 %, deuterium vedessä, reaktioyhtälöt. Visuaalisesti hero-kuvat, ratkaisujen asettelu ja taulukot eivät leikkautuneet 390 px:llä (poikkeukset: Major 4 ja 9).

## Kolme arvokkainta korjausta
1. `fy14-binding-energy` `mass-data`n virhearvo (Major 1) ja avoin B/B/A-laskutehtävä toiselle ytimelle (Major 2): ainoa tieteellinen A-virhe otoksessa ja yksikön heikoin tehtäväkohta.
2. `fy14-magnetic-confinement` virhekäsitysosion ristiriita peilin kanssa (Major 5), torus-kuva (Major 4) ja mekanismien selitys (Major 6–8).
3. `fy14-fusion-society` leikkautuva D–T-yhtälö (Major 9), `sort`-tehtävän paljastuminen (Major 10) ja Key ideen johtopäätös (Major 12).

## Opettajalle (ei korjata vaiheessa 2 ilman päätöstä)
- **Sovella-tehtäväsarjat**: kolmella yksiköllä (ja aiemmin auditoiduilla kuudella) ei ole `sovella/tasks.json`-tiedostoa; kaksi pedagogia-arvioijaa pitää tehtäväkapeutta Major-tasoisena. Vaihe 2 lisää vain yksiköiden omiin `inquiry.json`-tehtäviin yhden–kaksi tehtävää; erillinen moduulin lopun sarja vaatii päätöksen.
- **Jaettu komponentti**: "Initial state" -rivit ilman yksiköitä (`scripts/inquiry.py`, magnetic-confinement); Explorerin käyrän nimiöt (`binding.js`/jaettu sim). Ei kosketa.
- **Uusi piirros**: `torus`-kuvan uudelleenpiirto on olemassa olevan kuvan korjaus; jos se vaatii uuden kuvatyypin tai jaetun `figlib.py`-muutoksen, kirjataan PR 2:een "Opettajalle palattuaan" eikä tehdä.
- `/quality-audit`-reitti `units/`-tunnuksille puuttuu edelleen (sama huomio kuin aiemmilla otoksilla).

## Menetelmä (koordinaattorille)
Visuaaliset paketit: `review_packet.item_packet(units/<id>-sovella, "en")` pakottaen visuaalinen tila ei-PASSiksi (scratch-skripti, ei lisätty); tiede ja pedagogia: `practice.py packet units/<id> --role <r> --lang en` (komento luo tyhjän `sovella/review/`-kansion, joka on git-ignoroitu pakettitiedostojen vuoksi). Kaappaukset: `screenshot.py <id> --if-stale` (`PW_CHROMIUM=/opt/pw-browsers/chromium`; `pip install -r requirements-ci.txt` tarvittiin). Katselmoijat kirjoittivat raakaraportit suoraan kansioon `2026-12-02-fy14-quality-audit-3/`, eivät portin `review/*.md`-tiedostoihin. Kulutus (subagentit, yksikköä kohti: visual / pedagogia / tiede): binding-energy 81 k / 48 k / 89 k; magnetic-confinement 104 k / 64 k / 94 k; fusion-society 101 k / 73 k / 70 k; yhteensä noin 724 k (luvut subagenttien lopullisia kontekstikokoja).
