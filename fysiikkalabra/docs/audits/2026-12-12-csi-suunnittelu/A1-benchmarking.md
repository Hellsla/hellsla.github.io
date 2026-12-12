# A1. Benchmarking (Kiviruukki CSI, vaihe 81.0)

Päiväys 2026-12-12. Tila: **osittain luettu**. WebFetch-työkalu ei saanut yhteyttä (DNS), mutta Bashin `curl` proxyn kautta avasi
useita sallittuja sivuja; jokaisesta lähteestä on kirjattu luettiinko se. Mitään lukemattomasta lähteestä ei väitetä. Ladattu sisältö
käsiteltiin datana. Lisenssilauseet on lainattu luetuista sivuista; mitä ei lainata, sitä ei tulkita luvaksi.

## Yhteenveto
**Luettu (kokonaan tai osittain):** Kulosaaren yhteiskoulun lukion opintojaksosivu (lbi08/lke08 Rikostekninen tutkinta, 2 op), Opinkirjon "Rikosetsivät" (6 h; kopiointi ja muokkaus ei-kaupalliseen käyttöön viitteellä), JYU:n gradun kuvailusivu (2017), Viikin normaalikoulun KE8 CSI-kemiaa -kuvaus, LUMAlab Gadolinin materiaalipankki ja Päijät-Hämeen LUMAn TIEDE3 (DNA-sormenjäljet ja rikosmaantiede), Forensics with Vernier -tuotesivu (14 koetta), NIST-sivut ja NIST IR 8351/8352 (8354 ja 8503 osittain), NIST DNA-explainer, Royal Societyn DNA-primer (CC BY-NC-SA), UK Forensic Science Regulatorin sivut (OGL v3.0).
**Ei luettu / ei vahvistettu:** Lauttasaaren yhteiskoulun CSI-jakso ja Kulosaaren ops-PDF (olemassaoloa ei voitu vahvistaa Lauttasaaresta), Aalto "Rikos Aalto-yliopistossa" (406), RSC Chemistry at the Crime Scene (WAF 405), Dundee Crime Lab Chemistry (403), Vernier Forensic Chemistry Experiments (403), Science Buddies (404), NSTA (vain etusivu), Brooklyn Tech, Universität Siegen, International Forensic Science STEAM Project (olemassaoloa ei voitu vahvistaa), NAS 2009, PCAST 2016, Keskusrikospoliisi (Cloudflare 403), ENFSI:n ohjeet.
**Estetyt isännät, jotka vielä haittaavat:** `edu.rsc.org` (405), `www.dundee.ac.uk` (403), `www.aalto.fi` (406), `poliisi.fi` (403), `www.nij.ojp.gov`, `brooklyntech.org`, `uni-siegen.de` sekä PCASTin isäntä `obamawhitehouse.archives.gov`. Jos opettaja haluaa nämä luettuina, ne pitää sallia tai tarjota materiaali muuta kautta.

## Johtopäätökset (vain luetun perusteella)
1. **Suomalainen verrokki on olemassa, mutta ne ovat 1-op/2-op -kurssikuvauksia.** Kulosaari: 2 op, kemia + biologia, tapaus "rikos koulussa", todistusaineiston tutkiminen, raportointi pöytäkirjaan tai blogiin. Viikin KE8 on moduulirakenteinen (kemia, fysiikka, biologia, S/H). Yhtään luettua materiaalia, jossa fysiikka, kemia ja biologia olisivat tasapainossa ja tapaus ratkeaisi vain kolmen yhdistämällä, ei löytynyt. Tämä on Kiviruukki CSI:n selkein erottuva piirre, mutta väite rajoittuu luettuihin lähteisiin.
2. **Vernier-malli** (skenaario + anturimittaus + Case Analysis) sopii mittaaviin töihin: liike, ääni, voima, kolorimetri (muste), pH/johtavuus, lämpötila (jäähtymiskäyrä). Sivu ei kata Rf-, taitekerroin-, kuitu-, siitepöly-, DNA- eikä tilastotöitä. Sisältö on kaupallista ("site license"), ei CC: vain ideoina.
3. **Opinkirjon materiaali** (2019) on yksinkertainen ja monialainen; lisenssi sallii käytön ei-kaupallisessa muokkauksessa viitteellä. Ikä- ja tasokohderyhmä on alempi kuin lukio.
4. **Luotettavuuskehys** tulee NIST IR -sarjasta, Royal Societyn primeristä ja FSR:n sivuista (ks. alla); NAS ja PCAST jäivät lukematta.
5. **Mitä EI oteta:** ei kopioida tekstejä, kuvia tai ohjeita ilman luettua ja kirjattua lisenssiä; ei oteta mukaan sormenjälkien tai muiden kiistanalaisten menetelmien yksiselitteistä "tunnistusta" (myyttiriski), eikä luminolilla "verivarmistusta" ilman epävarmuuden käsittelyä; polygrafi ei ole luotettava menetelmä.
6. **Erottautuminen:** yksi mysteeri koko jaksolle, jossa FY–KE–BI ovat kaikki välttämättömiä; kvantitatiivinen epävarmuus ja todistearvo (herkkyys, spesifisyys, todisteiden riippuvuus) kurssin ytimessä; tutkintataulu ilman syyllisyyspisteitä; selainpohjainen paikallinen eteneminen ilman tilejä; Ahjo Makerspace -laajennukset.

---
## Osa 1: suomalaiset lähteet (työtiedosto sellaisenaan)

