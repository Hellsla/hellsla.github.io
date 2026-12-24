# Ehdotus B: FY14 Road to Fusion 97.7→ (PR-jako ja järjestys)

Pohja: brief `docs/briefs/fy14-road-to-fusion-2026-12-16.md` (16 osiota), inventaario `docs/audits/2026-12-16-fy14-inventaario/README.md`, esitietokartta `docs/audits/2026-12-17-fy14-esitietokartta-ja-mittaus/README.md`, loki §97. Kurssi `FY14`, englanniksi.

## Mitä on tehty ja mitä jäljellä
Tehty: 97.1 inventaario, 97.2 esitietokartta ja mittaus, 97.3 kurssisivu ja 8 kertaa (#1524), 97.4 kerrat 1–4, 97.5 kerrat 5–8 (tokamak-tausta, Q-ero `inside-iter`issä), 97.6 Fotoni (#1565); 97.20 (#1671) on docs-rivi.
Jäljellä (brief-osiot): 5 projekti · 6 punainen lanka · 7–8 ranska ja CLIL · 10–11 fysiikan ja lähteiden tarkistus ("Last fact-checked") · 12 arviointi · 13 käyttöliittymä · 15 riippumaton arviointi · 16 loppuraportti. Osio 14 (tekniikka) kuuluu jokaiseen PR:ään.

## Ehdotettu jako (yksi tekijä kerrallaan, järjestys ylhäältä)

| uusi # | sisältö | tyyppi | koko | edeltää | päätös ennen aloitusta |
|---|---|---|---|---|---|
| **97.7** | Punainen lanka "Why is fusion still so difficult?": yksi pohdintarivi per kerta ja kokoava kysymys kerran 8:lle; Q-merkinnän (yksi reaktio vs. fuusiovahvistus) loppusiivous | kurssi, 2 PR (kerrat 1–4, 5–8) | M, 2 sessiota | – | rivin sanamuoto (uusi teksti) |
| **97.8a** | Fysiikan tarkistus (osio 10): science-reviewer lukee kaikki 29 yksikköä, raportti ilman korjauksia | docs | M | – (voi kulkea rinnalla) | ei |
| **97.8b** | Korjaukset ja lähteet (osio 11): oikea ulkoinen tarkistus (ITERin aikataulu ja kustannukset, EU:n osuus, JET-ennätys, sähkönkysynnän luvut); "Last fact-checked" vain tarkistetuille; tukiosat jos 97.8a löytää | kurssi, 2 PR | L, 3–4 sessiota | 97.7, 97.8a | verkkoyhteys lähteisiin; päiväysmerkin sanamuoto |
| **97.9a** | Jaettu: `local-courses.json` projektin kenttä/linkki kurssisivulle (vain jos projekti on oma yksikkö) | jaettu, yksin ja ensin | S | 97.8b | projektin sijoitus (alla) |
| **97.9b** | Projekti *The European Fusion Challenge* (työversio): Project 1–3, tehtävänanto, vaiheet, tuotokset, kriteerit, 30 hengen viimeinen kerta; sisältö hyödyntää `iter-media`, `fusion-debate`, `global-fusion-explorer` | kurssi, 2 PR (suunnitelma docs + toteutus) | L, 3–4 sessiota | 97.9a | rakenne, aiheet 1–8, ryhmäkoko, kuvat |
| **97.10a** | CLIL: raskaimmat yksiköt (`fotoni`, `iron-curtain`, `iter-media`, `iter-video`: virkkeet ≥ 20 sanaa), suullinen tehtävä per kerta, sanasto per yksikkö; ei mekaanista lyhentämistä | kurssi, 1–2 PR | M–L | 97.9b | suullisen tehtävän merkintä `teacher.md`:hen |
| **97.10b** | Ranska (5 yksikköä + "en français" muissa): oikeellisuuden tarkistus katselmointipaketiksi **ranskan opettajalle**; agentti ei voi toimia ranskan opettajana | kurssi + ulkoinen katselmointi | M | 97.10a | kuka katselmoi |
| **97.11** | Käyttöliittymä ja saavutettavuus (osio 13): kurssisivu ja polku 360–1440 px, näppäimistö, kontrastit, tulostus; vain todetut korjaukset (jaettu `site.css` omana PR:nään ensin) | docs + pieniä korjauksia | S–M | 97.10b | ei |
| **97.12** | Arvioinnin työversio (osio 12): osaamiskuvaukset fysiikalle ja englannille erikseen; ei asteikkoa, painoja eikä poissaolorajoja | docs, saa kulkea rinnalla milloin tahansa | S–M | – | opettajan päätös siitä, mitä työversio saa sisältää |
| **97.13** | Riippumaton arviointi (osio 15), seitsemän näkökulmaa, korjataan olennaiset puutteet | docs + korjauksia | M–L | 97.11, 97.12 | ranskan opettaja ja lukiolaiset: ihmiset, ei agentteja |
| **97.14** | Loppuraportti (osio 16): 16 kerran suunnitelma, 29 sivun sijoitus, korjaukset, testit, avoimet päätökset | docs | S | 97.13 | ei |

Kokonaisarvio: noin **18–26 tekijäsessiota**, suurimmat 97.8b ja 97.9b.

## Perustelut
- **Punainen lanka ensin**, koska projekti ja arviointi viittaavat siihen. Rivi lisätään olemassa oleviin pohdinta-/kertausosiin, ei uusia laatikoita (yleinen UI-linja).
- **Tarkistus ennen projektia**: projekti käyttää ITER-lukuja ja aikatauluja; ne pitää ensin tarkistaa lähteestä. Pelkkä lukuvuosi tai "2026-11-01" ei kelpaa tarkistetuksi (brief: älä merkitse tarkistetuksi ilman todellista lähdetarkistusta).
- **97.9a erikseen**, koska `local-courses.json` on jaettu (rivi 3 CLAUDE.md:ssä). Jos projekti tehdään kurssisivun osiona ilman uutta yksikköä, 97.9a jää pois.
- **Ranska ja CLIL peräkkäin**: samat yksiköt, eri katselmoija. Tekijä valmistelee ranskan paketin, mutta PASS ei voi tulla agentilta.
- **Docs-PR:t** (97.8a, 97.12) eivät muuta sivua ja saavat kulkea rinnalla (sääntö 4); kaikki kurssin sisältö-PR:t peräkkäin.

## Rajat (joka PR:ssä)
- 29 materiaalisivua ja simulaatiot säilyvät; ei uusia virallisia esitietovaatimuksia, arviointiasteikkoa, painokertoimia, opintopistemäärää tai poissaolorajoja ilman päätöstä.
- Fotonin (ulkopuolisen laboratorion) turvaohjeita ei muuteta; mittauspisteet verrataan Fotonin omaan aineistoon.
- Ei tallennusta, kirjautumista eikä oppilastietojen keruuta; ulkoasu Ruukkilabran yhteinen (ei uusia kortteja, värikoodeja tai navigointitasoja).
- Uudet tekstit, kuvat ja ulkoasu hyväksytetään erikseen. Briefin viittaus "B 413" koskee kirjauksessa Esityksiä (87.0); koordinaattori tarkistaa, mikä kirjaus oli tarkoitus.

## Päätökset opettajalta (vastaavat inventaarion §5:n kysymyksiä)
1. **Projektin sijoitus:** uudet yksiköt (jaettu 97.9a) vai osio kurssisivulla. Suositus: yksi uusi yksikkö per projekti vain, jos opettajat haluavat sen omana sivunaan; muuten kurssisivun osio.
2. **Aiheet ja ryhmät:** kaikki kahdeksan tutkimusaihetta vai valinta; 30 hengelle esim. 6–8 ryhmää. Onko opettajien jo sopimia projektisisältöjä?
3. **Ranska:** kuka katselmoi, ja säilyykö "en français" -osio kaikissa fysiikkayksiköissä ennallaan.
4. **Arviointi:** riittääkö laadullinen työversio ilman asteikkoa; kuka päättää ranskan osaamiskuvausten tason.
5. **Uudet englanninkieliset otsikot:** "Last fact-checked", "Go further", "En français", punaisen langan rivi.

## Epävarmuudet
Koot ovat arvioita 97.4–97.6:n toteutuneista sessioista. 97.8b:n laajuus ratkeaa vasta 97.8a:n raportista. Ympäristön sallitut osoitteet ulkoiseen lähdetarkistukseen (iter.org, euro-fusion.org ym.) koordinaattorin on vahvistettava; ilman niitä 97.8b ei voi merkitä mitään tarkistetuksi.