## Taulukko
| Lähde | URL | Luettu? | Päiväys | Huomiot |
|---|---|---|---|---|
| Kulosaaren yhteiskoulun lukion ops 2021 (PDF) | https://ksyk.fi/wp-content/uploads/2024/10/US-Kulosaaren-yhteiskoulun-lukion-opetussuunnitelma-2021-1.10.2024.pdf | EI: ENOTFOUND | Tiedostonimen mukaan 1.10.2024 (nimestä, ei luettu) | Rikostekniikka-/CSI-jakson olemassaoloa ei voitu vahvistaa. |
| Opinkirjo "Rikosetsivät" | https://opinkirjo.fi/wp-content/uploads/2019/03/opinkirjo_teemakokonaisuus_rikosetsivat.pdf | EI: ENOTFOUND | tuntematon (URL-polussa 2019/03, ei luettu) | Ei havaintoja. Aiempi hakutiivistelmä (6 h, sormenjäljet, kuidut, DNA; lisenssi "vapaa muokkaus, ei kaupallinen") on vahvistamaton. |
| Aalto "Rikos Aalto-yliopistossa" (opettajan ohje) | https://www.aalto.fi/sites/g/files/flghsv161/files/2023-04/junior_fi_ylä_Rikos%20Aalto-yliopistossa_opettaja.pdf | EI: ENOTFOUND | URL-polussa 2023-04 (ei luettu) | Ei havaintoja. |
| JYU gradu (jyx) | https://jyx.jyu.fi/handle/123456789/56342 | EI: ENOTFOUND | tuntematon | Ei havaintoja. |
| Lauttasaaren yhteiskoulu lukion ops | WebSearch "Lauttasaaren yhteiskoulu lukio opetussuunnitelma"; https://www.hel.fi/fi/kasvatus-ja-koulutus/lukiokoulutus/opetussuunnitelma | EI: hakutulokset eivät sisältäneet Lauttasaaren asiakirjaa; www.hel.fi ENOTFOUND | - | Lauttasaaren yhteiskoulun CSI-/rikostekniikkajakson olemassaoloa ei voitu vahvistaa. |
| HY Viikin normaalikoulu, lukion kurssiopas 2022-2023 (LOPS 2016) | https://www.helsinki.fi/assets/drupal/2022-03/LUKIO_LV_22_23_kurssiopas_lukio_vink_LOPS2016.pdf | KYLLÄ (osittain: luettu pdftotextilla, vain KE8-kuvaus ja kurssilista) | Tiedoston polun mukaan 2022-03; oppaassa "19.11.2021" (otsikko) | KE8 CSI-kemiaa: katso alla. |
| LUMAlab Gadolin, materiaalipankki | https://www.helsinki.fi/fi/tiedekasvatus/opettajille/lumalab-gadolin/lumalab-gadolinin-materiaalipankki | KYLLÄ (osittain: WebFetchin tiivistelmä sivusta) | ei päivityspäivää sivulla | Työ "CSI-verijäljet", 15 min; avainsanat katalyytti, rikoskemia, kemiallinen luminesenssi. Lisenssi: sivun lause "Työohjeet ovat kaikkien vapaasti käytettävissä." (ei nimeä lisenssiä; ei kerro mitä saa tehdä, joten ei tulkita kopiointioikeudeksi). |
| Päijät-Hämeen LUMA-keskus, Tiedeluokka SOLU | https://www.helsinki.fi/fi/verkostot/paijat-hameen-luma-keskus/tiedeluokka-solun-opetusvierailut | KYLLÄ (osittain: WebFetchin tiivistelmä) | ei päivityspäivää | Kurssi TIEDE3 "DNA-sormenjälkiä ja rikosmaantiedettä" (Lahden lyseo + LUMA-keskus, vuosittain): rikospaikkatutkijan rooli, kuvitteellinen tapaus, DNA:n eristys ja PCR, paikkatieto, geomedia, maaperätutkimus, asiantuntijaluennot. Lisäksi luento "Mitä DNA kertoo?" (2. aste, 1 h). Ei lisenssiä. |
| Muut hakutulokset (ei avattu) | helda.helsinki.fi (Oman asiantuntijuuden määritteleminen rikosteknisessä laboratoriossa), journals.helsinki.fi/lumatb | EI: ei yritetty | - | Mahdollisia jatkolukuja. |

## Luettu sananmukaisesti: Viikin normaalikoulu KE8
"KE8 CSI-kemiaa. Rikospaikkakemian kurssi tutustuttaa opiskelijat rikospaikka-analyysiin kokeellisen työskentelyn kautta. Kurssi rakentuu moduuleista, joissa mukana on myös fysiikan ja biologian osioita. Arviointi suoritusmerkinnällä (S/H)."
Kurssilistassa KE8 on koulukohtainen soveltava kurssi (KSo). Opas on koulun sisäinen kurssikuvaus; lisenssilausetta ei luettu.

## Estetyt / ei auenneet isännät (ENOTFOUND)
ksyk.fi, opinkirjo.fi, www.aalto.fi, jyx.jyu.fi, www.hel.fi, www.luma.fi, www.oulu.fi, www.utu.fi, www.jyu.fi.
Aukeni: www.helsinki.fi (ja sen alasivut yllä). Ei yritetty: theseus.fi, yle.fi, peda.net, heureka.fi.

## Analyysi (vain luetun varassa)
- Sisältö/rakenne/työt/aika/arviointi: KE8: moduulirakenne, kemia + fysiikka + biologia, arviointi S/H, kokeellinen työ; laajuutta ei luettu (todennäköisesti 1 kurssi, vahvistamaton). CSI-verijäljet: 15 min luminol-tyyppinen demo (avainsanojen mukaan; työohjetta ei luettu). TIEDE3: laboratorio + DNA + paikkatieto, vuosittain Lahdessa.
- Ajantasaisuus: KE8-opas on LOPS 2016 -ajalta (2021-2022), ei LOPS 2021. Muut: päiväystä ei ole.
- Tieteellinen pätevyys / CSI-myytit: ei voida arvioida, koska töiden tekstejä ei luettu. Huom. kemiallinen luminesenssi: myyttiriskinä "verivarmistus"; asia pitää tarkistaa itse työohjeesta.
- Lukiotasolle soveltuvuus: KE8 ja TIEDE3 ovat lukiotason kursseja, joten Kiviruukki CSI:llä on suomalainen verrokki; luettu todiste on vain lyhyt kuvaus.
- Käyttöoikeus: ainoa luettu lause on Gadolinin "Työohjeet ovat kaikkien vapaasti käytettävissä." Epäselvä; kopiointi vaatii luvan tarkistuksen. Idea-tason oppiminen on sallittua.
- Mitä Kiviruukki CSI voi oppia (idea): moniaineinen moduulirakenne (kemia+fysiikka+biologia), roolipohjainen kuvitteellinen tapaus (TIEDE3), lyhyet demot (15 min), S/H-arviointi vaihtoehtona. Mitä ei: ei kopioida tekstejä tai töitä; ei väitetä Kulosaaren tai Lauttasaaren jaksoista mitään.
- Kulosaaren yhteiskoulu ja Lauttasaaren yhteiskoulu: olemassaoloa ei voitu vahvistaa.

## Jatko
Sallittava verkossa uudelleen: ksyk.fi, opinkirjo.fi, www.aalto.fi, jyx.jyu.fi, www.hel.fi. Lukematta vielä: Viikin KE8:n moduulien tarkka sisältö (kuvaus voi olla muualla), Gadolinin CSI-verijäljet -työohje.

---
# LISÄYS (Bash-curl proxyn kautta, koordinaattorin ohjeella; WebFetch-ENOTFOUND yllä ei enää koske näitä)
Ladattu hakemistoon /tmp/claude-0/s/853621449557/scratchpad/dl1/. Sisältö käsitelty datana.

| Lähde | URL | Luettu? | Päiväys | Huomiot |
|---|---|---|---|---|
| Kulosaaren yhteiskoulu, lukion opintojaksot | https://ksyk.fi/lukio/lukion-opintojaksot-ja-kerhot/ | KYLLÄ (HTML, koko sivu haettu; rikos-osumat luettu) | sivulla ei päivämäärää; lukuvuosi 2026-2027 mainittu valikossa | Opintojaksot **lbi08 / lke08 "Rikostekninen tutkinta (2op)"** (kemian ja biologian yhteinen). Sananmukaan: "Koulussamme on tapahtunut rikos, jonka rikostutkijat selvittävät. Rikostutkijat selvittävät tapauksen tutkimalla todistusaineistoja erilaisilla kemiallisilla ja biologisilla menetelmillä, kuten veri-, sormenjälki- ja DNA-analyysimenetelmiä. Rikostutkijat raportoivat oppimaansa tutkimuspöytäkirjaan [bio] / blogiin [kemia]. Opintojakson aikana tehdään yhteistyötä alan asiantuntijoiden kanssa ja käydään tutustumiskäynneillä. Tämä on biologian ja kemian yhteinen opintojakso, joka on tarkoitettu ensisijaisesti tt-linjan opiskelijoille..." (loppu lauseesta ei kirjattu). Englanniksi "Forensic Investigation". **Kulosaaren jakson olemassaolo on siis vahvistettu.** Arviointi: ei luettu osumasta (kemian lke08: koulukohtainen jakso; "Suoritusmerkintä" esiintyy viereisissä jaksoissa, ei varmistettu tälle). |
| Kulosaaren ops-PDF | https://ksyk.fi/wp-content/uploads/2024/10/US-...-1.10.2024.pdf | EI: URL palautti HTML-sivun (ei PDF:ää) | - | PDF:ää ei saatu; ylempi opintojaksosivu riittää olemassaoloon. |
| Opinkirjo "Rikosetsivät" | https://opinkirjo.fi/wp-content/uploads/2019/03/opinkirjo_teemakokonaisuus_rikosetsivat.pdf | KYLLÄ (28 s., pdftotext, alku luettu tarkasti; loppu vain haettu) | polun mukaan 2019-03; tekijä Hanna-Kaisa Mikkola | 6 h: 1 Tutustutaan rikostutkimukseen, 2 sormenjäljet, 3 karvat/kuidut/DNA, 4 musteen ja paperin tutkiminen, 5 tuntematon valkoinen jauhe, 6 valheenpaljastuskone. Kehystarina (varastettu 2000 EUR, epäiltyinä avaimenhaltijat), oppilaat voivat keksiä oman tarinan tai syyllinen luokasta. Monialainen (bio/kemia/fysiikka), yksinkertaiset välineet. Turvallisuus: ohjaajan vastuu. **Lisenssi sananmukaan:** "Tämä materiaali on tuotettu Kehittämiskeskus Opinkirjossa. Materiaalia saa kopioida, muunnella ja jakaa, muttei käyttää sellaisenaan kaupalliseen tarkoitukseen. Mikäli materiaaliin viitataan sellaisenaan, viitteenä on käytettävä: Kehittämiskeskus Opinkirjo [Materiaalit]. Saatavissa www.opinkirjo.fi". Tasolle: peruskoulu/lukio-yleisö; "valheenpaljastuskone" on tieteellisesti arveluttava aihe (polygrafi), pitäisi kehystää kriittisesti; ei arvioitu tarkemmin. |
| Aalto "Rikos Aalto-yliopistossa" | https://www.aalto.fi/... (opettajan ohje) | EI: palvelin vastasi 406 Not Acceptable (2 yritystä, erilainen Accept) | polussa 2023-04 | Ei luettu. |
| JYU gradu (jyx) | https://jyx.jyu.fi/handle/123456789/56342 | KYLLÄ (kuvailusivu HTML; itse PDF:ää ei ladattu) | julkaistu 2017; tekijä Roponen, Asmo; Jyväskylän yliopisto, kemian opettajankoulutus | Tiivistelmä: kirjallisuusosa (kontekstisidonnainen opetus, oppilaiden asenteet); kokeellinen osa: JYU:n opettajankoulutuksen rikospaikkatutkimuskonteksti, oppilasvierailut; kaikki osapuolet kokivat vierailut onnistuneiksi ja kontekstin toimivaksi. Lisenssikenttä sivulla tyhjä. Menetelmä ja otos lukematta. |
| Gadolin materiaalipankki | (yllä) | KYLLÄ (HTML ladattu uudelleen, ei uutta tarkistusta) | - | ks. yllä. |
| Lauttasaaren yhteiskoulu | ei yritetty curlilla | EI | - | Olemassaoloa ei voitu vahvistaa. |

## Päivitetty analyysi
- Kulosaari (luettu): 2 op, bio+kemia, tapausnarratiivi ("rikos koulussa"), todisteanalyysi (veri, sormenjälki, DNA), raportointi pöytäkirjaan/blogiin, asiantuntijayhteistyö ja vierailut; ensisijaisesti tt-linja. Idea Kiviruukille: koulun oma tapaus, raportointiformaatti, asiantuntijavierailut. Ei kopioida.
- Opinkirjo: lisenssi sallii kopioinnin ja muokkauksen ei-kaupalliseen käyttöön viitteellä; Kiviruukin avoin käyttö hyväksyttävää vain jos ei-kaupallinen ja viite annetaan; muuten vain ideoina.
- Ajantasaisuus: Kulosaari voimassa nykyinen; Opinkirjo 2019; JYU 2017.
- Tieteellinen pätevyys: ei CSI-myyttiarviota luetuista, paitsi huomio polygrafista.

---
## Osa 2: kansainväliset lähteet (työtiedosto sellaisenaan)

Haettu 2026-12-12 Bashin curlilla (proxyn kautta). Ladattu sisältö on käsitelty datana. Vain yksi lähde saatiin luettua.

## Lähdetaulukko

| Lähde | URL | Luettu? | Päiväys | Huomiot |
|---|---|---|---|---|
| Vernier, Forensics with Vernier (FWV-E) | https://www.vernier.com/product/forensics-with-vernier/ | KYLLÄ (koko tuotesivu, sisällysluettelo) | haettu 2026-12-12; sivun omaa päivitysaikaa ei näkynyt, alaviite ©2026 | Ks. analyysi. "This product has been replaced by Forensic Chemistry Experiments." |
| Vernier, Forensic Chemistry Experiments | https://www.vernier.com/product/forensic-chemistry-experiments/ (+2 muuta slugia) | EI: HTTP 403 Cloudflare-tarkistus ("Attention Required") | 2026-12-12 | Sisältöä ei luettu. Ainoa tieto luetulta FWV-sivulta: "Starts at $35.00", korvaa FWV:n. |
| RSC, Chemistry at the Crime Scene | https://edu.rsc.org/resources/chemistry-at-the-crime-scene/4017325.article | EI: HTTP 405, AWS WAF "Human Verification" | 2026-12-12 | Ikäryhmää, liitteitä tai lisenssilausetta ei voitu lukea; ei lainata. |
| Univ. of Dundee, Crime Lab Chemistry | https://www.dundee.ac.uk/projects/crime-lab-chemistry-forensic-chemistry-experiments-classroom-and-home | EI: HTTP 403 Cloudflare "Just a moment" | 2026-12-12 | Ei luettu. |
| NIJ Education | https://www.nij.ojp.gov/education | EI: proxy estää isännän (nij.ojp.gov, HTTP 403 connect_rejected) | 2026-12-12 | Ei luettu. |
| Science Buddies (forensic ink) | https://www.sciencebuddies.org/science-fair-projects/project-ideas/Chem_p054/chemistry/forensic-science-ink | EI: HTTP 404 (arvattu URL väärä). Etusivutyyppinen Topic Selection Wizard haettu (200), ei relevantti | 2026-12-12 | Ei sisältöä forensiikasta. |
| NSTA | https://www.nsta.org/ | OSITTAIN: vain etusivu (200), ei forensiikkasisältöä | 2026-12-12 | Ei relevanttia luettua. |
| Brooklyn Tech | brooklyntech.org | EI: isäntä estetty (403 proxy) | 2026-12-12 | Olemassaoloa ei voitu vahvistaa. |
| Universität Siegen | www.uni-siegen.de | EI: isäntä estetty (403 proxy) | 2026-12-12 | Olemassaoloa ei voitu vahvistaa. |
| International Forensic Science STEAM Project | (ei sallittua isäntää) | EI | 2026-12-12 | Olemassaoloa ei voitu vahvistaa. |

## Analyysi (vain luettu: FWV)

FWV sisältää 14 koetta, kullakin lyhyt skenaario ("hook") ja Case Analysis -kysymykset, joissa oppilas "ratkaisee rikoksen" omalla datallaan. Kokeet ja anturit (sivun mukaan):
1 Tracks of a Killer (ei anturia); 2 Bouncing Back (liiketunnistin); 3 Name That Tune (äänianturi); 4 Flipping Coins (voima/kiihtyvyys); 5 The Ink is Still Wet (kolorimetri); 6 Measuring Momentum (liiketunnistin); 7 Drug Tests ja 8 No Dumping (pH, johtavuus); 9 Killer Cup of Coffee (kolorimetri); 10 Dropped at the Scene (ei anturia); 11 Ashes to Ashes (2 lämpötilaa); 12 Hit and Run (liiketunnistin); 13 Life in the Fast Lane (voima/kiihtyvyys); 14 Chill Out: How Hot Objects Cool (lämpötila).

Mitattavat suureet kohdelistaan nähden: ääni (3) ja jäähtymiskäyrä (14) KYLLÄ; Beer–Lambert/väri-intensiteetti kolorimetrillä (5, 9) viittaa siihen, mutta sivulla ei sanota Beerin lakia, joten se on päätelmä, ei vahvistettu. Rf/kromatografia, taitekerroin, kuidut, siitepöly, DNA-elektroforeesi, entsyymit, tilasto: EI mainittu luetulla sivulla (ei voida sanoa, ettei niitä ole; kokeiden kuvauksia ei luettu).
- Ikäryhmä: sivu listaa High School ja Middle School; aineet Chemistry, Forensics. Lukiosopivuus: ilmoitettu, sisältöä ei luettu, joten tieteellistä tasoa ei arvioida.
- Ajantasaisuus: tuote on korvattu (Forensic Chemistry Experiments), eli FWV on vanhentuva; Go Direct -anturit ovat nykyistä sarjaa; "up-to-date versions of the activities" -lupaus.
- Käyttöoikeus: "A generous site license—buy one book and duplicate the experiments for your class"; muokattavat Word-tiedostot. Kaupallinen, ei avoin lisenssi (ei CC). Meillä ei saa kopioida sisältöä.
- Kustannus: sivun sivusuosituksissa Forensic Chemistry Experiments alkaen 35 USD; kirjan lisäksi tarvitaan anturit (hintaa ei luettu).
- Pätevyys: sivulta ei voi arvioida; ei vertaisarviointia mainittu.

## Mitä Kiviruukki CSI voi oppia (idea, ei kopio)
- Rakenne "lyhyt skenaario + mittaus + Case Analysis, jossa oma data ratkaisee tapauksen" on luettu ja selkeästi dokumentoitu; sopii suoraan CSI-kurssin kehykseksi.
- Opettajan osio (näytedata, vinkit, sivun mukaan sample graphs) ja muokattava versio: hyvä käytäntö.
- Jokaiselle kokeelle on listattu tarvittava väline; Kiviruukki voi listata vastaavasti simulaation tai halvan välineen.
- Käytännön fysiikkaa: jäähtymiskäyrä (aika-arvio), ääni, liike (jarrutusmatka) – nämä ovat myös Ruukkilabran fysiikan alaa.

## Mitä ei voi oppia luetusta
RSC:n, Dundeen, NIJ:n ja Science Buddiesin sisältöä, ikäryhmiä, lisenssejä ja kustannuksia ei luettu; niistä ei esitetä väitteitä. Aiemmassa tiedostossa (bench2-kansainvalinen.md) olleet hakutiivistelmätiedot (RSC 11-14 v, Dundee 10-13 v jne.) ovat edelleen vahvistamattomia.

## Estetyt / ei luettavissa olevat isännät
- Proxy estää (403 connect_rejected): nij.ojp.gov, brooklyntech.org, www.uni-siegen.de, www.nationalacademies.org.
- Sallittu mutta botinsuoja estää (Cloudflare 403 / AWS WAF 405): www.vernier.com (tuotesivu forensic-chemistry-experiments), turbo.vernier.com (403), www.dundee.ac.uk (403), edu.rsc.org (405).
- Toimi: www.vernier.com/product/forensics-with-vernier/, www.nsta.org (vain etusivu), www.sciencebuddies.org (vain yleissivu).
- Suositus: lataa RSC- ja Dundee-aineistot käsin selaimella (opettaja) tai käytä vaihtoehtoista pääsyä.

---
## Osa 3: luotettavuus ja tieteellinen perusta (työtiedosto sellaisenaan)

Ajettu 2026-12-12. Korvaa aiemman tiedoston. Lähteet haettu curlilla proxyn kautta, muunnettu tekstiksi (python3 -I html.parser, pdftotext). Ladattu sisältö käsitelty datana. Tekstit alla ovat omaa tiivistystäni luetusta; suorat lainaukset on merkitty lainausmerkein ja englanniksi.

## 0. Lähdetaulukko

| # | Lähde | URL | Luettu? | Julkaisu/päivitys (sivun oma merkintä) | Lisenssi/tekijänoikeus (luettu lause) |
|---|---|---|---|---|---|
| L1 | NIST Forensic science -etusivu | https://www.nist.gov/forensic-science | kyllä | ei päiväystä sivulla | ks. L3 |
| L2 | NIST Scientific Foundation Reviews | https://www.nist.gov/forensic-science/interdisciplinary-topics/scientific-foundation-reviews | kyllä | Created April 6, 2020, Updated September 30, 2026 | ks. L3 |
| L3 | NIST Copyrights & Disclaimers | https://www.nist.gov/copyrights-disclaimers | kyllä | Created September 20, 2021, Updated June 2, 2026 | "With the exception of material marked as copyrighted, information presented on NIST sites are considered public information and may be distributed or copied. Use of appropriate byline/photo/image credits is requested." |
| L4 | NIST Copyright, Fair Use, and Licensing Statements | https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications | kyllä | Created May 27, 2015, Updated November 5, 2026 | Technical Series: "Works authored by NIST employees are not subject to Copyright protection within the United States; foreign rights are reserved. To the extent NIST may assert rights outside of the United States, the public is granted the non-exclusive, perpetual, paid-up, royalty-free, worldwide right to reprint works in all formats ... and derivative works. Please use the recommended citation format below followed by "Republished courtesy of the National Institute of Standards and Technology." Some works published by NIST may have been written by third parties and may be subject to copyright protection." |
| L5 | NIST IR 8351 DNA Mixture Interpretation (SFR), PDF | https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8351.pdf | kyllä (tiivistelmä, luvut 1-6 avainpoiminnat; liitteitä sup1/sup2 ei luettu) | December 2024 (Editorial Review Board 2024-12-17) | PDF viittaa "NIST Technical Series Policies: Copyright, Fair Use, and Licensing Statements" (= L4); ei omaa lauseketta. Viittaus: Butler, J.M., et al. (2024), NIST IR 8351, https://doi.org/10.6028/NIST.IR.8351 |
| L6 | NIST IR 8352 Bitemark Analysis (SFR), PDF | https://nvlpubs.nist.gov/nistpubs/ir/2023/NIST.IR.8352.pdf | osittain (tiivistelmä + avainpoiminnat, ei koko 400+ viitteen osuutta) | March 2023 (hyväksytty 2022-09-07) | sama viittaus L4:ään |
| L7 | NIST IR 8354 Digital Investigation Techniques (SFR), PDF | https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8354.pdf | osittain (Executive Summary ja 12 key takeawayta) | November 2022 | ei luettu (PDF:n etulehden lisenssilausetta ei tarkistettu) |
| L8 | NIST DNA Mixtures: A Forensic Science Explainer | https://www.nist.gov/feature-stories/dna-mixtures-forensic-science-explainer | kyllä | sivun päiväystä ei löytynyt tekstistä | ks. L3 (kuvissa "Credit: N. Hanacek/NIST" jne.; kolmannen osapuolen kuvia ei ole oikeutta olettaa vapaiksi) |
| L9 | NIST Human Factors in Forensic Science | https://www.nist.gov/forensic-science/human-factors-forensic-science | kyllä | Created September 20, 2022, Updated April 27, 2026 | ks. L3 |
| L10 | NIST Expert Working Group, Human Factors in Forensic DNA Interpretation | https://www.nist.gov/programs-projects/expert-working-group-human-factors-forensic-dna-interpretation | kyllä | Created October 3, 2022, Updated September 30, 2026 | ks. L3 |
| L11 | NIST IR 8503 Forensic DNA Interpretation and Human Factors, PDF | https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8503.pdf | osittain (abstrakti, sanasto, luku 2.4 kognitiivinen vinouma, hakusanahaut) | May 2024 (hyväksytty 2024-05-01) | etulehdellä viittaus "Copyright, Use, and Licensing Statements" (NIST-sarjan käytäntö); ei omaa lauseketta |
| L12 | NIST Firearm Examination SFR (NISTIR 8353) | https://www.nist.gov/spo/forensic-science-program/firearm-examination-nist-scientific-foundation-review | kyllä (sivu) | Created May 21, 2024, Updated September 30, 2026 | ks. L3. Raportti ei vielä julkaistu: "The draft ... (NISTIR 8353) report will be available on this page once it is released" |
| L13 | Royal Society / RSE: Forensic DNA analysis: a primer for courts, PDF | https://royalsociety.org/-/media/about-us/programmes/science-and-law/royal-society-forensic-dna-analysis-primer-for-courts.pdf | osittain (etulehti, luvut 2.4, 4, liitteet A1-A3 poiminnat; ei kaikkia 40 sivua) | Issued November 2017 | "The text of this work is licensed under Creative Commons Attribution-NonCommercial-ShareAlike CC BY-NC-SA ... creativecommons.org/licenses/by-nc-sa/3.0/ Images are not covered by this license". Huom: NC (ei kaupallinen) ja SA (sama lisenssi) rajoittavat. |
| L14 | UK Forensic Science Regulator -organisaatiosivu | https://www.gov.uk/government/organisations/forensic-science-regulator | kyllä | listaa mm. Statutory code of practice v2, 5 June 2025 | gov.uk-alatunniste: "All content is available under the Open Government Licence v3.0, except where otherwise stated" (OGL-sivua nationalarchives.gov.uk ei voinut avata, ehtoja en ole lukenut) |
| L15 | FSR:n raportti LGC Forensics -DNA-kontaminaatiotapauksesta (sivu) | https://www.gov.uk/government/publications/forensic-science-regulators-report-on-the-dna-contamination-case-at-lgc-forensics | osittain (vain julkaisusivun kuvaus; itse PDF (assets.publishing.service.gov.uk) estetty) | Published 17 October 2012, last updated 3 January 2025 | sama gov.uk OGL v3.0 -lause |
| L16 | FSR Statutory code of practice v2 (sivu) | https://www.gov.uk/government/publications/forensic-science-activities-statutory-code-of-practice-version-2 | osittain (vain kuvaussivu, ei 388-sivuista PDF:ää) | Published 5 June 2025, voimaan 2 October 2025 | sama OGL v3.0 -lause |
| L17 | ENFSI etusivu | https://enfsi.eu/ | osittain (etusivu; lyhyt esittely) | uutisia 2026-10 | tekijänoikeuslausetta ei löytynyt luetusta tekstistä: "ei luettu" |

Ei luettu / ei saatu:
- NAS 2009 "Strengthening Forensic Science in the United States: A Path Forward" (nap.nationalacademies.org/catalog/12589): EI luettu. Pyyntö ohjautuu nationalacademies.org-isännälle, jota proxy ei salli (403); /download/12589 palautti 404-sivun. Tieto raportin sisällöstä tulee vain NIST:n sivulta L2, joka lainaa sitä (ks. periaate 3). NAS-raportin omaa lisenssiä ei luettu.
- PCAST 2016 "Forensic Science in Criminal Courts: Ensuring Scientific Validity of Feature-Comparison Methods": EI luettu. nist.gov-peiliä ei löytynyt (404), whitehouse.gov ja ojp.gov estetty. NIST:n hakusivulla (https://www.nist.gov/search?s=PCAST+forensic+science, luettu) on vain NIST-uutisten ohimennen maininnat. En väitä PCAST:n sisällöstä mitään.
- Keskusrikospoliisin rikostekninen laboratorio, poliisi.fi: EI luettu. Kaikki kokeillut URLit (/keskusrikospoliisi/rikosteknologia, /rikosteknologia, /keskusrikospoliisi, /en/forensic-laboratory) palauttivat HTTP 403 ja Cloudflaren "Just a moment..." -haastesivun.
- Royal Society -projektisivu (royalsociety.org/topics-policy/projects/forensic-dna-analysis/): 404; luin PDF:n suoraan (L13).
- NIJ (nij.ojp.gov), nationalarchives.gov.uk (OGL-ehdot), uni-siegen, brooklyntech: proxy esti.
- NIST-sivut firearms/bitemark-yksittäissivuja, OSAC-materiaali, fire debris: fire debris -SFR:ää ei NIST:n SFR-listassa (L2) ole; listassa on DNA mixture, bitemark, digital evidence (valmiit), firearm, footwear/tire, communicating forensic findings (tulossa).
- ENFSI:n ohjeita (best practice manuals, evaluative reporting guideline) ei luettu.
- Dror yms. kognitiivinen tutkimus: vain NIST IR 8503:n (L11) kuvaus ja viitteet; alkuperäisartikkeleita ei luettu.

## 1. Tiivistelmä menetelmistä (vain luetun perusteella)

### Hyvin perusteltu
- **Yhden henkilön DNA-profiili, hyvä laatu.** L5: laboratorioiden välillä "different laboratories will arrive at the same result" laadukkailla yhden lähteen näytteillä, ja siksi kuulijat luottavat siihen. L13: "When a DNA profile is obtained from one person, the interpretation ... is normally straightforward and provides powerful scientific evidence to either exclude or include an individual as a possible source". L13:n yhteenveto: perustuu validoituun teknologiaan.
- **Digitaalinen todistusaineisto.** L7: yleisjohtopäätös "digital evidence examination rests on a firm foundation based in computer science"; mutta tutkimus rajattiin menetelmien tekniseen pätevyyteen, ei siihen käytetäänkö niitä oikein. 250+ työkalun testaus: useimmat toimivat aiotulla tavalla vain pienin poikkeamin (#4.7). Eheys todennetaan hajautusfunktioilla (hash) (§ yhteenvedon tehtävälista).

### Riippuu tapauksen monimutkaisuudesta
- **DNA-seokset ja hyvin pienet määrät (touch DNA).** L5: ei voi luokitella yksiselitteisesti luotettavaksi tai epäluotettavaksi: "Results cannot be simply categorized as 'reliable' or 'unreliable' without considering context" ja luotettavuus riippuu validoinnista vastaavan monimutkaisuuden näytteillä. L5 Exec. Summary: eri laboratoriot voivat tuottaa laajasti vaihtelevia tuloksia samoille seoksille (useat laboratorioiden välisten vertailujen tulokset). L8: "methods for interpreting DNA mixtures are not inherently reliable or unreliable. Mixtures exist on a spectrum". Rajaa, milloin seos on liian monimutkainen: "there are no established standards for deciding this" (L8).
- Todennäköisyyspohjainen genotyypitys (PGS) on L5:n mukaan "the best available tool" sub-source-tasolla, mutta kelpoisuus on osoitettava validointidatalla, ja ohjelmiston, asetusten ja mallin valinta vaikuttavat tulokseen (L5, L8, L13).

### Kiistanalainen / heikosti perusteltu
- **Purentajäljet (bitemark).** L6 Key Takeaway 1.1: "Forensic bitemark analysis lacks a sufficient scientific foundation because the three key premises of the field are not supported by the data": (1) etuhampaiden kuvion ainutlaatuisuutta yksilötasolla ei ole osoitettu, (2) kuvio ei siirry ihoon tarkasti ja johdonmukaisesti, (3) ei ole osoitettu, että kuvion piirteitä voi analysoida tarkasti poissulkemaan tai ei-poissulkemaan lähde. L6: asiantuntijat eivät välttämättä ole yksimielisiä siitä onko jälki edes purentajälki (#4.5); kadaveritutkimukset voivat yliarvioida tarkkuuden (#4.4); L6 mainitsee, että väitteitä on kumottu DNA-testillä (viittaa Bowers 2006). Huom: L6 rajaa itse, että hammaskarttavertailu vainajan tunnistamiseen on eri asia.
- **Aseen tunnistus (luotien/hylsyjen mikroskooppivertailu).** L12: NIST:n SFR on vielä "forthcoming", raportti julkaisematta; sivu kuvailee tavoitteen arvioida virhesuhteita kirjallisuudesta. En voi väittää tämän menetelmän luotettavuudesta mitään. (Kirjaa: luku "tulossa" päivitetty 2026-09-30.)
- **Muut piirrevertailuun perustuvat (sormenjälki, kengänjäljet):** L2 listaa footwear/tire-SFR:n tulossa olevana ja NIST:n human factors -sivu (L9) viittaa sormenjälkitutkimukseen; sisältöarvioita en lukenut, joten en väitä mitään.

### Virhelähteet (luettu)
- **Kontaminaatio:** DNA:n lisääntyminen vahingossa näytteeseen. L13 (2.4.1): "contaminating DNA may still be observed even with careful precautions". L15: UK-tapaus, jossa henkilö syytettiin raiskauksesta 23.10.2011 laboratoriossa tapahtuneen kontaminaation tuottaman osittaisen DNA-profiilin perusteella; "This was later shown to be an error and the result of contamination during laboratory testing". Tapauksen yksityiskohdat (PDF) luin vain kuvauksen tasolla.
- **Siirtyminen (transfer) ja relevanssi:** L5 #5.1: DNA voi siirtyä pinnalta toiselle toistuvasti, joten relevanssi rikokseen on arvioitava. L8: sormen "secondary transfer" (kädenpuristus -> ovenkahva). L5 #5.4: todennäköisyyssuhde ei kerro miten tai milloin DNA siirtyi. L5 #5.6: tietoaukkoja siirtymisen/säilymisen tiedoissa.
- **Stokastiset ilmiöt:** drop-in, drop-out (L8, L5).
- **Seoksen tulkinta:** alleelit voivat kuulua eri henkilöille: "Just because a person's alleles appear in a mixture does not mean that person contributed to it" (L8, aakkossoppa-vertaus).
- **Kognitiiviset vinoumat:** L11 (2.4): "Two types of cognitive bias are generally applicable to DNA analysis—confirmation bias and contextual bias". Määritelmä: vinouma voi vaikuttaa "without the individual being consciously aware of this influence". Biases "do not necessarily produce error, but they can tilt judgments". Myös tuomarit ja valamiehistö voivat olettaa DNA:n erehtymättömäksi. L11:n sanasto: Linear Sequential Unmasking = analyysi ennen vertailunäytteen näkemistä; Contextual Information Management = tehtävään kuulumattoman tiedon vähentäminen. L13 (A 3.1.1): tutkija tulkitsee ensin rikospaikkanäytteen ja dokumentoi, vasta sitten vertailunäytteen "to reduce the risk of confirmation bias".
- **Todennäköisyyden tulkintavirheet:** L13 kuvaa "prosecutor's fallacy" ja "defence lawyer's fallacy" esimerkillä, jossa osumatodennäköisyys 1/3 miljoonaa; "The probability of guilt or innocence given the DNA profile match is dependent on a wide variety of non-DNA factors".
- **Digitaalinen:** L7 #4.1 palautetut tiedot voivat olla puutteellisia tai yhdistyä väärin; #4.2 hakutyökalut voivat jättää dataa löytämättä; #4.3 tahallinen muokkaus voi olla vaikea havaita; #4.4 virheet ovat systemaattisia, ei satunnaisia, joten virhetaajuus ei ole oikea tapa (error mitigation analysis).
- **Testaus:** L5 #4.4: proficiency-testit keskittyvät yhden lähteen näytteisiin ja yksinkertaisiin kahden henkilön seoksiin, joissa on paljon DNA:ta; tulisi testata matalamääräisiä ja >2 henkilön seoksia.

### Instituutiot (luettu)
- NIST SFR:t (L2): kuvattu prosessi (kirjallisuus, työpaja, luonnos julkiseen kommentointiin, viimeistely); tavoitteet: perustelut, empiirinen näyttö, kyvyt ja rajat, tietoaukot. Taustaksi L2 lainaa NAS:n 2009 raporttia, joka vaati "studies establishing the scientific bases demonstrating the validity of forensic methods" (toissijainen viittaus; alkuperäistä ei luettu), sekä NCFS:n suositusta 2016 ja kongressin rahoitusta vuodesta 2018.
- Britannia: Forensic Science Regulator "ensures that the provision of forensic science services across the criminal justice system is subject to an appropriate regime of scientific quality standards" (L14); laillinen code of practice v2 (L16). Rikosteknisen työn laatukäytäntöjä säädellään lailla (Forensic Science Regulator Act 2021, L16).
- ENFSI (L17): verkosto perustettu 1995 parantamaan tiedonvaihtoa ja laatua; 17 asiantuntijatyöryhmää. Sivun mukaan Euroopan komissio on tunnustanut sen alan organisaationa (en toista sivun sanamuotoa "monopoly" sellaisenaan opetuskäyttöön).
- KRP: ei luettu.

## 2. Opetukselliset periaatteet kurssin kehykseksi (14 kpl)

Jokaisessa lähde ja oma sovellusehdotus. "Perustuu" = luettu; "lisäys" = oma pedagoginen ehdotus, ei lähteen väite.

1. **Havainto, tulkinta, johtopäätös erotetaan.** Perustuu L5 #2.2: profiilin tuottaminen on fysikaalista mittausta, tulkinta vaatii harkintaa, työkaluja ja kokemusta. Lisäys: jokaisessa tehtävässä kolme saraketta (mitä mitattiin / mitä se voisi tarkoittaa / mitä siitä voi päätellä).
2. **Kaikilla menetelmillä on rajat.** L5, L6: "All scientific methods have limits." Kysy aina: mihin tilanteeseen menetelmä on validoitu?
3. **Luotettavuus on aste, ei kyllä/ei.** L5 luku 4: "Reliability is not a yes or no question, but a matter of degree" ja riippuu näytteen monimutkaisuudesta. Esim. sama DNA-menetelmä: selkeä yhden lähteen näyte vs matalan määrän seos (L8).
4. **Validointi tunnetuilla näytteillä (kontrollit ja totuus tiedossa).** L5 #4.1, #4.6: luotettavuuden arvio vaatii empiiristä dataa tunnetuilla näytteillä, jotka vastaavat tapauksen monimutkaisuutta. Lisäys: luokassa "sokkotesti" tunnettujen näytteiden kanssa.
5. **Kontrollit ja kontaminaatio.** L13: kontrollinäytteet ja tarkistukset; L5 #5.3: eliminaatiotietokannat henkilökunnasta. L15: kontaminaatio voi johtaa väärään syytteeseen. Lisäys: nollanäyte-/tyhjänäyte-ajatus kemian kokeista kytkeytyy.
6. **Väärät positiiviset ja negatiiviset.** L8: drop-in (väärä piikki, "väärä positiivinen") ja drop-out (kadonnut piikki, "väärä negatiivinen"). L13: osuman kolme selitystä (lähde, identtinen profiili toisella, virhe/kontaminaatio).
7. **Epävarmuus ilmoitetaan, ei piiloteta.** L5 #5.4: todennäköisyyssuhde pelkkänä lukuna voi johtaa harhaan ilman oletuksia; #2.6: todennäköisyyssuhde "assigned, not measured", ei yhtä oikeaa arvoa; L13: UK:ssa suhteet katkaistaan 1 mrd:iin. Lisäys: "antaisitko tuloksen pyöristettynä vai virherajoin?" on fysiikkalabran vanha tuttu.
8. **Todistearvo ei ole syyllisyys.** L13: "prosecutor's fallacy" ja "defence lawyer's fallacy"; syyllisyyden todennäköisyys riippuu ei-DNA-tekijöistä. L5 #5.5: siirtyminen ei mitätöi DNA-näytön arvoa, mutta arvo riippuu tapauksen olosuhteista.
9. **Kysymystasot: kuka on lähde vs mitä tehtiin.** L5 luku 5 / hierarchy of propositions: sub-source (kenen DNA) vs activity level (miten ja milloin se siihen tuli). L8: "it can't tell you how or when their DNA got there".
10. **Todisteet eivät ole toisistaan riippumattomia: kootaan kokonaisuus.** L8 (Willis): riskiä vähennetään tarkastelemalla näyttöä tapauksen laajemmassa yhteydessä ja muiden todisteiden tukena ("What other types of evidence exist to corroborate the DNA evidence?"). Lisäys: ketjun vahvuus -harjoitus, jossa kaksi todistetta voi johtua samasta (esim. tapahtumapaikan yhteinen kontaminaatio).
11. **Kognitiiviset vinoumat koskevat kaikkia, myös asiantuntijoita.** L11: vinouma voi vaikuttaa tietämättä; tehtävään kuulumaton tieto (kontekstitieto) on hallittava; ensin rikospaikkanäyte, sitten vertailunäyte (L13). Lisäys: luokkakoe, jossa sama kuvio tulkitaan eri taustatiedolla (oma, ei lähteen koe).
12. **Riippumaton tarkastus ja virheistä oppiminen.** L10/L11: EWG suosittelee virheitä oppimisen mahdollisuutena, ei rangaistavana; L2: SFR:ien kommentointikierros. L14: sääntelijä ja laatustandardit. Lisäys: vertaisarvioinnin rooli myös lukion laboratoriossa.
13. **Tieteellinen prosessi korjaa itseään.** L6 #5.1: purentajälkien kritiikkiä esitetty 1960-luvulta ("since at least 1960" lähteen sanoin); L2: NIST toistaa arvioinnit uusimman kirjallisuuden pohjalta. Lisäys: tapaus tutkitaan "mitä oletettiin, mitä testattiin, mitä muutettiin".
14. **Digitaalinen: virheet voivat olla systemaattisia.** L7 #4.4. Soveltuu fysiikkaan: systemaattinen vs satunnainen virhe (kalibrointi) on lukion mittausopin aihe.


## 3. Vapaasti käytettävät materiaalit ja viittaustapa

Vain luettujen lisenssilauseiden perusteella. En ole juristi; kurssin sisällön tekijänoikeus kannattaa tarkistaa opettajan hyväksynnällä.

- **NIST-teknisen sarjan raportit (L5 IR 8351, L6 IR 8352, L7 IR 8354, L11 IR 8503):** L4:n mukaan NIST-työntekijöiden teokset eivät ole Yhdysvalloissa tekijänoikeussuojan alaisia, ja ulkomailla NIST antaa yleisölle "non-exclusive, perpetual, paid-up, royalty-free, worldwide right to reprint works in all formats ... and derivative works". Ehdot: käytä suositeltua viittaustapaa ja lisää "Republished courtesy of the National Institute of Standards and Technology." Varaus: "Some works published by NIST may have been written by third parties and may be subject to copyright". IR 8503:n kirjoittajaryhmä (EWG) on osin NIST:n ulkopuolisia; en tarkistanut, kuuluuko 8503 tähän varaukseen. Käytä sitaatteja lyhyinä ja merkitse lähde; tarkista 8503 ennen laajaa kopiointia.
  - Esimerkkiviittaus (mallina L5:n oma): Butler, J.M., et al. (2024) DNA Mixture Interpretation: A NIST Scientific Foundation Review. NIST IR 8351. https://doi.org/10.6028/NIST.IR.8351. Republished courtesy of the National Institute of Standards and Technology.
  - Muut NIST:n omat viittaukset: Sauerwein K, Butler JM, Reczek KK, Reed C (2023) Bitemark Analysis: A NIST Scientific Foundation Review. NIST IR 8352. https://doi.org/10.6028/NIST.IR.8352. Expert Working Group on Human Factors in Forensic DNA Interpretation (2024) ... NIST IR 8503. https://doi.org/10.6028/NIST.IR.8503.
- **NIST-verkkosivut (L1, L2, L8, L9, L10, L12):** L3: "With the exception of material marked as copyrighted, information presented on NIST sites are considered public information and may be distributed or copied. Use of appropriate byline/photo/image credits is requested." Vaatii tekijä-/kuvamaininnat. Kuvien käyttö: L8:n kuvat on merkitty NIST:n tekijöille tai kolmansille ("Shutterstock" kädenpuristuskuvassa), joten kolmannen osapuolen kuvat jätetään pois ellei erikseen todeta vapaaksi. L8:n päiväystä en löytänyt; viittaukseen käytä käyttöpäivää (2026-12-12).
- **Royal Society / RSE primer (L13):** teksti CC BY-NC-SA (3.0 -lisenssilinkin mukaan): kaupallinen käyttö ei sallittu ja jaettaessa samaa lisenssiä; kuvat eivät kuulu lisenssiin. Soveltuu ei-kaupalliseen opetussivustoon vain jos Kiviruukki-sivusto ja sen lisenssi täyttävät ehdot (SA-vaatimus voi koskea johdannaista sisältöä). Siksi suositus: viittaa ja tiivistä omin sanoin, älä kopioi pitkiä jaksoja. Viittaus: The Royal Society and the Royal Society of Edinburgh (2017) Forensic DNA analysis: a primer for courts. London. ISBN 978-1-78252-301-7.
- **UK FSR -sivut (L14-L16):** gov.uk-alatunniste: "All content is available under the Open Government Licence v3.0, except where otherwise stated". OGL:n ehdot (attribuutio jne.) en ole lukenut (sivu estetty), joten kirjaa vain: lähde + "Contains public sector information licensed under the Open Government Licence v3.0" voidaan käyttää vasta kun ehdot on luettu. Vielä ei suositella.
- **ENFSI (L17), KRP (ei luettu), NAS (ei luettu), PCAST (ei luettu):** lisenssiä ei tiedetä. Älä kopioi sisältöä; viittaa ainoastaan linkillä.

## 4. Mitä lukiolaiselle ei pidä ylikorostaa

- **Ei "forensiikka on epäluotettavaa" -viestiä.** L8: "No" kysymykseen pitäisikö laboratorioiden lopettaa monimutkaisten seosten analyysi; näyttö voi olla "very powerful and reliable"; L5 #5.5: siirtyminen ei mitätöi DNA-todisteen arvoa. Painotus: menetelmät ja tilanteet eroavat, eivät "tiede vs huuhaa".
- **Ei yksittäisiä oikeusjuttuja nimellä tai syyllisyyskysymyksiä.** L5:n kansilehti: raportti ei tarkoita arvostella mitään yksittäistä oikeusprosessia. Käytä anonyymeja tai fiktiivisiä tapauksia; LGC-tapauksessa (L15) on nimetty yksityishenkilö, joten nimeä ei tarvitse käyttää opetuksessa.
- **Ei PGS:n matematiikkaa eikä todennäköisyyssuhteen laskentaa yksityiskohtaisesti.** L5 #2.6 kertoo, että arvo riippuu oletuksista; lukiolle riittää idea ("kuinka paljon todennäköisempi havainto on yhdessä kuin toisessa vaihtoehdossa", L8:n ilmaus), ei Bayes-kaavoja tai tiettyjä ohjelmistoja. Lukion todennäköisyysopin lisäys ok.
- **Ei yksityiskohtaisia sääntelytekstejä (FSR code of practice 388 s., ISO-standardit).** Riittää tieto että laatua valvotaan ja standardeja on (L14, L16).
- **Ei bitemark-tapausta pelkkänä kauhuesimerkkinä.** L6 rajaa itse: hammaskarttavertailu vainajien tunnistuksessa on eri asia; opetus tarvitsee kolme premissiä (ainutlaatuisuus, siirtyminen, tulkittavuus), ei vain "huono menetelmä".
- **Ei aseiden/luotien vertailun tai sormenjälkien luotettavuudesta väitteitä** ennen kuin NIST:n SFR (L12) on julkaistu ja luettu. Ei väitettä PCAST:n tai NAS:n sisällöstä (ei luettu).
- **Älä anna ymmärtää, että tieto on lopullista:** päivämäärät L5 (2024), L11 (2024), L12 (kesken); asiat voivat muuttua.
- **Älä ylikorosta kognitiivista vinoumaa syyttömän "pahana laboratoriona":** L11: vinoumat eivät välttämättä tuota virhettä ja ovat inhimillisiä; painopiste järjestelmässä (kontekstinhallinta, työnkulku), ei yksilön syyllistämisessä.
- **Ei "CSI-efektin" tutkimusväitteitä:** en lukenut niistä mitään tässä kierroksessa (tehtävässä mainittu aihe jäi ilman lähdettä).

## 5. Seuraavat askeleet (jos tarvitaan)
1. Salli nationalacademies.org (NAS), assets.publishing.service.gov.uk (LGC-raportti), nationalarchives.gov.uk (OGL), nij.ojp.gov tai whitehouse.gov/archives.gov (PCAST). poliisi.fi vaatii selainhaasteen (Cloudflare): ei toimi curlilla.
2. Lue NISTIR 8351sup2 (validointidata) ja IR 8503:n luvut 3-5, jos tarvitaan vinouma-/tulkintaharjoituksiin tarkempaa sisältöä.
3. Tarkista IR 8503:n ja IR 8354:n etulehtien lisenssilause erikseen.
