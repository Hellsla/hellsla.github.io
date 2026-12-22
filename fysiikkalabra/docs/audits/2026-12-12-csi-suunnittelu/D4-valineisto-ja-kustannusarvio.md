# D4: Kiviruukki CSI: välineistö- ja kustannusarvio, työlista, turvallisuus ja työvalmistelu

2026-12-12. Suunnitteluasiakirja (vaihe A, työjono 81.0). Ei hyväksytty, ei sitova. Lähteet: `BRIEF.md` kohdat 3–11, 17, 18
ja koordinaattorin rajaukset; `D1-kartoitus.md` osa 5 (Ahjon välineistö). Operaatio Ahjon ratkaisua ei tässä käsitellä.

## 0. Lukuohje ja varaumat
- **Välineistö**: D1 vahvistaa vain sen, että Ahjon laitelista on "tuleva" (`equipment_status: "tuleva"`, ei malleja eikä määriä).
  Jokainen väline alla on **ei vahvistettu**, ellei toisin sanota. Kemian ja biologian käsittelytilaa Ahjossa ei ole vahvistettu.
- **Hinnat**: kaikki hinnat ovat **suuntaa-antavia, vahvistettavia, ei tarjousta** (oma arvio, ei verkkohakua, alv mukana pyöristettynä).
- **Ei lupauksia rahasta**: kaikki summat ovat "suunniteltu / vahvistettava". Mitään hankintaa, rahoitusta tai opintopisteitä ei luvata.
- **Oletus**: 6 tutkimusryhmää × 4 opiskelijaa = 24 opiskelijaa, yksi opettaja, yksi opetusryhmä. Ryhmäkoko 3–4 (6 × 4 tai 8 × 3).
- **Tasot**: **P** = perustoteutus tavalliseen lukioon; **A** = Ahjo Makerspace -laaja; **V** = virtuaalinen/vaihtoehto (selainsimulaatio,
  opettajan demo tai valmis aineisto). Oikeat kokeet ovat ensisijaisia, V täydentää tai korvaa (BRIEF kohta 14).
- Aikaluvut ovat min per 75 min oppitunti: **val** = valmistelu ja ohjeet, **koe** = mittaus, **data** = datan käsittely, **tulk** = tulkinta ja kirjaus.
  Käytännössä noin 5 min menee siirtymiin ja siivoukseen; siksi kokonaissumma on enintään ~70 min.

## 1. Työlista: ehdotettu ydinkoe per aihe
Kuorma: M = matala, K = kohtalainen, H = korkea (kognitiivinen kuorma: uusia käsitteitä + uusi väline + uusi analyysi samalla tunnilla).
Aikaylitysriski: **!** = pieni, **!!** = kohtalainen, **!!!** = suuri. Jokainen koe tuottaa yhden konkreettisen tuloksen tutkintataululle.

### 1.1 Fysiikka (8 oppituntia, CSI.02–CSI.05)
| Aihe | Ydinkoe | Taso P | Taso A | Taso V | Aika (val/koe/data/tulk) | Kuorma, riski | Ydin/valinn. |
|---|---|---|---|---|---|---|---|
| Lämpöjäljet, jäähtymiskäyrä (CSI.03, 2 t) | Kuuman veden (tai lämmitetyn kappaleen) jäähtyminen, T(t) 20–30 min, sovitus $T=T_{ymp}+(T_0-T_{ymp})e^{-t/\tau}$ | lämpömittari + kello, lukema 1 min välein, taulukkolaskenta | lämpötilalogger/anturi (Vernier tai micro:bit/Pi + anturi), lämpökamerakuva kappaleesta | selainsimulaatio (uusi malli, ks. D1 §2.2) tai valmis esimerkkidata | 10/25/20/15 (tunti 1: mittaus alkaa heti, jäähtyminen kestää) | K; **!!** (jäähtyminen on hidas, tauko täytetään datalla) | ydin; kaksivaiheinen malli ja ympäristökorjaus valinn. |
| Mekaniikka ja rekonstruointi (CSI.02, 2 t) | Kitkakerroin $\mu$ kaltevalta tasolta tai vetämällä; jarrutusmatka–nopeus $v=\sqrt{2\mu g s}$; dynamiikkavaunujen törmäys (liikemäärä) | dynamiikkavaunut, kiskot/lauta, mittanauha, kännykkävideo | videoanalyysi (Tracker / Graphical Analysis), valoportit tai liikeanturi | fy4-10/fy4-11-simulaatiot ja valmis video | 10/25/25/15 | K–H (videoanalyysi on uusi työkalu); **!!** | ydin; videoanalyysi P:ssä valinn. |
| Akustiikka (CSI.04, 2 t) | Äänitallenteen taajuusspektri: oma referenssiääni vs. tuntematon tallenne (perustaajuus, harmoniset) | kännykän äänityssovellus + selaimen/Audacity-spektri, virityshaarukka | mikrofoni + Python (FFT), Audacity, micro:bit/Pi-mikrofoni | selainpohjainen spektrianalysaattori (ei vahvistettu, ei vielä repossa) tai valmiit kuvat | 10/20/25/20 | H (Fourier-periaate uusi); **!!!** | ydin: spektri ja harmoniset; spektrogrammi ja Python valinn. |
| Optiikka (CSI.05, 2 t) | Taitekerroin (Snellin laki tai kokonaisheijastuksen rajakulma) ja polarisaatiotesti kahdelle läpinäkyvälle näytteelle | laser/kynälaser, puoliympyrälasi/vesiastia, polarisaatiokalvo, kulmamitta | digitaalinen mikroskooppi, spektrometri, 3D-tulostettu kulmateline | fy7-10…15-simulaatiot (valmiina, D1 §2.2) | 10/25/20/15 | K; **!** | ydin: taitekerroin; polarisaatio valinn. (rajattu määrä kokeita, BRIEF kohta 7) |

### 1.2 Kemia (6 oppituntia, CSI.06–CSI.08) ja vesinäyte
| Aihe | Ydinkoe | Taso P | Taso A | Taso V | Aika (val/koe/data/tulk) | Kuorma, riski | Ydin/valinn. |
|---|---|---|---|---|---|---|---|
| Tuntemattomat turvalliset aineet (CSI.06, 2 t) | Systemaattinen analyysi: liukoisuus, pH (indikaattoripaperi/punakaali), johtavuus, tunnistusreaktiot (esim. jodi–tärkkelys, hapon ja sooda kupliminen); kontrolli- ja vertailunäytteet | liukoisuus, pH-paperi, tippa-/lusikkatestit, käsin kirjattu päätöspuu | digitaalinen johtavuus- ja pH-anturi (Vernier/micro:bit, ei vahvistettu) | tuntemattomien analyysiohjelma (puuttuu, D1 §2.2) tai opettajan valmis tulostaulukko | 10/30/15/20 | K; **!!** (monta pientä testiä × 6 ryhmää) | ydin |
| Paperikromatografia, mustenäytteet (CSI.07, 2 t) | Mustekynien ja ruokavärien erotus; $R_f$ kahdelle liuottimelle (vesi, vesi–etanoli/suolavesi); toistettavuus (3 ajoa) | suodatinpaperi/kahvinsuodatin, lasit, mustekynät (vesipohjaiset), viivain | digitaalinen valokuvaus + pikselimittaus (ImageJ/Tracker) | valmiit kromatogrammikuvat mittaukseen (kromatografiasimulaatio puuttuu, D1 §2.2) | 10/30/20/15 (eluutio 15–20 min, tauko täytetään mittauksilla) | M–K; **!!** | ydin; ohutlevy valinn. |
| Spektrofotometria, kalibrointisuora (CSI.08, 2 t) | Ruokavärin laimennussarja (5 pitoisuutta), absorbanssi $A=\varepsilon c\ell$, kalibrointisuora ja tuntemattoman pitoisuus | kolorimetri tai LED + valoanturi -laite ja kyvetit; ilman niitä: valokuvapohjainen värintoisto (vertailu) | älypuhelin-/micro:bit-/Pi-spektrometri (oma rakennus, 3D-tulostettu runko), kaupallinen spektrometri | selainkalibrointi (puuttuu) tai valmis datasarja | 10/25/25/15 | H (pitoisuus, absorbanssi, suoran sovitus); **!!!** | ydin; absorptiospektri ja oma spektrometri valinn. |
| Vesinäyte (valinn. osa CSI.06/08:aa) | Kahden vesinäytteen johtavuus, pH ja kovuus (kovuustestiliuska) | liuskatestit, johtavuusmittari | digitaaliset anturit | valmis taulukko | 5/15/10/10 | M; **!** | valinnainen |

### 1.3 Biologia (6 oppituntia, CSI.09–CSI.11)
| Aihe | Ydinkoe | Taso P | Taso A | Taso V | Aika (val/koe/data/tulk) | Kuorma, riski | Ydin/valinn. |
|---|---|---|---|---|---|---|---|
| Mikroskopia ja kuidut (CSI.09, 2 t) | Luonnon- ja synteettisten kuitujen vertailu; halkaisijan mittaus mikrometrillä (okulaarimikrometri, kalibroitu objektilasi) | valomikroskoopit, kuitunäytteet (puuvilla, villa, pellava, polyesteri, nailon), objektilasit | digitaalinen mikroskooppi, kalibroitu kuva-analyysi, 3D-tulostettu telineet | virtuaalimikroskooppi (puuttuu) tai valmiit mikrokuvat mittakaavapalkein | 10/30/20/15 | H (mikroskoopin käyttö + kalibrointi); **!!!** | ydin: mittaus, vähintään 20 kuitua/näyte |
| Kasvin DNA:n eristys (CSI.10 osa 1, 1 t) | DNA:n eristys kiivistä, banaanista tai sipulista (pesuaine, suola, kylmä etanoli) | ruokatarvikkeet, ruokasuola, astianpesuaine, kylmä (pakastettu) etanoli/denaturoitu alkoholi, kahvinsuodatin, lasit | sama; mikroskooppikuva kuiturakenteesta | opettajan video tai kuvasarja | 10/25/10/15 | M; **!!** (etanolin jäähtyminen, sakan odotus) | ydin (yksi näyte per ryhmä) |
| Keinotekoinen DNA-profiili, elektroforeesi (CSI.10 osa 2, 1 t) | Keinotekoisten (kuvitteellisten henkilöiden) DNA-profiilien vertailu; fragmenttikoon arvio logaritmisella asteikolla; väärän positiivisen tulkinta | tulostetut/valmiiksi väritetyt "geelit" (väriaineseos geelilevyllä tai agarilla ruokavärein) | ruokavärielektroforeesi agar-geelillä (ei vahvistettu, 9–12 V) | geelielektroforeesisimulaatio (puuttuu, D1 §2.2) | 10/25/20/20 | H (tilasto + molekyylikoko); **!!!** | ydin: vertailu simulaationa; oikea geeli valinn. |
| Siitepöly ja kasvinosat (CSI.11, 2 t) | Siitepölyrakeiden ja kasvinosien tunnistus säilötyistä preparaateista; koko mitattuna, lajin tunnistus avaimella; edustavuus ja kontaminaatio | valmiit säilötyt preparaatit, valomikroskooppi, tunnistusavain | digitaalinen mikroskooppi, otoskoko ja jakauma Pythonilla | virtuaalinäytteet (puuttuu) | 10/30/20/15 | K; **!!** | ydin; ekologinen vertailu valinn. |
| Entsyymi- tai hiivakoe (valinn.) | Lämpötilariippuvuus: hiivan kaasuntuotto (vaahto/ilmapallo) tai katalaasi (perunaraaste + vetyperoksidi, ks. 4.7) eri lämpötiloissa | lämminvesikylpy, mittalasit, kello | kaasuanturi/paineanturi | valmis datasarja | 10/30/20/10 | K; **!!** | valinnainen; vetyperoksidi (3 %) vain opettajan harkinnalla |

### 1.4 Yhteiset tunnit (3 t, CSI.01 ja CSI.12)
Ei omaa välineistöä: tulostetut todistusaineistokortit, 2D-pohjapiirros, tutkintataulu (paperi/selain), tutkimuspäiväkirja. Kuorma M–K; riski **!!** (tutkintataulun täyttö ja asiantuntijalausunto vievät yleensä enemmän aikaa kuin suunnitellaan: varaa koko CSI.12:n 2 t).

### 1.5 Realistisuushuomiot
- Tunnin kaikkiin neljään osaan (val/koe/data/tulk) ei mahdu yhtä aikaa uusi väline ja uusi analyysi: jokaisella tunnilla **enintään yksi uusi väline tai yksi uusi analyysitapa**.
- Ensimmäisellä tunnilla ryhmän jokaiselle jäsenelle annetaan oma tehtävä (mittaaja, kirjaaja, analysoija, tarkistaja), roolit kiertävät; yksilöllinen osaaminen näkyy päiväkirjassa.
- Toisto: jokainen koe tehdään **kolmesti** (toistettavuus, epävarmuus); tämä on osa aikaa, ei lisää.
- Kaikki P-toteutukset toimivat ilman Ahjon välineitä; A on laajennus, ei esivaatimus. Aikaa ylittävät osat siirretään kotitehtäviksi vain analyysistä, ei mittauksesta.

## 2. Välineistö- ja tarvikeluettelo
### 2.1 Tarkistuslista: "tarkista koulun nykyinen välineistö" (kaikki **ei vahvistettu**)
| Väline | Käyttö | Tarve (P) | Tarve (A) | Vahvistus (koulu täyttää) |
|---|---|---|---|---|
| Valomikroskoopit (okulaarimikrometri?) | CSI.09, CSI.11 | 6 (1 per ryhmä), 3 jos jaetaan | 6 + digitaalinen | ei vahvistettu, [ ] |
| Digitaaliset mikroskoopit (USB) | CSI.05, 09, 11 | – | 2–6 | ei vahvistettu, [ ] |
| Lämpökamera | CSI.03 | – | 1–2 | ei vahvistettu (D1: erottelukyky tarkistettava), [ ] |
| Vernier-anturit (lämpötila, pH, johtavuus, Go Direct) | CSI.03, 06, 08 | – | 6 sarjaa | ei vahvistettu (D1: Ahjo ei listaa), [ ] |
| micro:bit | anturit, datan keruu, spektrometri | – | 6–12 | Ahjon lista: "tuleva", ei vahvistettu, [ ] |
| Raspberry Pi | spektri (Python), mikroskooppi | – | 2–6 | tuleva, ei vahvistettu, [ ] |
| Spektrometri/spektroskooppi tai kolorimetri | CSI.08 | 1–2 (opettajan demo) | 6 (oma rakennus) | ei vahvistettu, [ ] |
| 3D-tulostin | telineet, mittavälineet | – | 1–2 | Ahjon lista: "tuleva", ei vahvistettu, [ ] |
| Dynamiikkavaunut ja kiskot | CSI.02 | 6 | 6 + valoportit | ei vahvistettu, [ ] |
| Äänitys (kännykkä, mikrofoni, Audacity) | CSI.04 | opiskelijoiden omat laitteet | mikrofoni + Pi | ei vahvistettu, [ ] |
| Laser/polarisaatiokalvot | CSI.05 | 6 | 6 | ei vahvistettu, [ ] |
| Kemian luokka, vetokaappi, käsienpesu, silmähuuhde | CSI.06–08, 10 | tarvitaan | tarvitaan | **Ahjossa ei vahvistettu**; kemian/biologian käsittely vaatii koulun oman tilan, [ ] |
| Jääkaappi, pakastin, vaaka (0,1 g), mittalasit | CSI.07, 08, 10 | tarvitaan | tarvitaan | ei vahvistettu, [ ] |

### 2.2 Yleisvälineet (per 6 ryhmää, ellei toisin mainita)
Lämpömittarit (6), sekuntikello/kännykkä (oma), mittanauha ja viivain, kalibrointiin tarkka viivain, taulukkolaskenta (GA Pro/Calc/Sheets, vrt. FY10 TVT-ohjeet), tietokone/tabletti (1 per ryhmä), lasikuppeja ja dekantterit (6 × 4), pipetit (1 mL pastööri, 6 × 3), mittalasit, kyvetit tai kirkkaat PET-kyvetit, lasitikut, laboratoriotakit (lainattavia), suojalasit (24 + opettaja), kertakäyttökäsineet (nitriili), pinseteillä ja objektilasit/peitinlasit, etiketit ja vedenkestävä tussi, valokuvausteline (kännykkä), tulostettavat todistusaineistokortit ja tutkimusvihko, kylmälaukku/jääpussit.

### 2.3 Kulutustarvikkeet (turvalliset mallinäytteet)
| Ryhmä | Tarvikkeet | Huomio |
|---|---|---|
| Ruoka-aineet (CSI.06) | ruokasoodi, ruokasuola, sokeri, tärkkelys, sitruunahappo, ruokaetikka, jauhot | vain elintarvikelaatu; etiketöidään koodein |
| Kemikaalit (turvalliset) | punakaali-indikaattori, universaali-indikaattoripaperi, jodiliuos (laimea, vain opettajan käyttöön), denaturoitu alkoholi (kromatografia, DNA) | etanoli syttyvä: pieni määrä, ei avotulta |
| Värit ja musteet (CSI.07, 08) | ruokavärit (4 väriä), vesipohjaiset mustekynät (8–10 merkkiä), suodatinpaperi | |
| Kuidut (CSI.09) | puuvilla, villa, pellava, silkki, polyesteri, nailon, hiuskuitu (kuvitteellinen tapaus: ei oikeaa henkilöä) | opiskelijoiden omia hiuksia ei käytetä tunnistamattomina näytteinä |
| Kasvimateriaali (CSI.10, 11) | kiivi, banaani, sipuli, havu/lehtinäytteet | allergiat huomioitava (4.6) |
| Säilötyt preparaatit (CSI.09, 11) | valmiit siitepöly-, kuitu- ja kasvinosapreparaatit (oppilaitostoimittajat) | kuvaavat oikeaa siitepölyä säilöttynä, ei elävää |
| Geeli (valinn.) | agar-jauhe (ruoka), ruokavärit, ravintosuola | ei etidiumbromidia eikä muita värjäysaineita |
| Muu | hiiva, sokeri, perunat, ilmapallot, kahvinsuodattimet | |

## 3. Kustannusarvio kolmena skenaariona
Kaikki luvut **suuntaa-antavia, vahvistettavia, ei tarjousta**; "ei lupauksia rahasta": kaikki on **suunniteltu / vahvistettava**. Oletus: 6 ryhmää × 4 hlö = 24 opiskelijaa. Kustannus = kertakustannus (hankinta) + vuosittainen kulutus (tarvikkeet per lukuvuosi kerralle 24 opiskelijalle). Hinnat sisältävät alv:n pyöristettynä.

### 3.1 Yksikköhinnat (suuntaa-antavat haarukat)
| Nimike | Hinta (€) | Huomio |
|---|---|---|
| Valomikroskooppi (opetuskäyttö) | 250–700 | ei vahvistettu, voi olla jo koulussa |
| Digitaalinen USB-mikroskooppi | 40–200 | |
| Lämpökamera (esim. kännykkälisäosa / pieni opetuskäyttö) | 250–1 500 | erottelukyky tarkistettava |
| Vernier-lämpötila-anturi | 40–70 | hinta vaihtelee |
| Vernier-pH-anturi / johtavuusanturi | 80–160 | |
| Vernier Go Direct -anturit (kukin) | 100–250 | |
| Dynamiikkavaunu (per kpl) ja kisko | 50–150 + 100–300 | 2 vaunua per ryhmä |
| micro:bit V2 (per kpl) | 20–25 | |
| Raspberry Pi 4/5 + tarvikkeet | 80–150 | |
| Spektrometri (opetus, USB) tai kolorimetri | 150–1 000 | oma rakennus 60–120 € per laite |
| 3D-tulostin (opetuskäyttö) | 300–1 200 | filamentti 20–30 €/rulla |
| Laser + polarisaatiokalvot | 15–40 + 5–15 | |
| Säilötyt preparaatit (sarja) | 40–150 per sarja | |
| Suojalasit / takki / käsineet | 3–8 / 15–30 / 8–12 per laatikko | |
| Vuosittaiset kulutustarvikkeet per ryhmä | 15–45 | ks. 3.2 |

### 3.2 Skenaariot
**Minimi: olemassa olevalla välineistöllä** (oletus: koulussa on jo mikroskoopit, lämpömittarit, dynamiikkavaunut; ei vahvistettu).
| Erä | Kertakustannus (€) | Vuosittainen (€) |
|---|---|---|
| Valmiit preparaatit ja kuitunäytteet (1 sarja per 3 ryhmää) | 80–300 | 20–60 (täydennys) |
| Kulutustarvikkeet (ruoka-aineet, värit, paperi, etanoli, indikaattorit) | 0 | 90–270 (6 × 15–45) |
| Suojavarusteet (jos ei ole) | 100–250 | 20–50 |
| Opettajan valmistelu ja tulostus | 0 | 20–40 |
| **Yhteensä** | **n. 180–550** | **n. 150–420** |

**Perus (P: tavalliseen lukioon):** minimi + puuttuvat peruslaitteet.
| Erä | Kertakustannus (€) | Vuosittainen (€) |
|---|---|---|
| Mikroskoopit (jos 3–6 puuttuu) | 750–4 200 | – |
| Kolorimetri tai LED-valoanturi-laite (2–3) | 150–600 | – |
| Dynamiikkavaunut/kiskot (jos puuttuvat), laser, polarisaatio | 600–1 800 | – |
| Preparaatit, kuidut, kemikaalit, kulutus | 150–400 | 150–450 |
| Suojavarusteet ja jätehuolto (astiat, etiketit) | 150–300 | 40–80 |
| **Yhteensä (jos kaikki puuttuu)** | **n. 1 800–7 300** | **n. 190–530** |

**Ahjo-laaja (A):** perus + Ahjon laajemmat välineet.
| Erä | Kertakustannus (€) | Vuosittainen (€) |
|---|---|---|
| Perus (yllä) | 1 800–7 300 | 190–530 |
| Vernier/Go Direct tai vastaava anturisarja (6) | 1 000–2 500 | – |
| micro:bit (12) + Raspberry Pi (3–6) + lisätarvikkeet | 400–1 100 | – |
| Digitaalinen mikroskooppi (3–6), lämpökamera (1) | 400–2 700 | – |
| Spektrometrin oma rakennus (6) tai kaupallinen (1–2) | 400–1 000 | – |
| 3D-tulostin + filamentti | 300–1 200 | 40–100 |
| Elektroforeesilaite tai oma rakennus (agar) | 150–800 | 40–80 |
| **Yhteensä** | **n. 4 500–16 600** | **n. 270–710** |
Huom: Ahjon laitelista on "tuleva" (D1 §5); osa A:n rivistä saattaa tulla Ahjon omista hankinnoista, jolloin ne eivät kuulu CSI:n kustannuksiin. Tämä on avoin kysymys, ei lupaus.

### 3.3 Per opiskelija ja per ryhmä
Kulutus per ryhmä (6 ryhmää): n. 25–75 €/lukuvuosi (kaikki ainekokeet); per opiskelija n. 6–20 €/lukuvuosi. Kertakustannus jakautuu useille lukuvuosille; laitteiden käyttöikä (mikroskoopit, anturit) 5–10 v oletuksella; ei laskettu poistoja.

## 4. Turvallisuus
**Tila: valmisteilla / koulun vastuuhenkilön hyväksyttävä.** Tämä asiakirja ei ole turvallisuusohje eikä korvaa koulun laboratorioturvallisuusohjeita. Ahjon turvallisuusaiheet pysyvät "valmisteilla", kunnes koulun vastuuhenkilöt hyväksyvät ne (`CLAUDE.md`). CSI vaatisi omia turva-aiheita (kemikaalit, biologinen materiaali); niiden hyväksyjä on ei vahvistettu.

### 4.1 Periaatteet
Jokaisella työtunnilla: opettaja läsnä, työohje luettu ennen kokeen aloitusta, suojalasit kemiakokeissa, käsienpesu lopuksi, ei syömistä eikä juomista työtilassa, ei maistamista, ei hajun suoraa haistelua (huiskuta), merkitse kaikki astiat, pienet määrät, ensiapuvälineet ja silmähuuhde näkyvillä. Tulenkäsittelyä ei ole ydinkokeissa.

### 4.2 Mitä EI tehdä (ehdoton)
- Ei vaarallisia aineita (ei vahvoja happoja/emäksiä, ei myrkyllisiä, ei syttyviä muuta kuin pieni määrä etanolia, ei oikeita huumausaineita tai räjähteitä).
- **Ei opiskelijoiden DNA:ta eikä geneettistä tietoa** (ei omia, ei sukulaisten, ei sylkinäytteitä); vain kasvin DNA ja **keinotekoiset DNA-profiilit**.
- Ei bakteeriviljelmiä eikä mikro-organismien kasvatusta (hiivakoe on elintarvikehiivaa, ei viljelmää).
- Ei veri-, sylki-, virtsa- eikä muita ruumiinnestenäytteitä; ei sormenjälkien keräämistä oikeilta ihmisiltä (sormenjäljet vain kuvitteellisina tai valmiina kuvina).
- Ei oikeita henkilöitä tai tunnistettavia tietoja; ei kasvokuvia; ei opiskelijatietojen keräystä, tilejä tai seurantaa (Never-lista).

### 4.3 Suojavarusteet
Suojalasit (kaikille, kaikissa kemian ja DNA-kokeissa), nitriilikäsineet (kemikaalit, DNA, siitepöly), laboratoriotakki tai esiliina, tarvittaessa pitkät hiukset sidottuna. Hengityssuojaimia ei käytetä; jauheet (jauhot, tärkkelys) käsitellään pienin määrin.

### 4.4 Jätehuolto
Elintarvikelaatuiset vesiliuokset viemäriin runsaan veden kanssa; etanolijätteet keräysastiaan (ei viemäriin isoja määriä); biologinen kasvimateriaali biojätteeseen; kuitu- ja paperijätteet sekajätteeseen; lasi- ja pistävä jäte erikseen. Koulun jäteohje määrää; ei vahvistettu.

### 4.5 Kemikaalien varastointi
Lukittava kaappi, kemikaalit etiketöitynä (nimi, päiväys, vaara-merkinnät); etanoli syttyvien kaappiin; ruoka-aineet erillään ("ei syötäväksi" -etiketti); varasto opettajan hallinnassa; käyttöturvallisuustiedotteet (KTT) saatavilla; ei Ahjossa ellei koulu erikseen hyväksy (ei vahvistettu).

### 4.6 Allergiat ja ruoka-aineet
Kysy allergioista ennen kurssia (opettaja, ei keräystä järjestelmään): kasvimateriaali (kiivi, banaani, sipuli), siitepöly (preparaatit ovat säilöttyjä, mutta elävä kasvimateriaali ja kuivatut kasvit voivat aiheuttaa oireita), pähkinät/gluteeni (jauhot), lateksi (käsineet, käytä nitriiliä). Vaihtoehto: korvaava näyte tai virtuaalinen toteutus (V).

### 4.7 Muut turvakohdat
Vetyperoksidi (3 %) vain tarvittaessa, opettajan jakamana. Laser: luokka 1–2, ei suoraan silmään, kynälaser ei käy ilman valvontaa. Sähkö (elektroforeesi, jos käytetään): vain turvajännite (≤ 12 V), vettä ja sähköä ei sekoiteta ilman opettajan hyväksyntää. 3D-tulostin ja juotos: Ahjon turvaohjeet (valmisteilla). Käsittelyssä lasi ja neulat: ei teräviä esineitä. Tapahtumapaikka ja "rikospaikka": kuvitteellinen, ei oikeita vaarallisia asioita.

### 4.8 Tietosuoja (kuvitteelliset henkilöt)
Kaikki tapauksen henkilöt, lausunnot ja DNA/sormenjälkiprofiilit ovat keksittyjä; ei oikeita nimiä, kuvia tai henkilötietoja. Kuvissa ei tunnistettavia henkilöitä. Mikrofoni- ja kamerakäyttö vain paikallisesti, ilman tallennusta ja lähetystä (D1 §6, Ahjo 79 -rajaus); jokaisesta erillinen opettajan lupa.

## 5. Työvalmistelu opettajalle
| Vaihe | Aika (opettaja) | Milloin / kuinka usein |
|---|---|---|
| Välineistön tarkistus (lista 2.1), puuttuvien hankinta-aloite | 2–4 h | kerran ennen kurssia; päivitys vuosittain |
| Turvallisuuskatsaus koulun vastuuhenkilön kanssa | 1–2 h | ennen kurssia; vuosittain |
| Tulostus: todistusaineistokortit, työohjeet, tutkimusvihot | 2–3 h | kerran / uusittaessa |
| Mallinäytteiden valmistus (etiketöidyt, koodatut tuntemattomat, kuidut, kromatografiapaperit) | 3–5 h | kerran ennen kurssia, sitten 1–2 h/kerta täydennys |
| Jaksokohtainen valmistelu (kokeiden pilotointi, vertailunäytteet, vastaukset) | 30–60 min/oppitunti | ennen jokaista työtuntia; yhteensä n. 8–12 h per lukukausi |
| Lavastus: rikospaikan pohjapiirros, kortit, esineet esillä, ryhmäjako | 1–2 h | ennen CSI.01:tä; pieni päivitys ennen CSI.12:ta |
| Ryhmäkohtaiset näytesarjat (6 × sama sarja, merkinnät eri) | 1–2 h | ennen kutakin kemia/biologiatuntia |
| Siivous ja jätteiden vienti | 15–30 min/kerta | jokaisen työtunnin jälkeen |
Arvio yhteensä: ensimmäinen toteutus n. 25–40 h, toistuvat vuodet n. 12–20 h (ei vahvistettu; vaihtelee välineistöstä). Valmistelu pitää olla opettajan ajankäytössä; **ei lupauksia työaikaresursseista**.
Lavastus: lavasteet ovat esineitä (todistekortit, kuitukapselit, mustelaput), ei oikeaa rikospaikkaa; ratkaisuavain ei ole opiskelijoiden materiaalissa (BRIEF kohta 17) eikä tässä asiakirjassa.

## 6. Riskitaulukko
| Riski | Todennäköisyys | Vaikutus | Hallinta |
|---|---|---|---|
| Välineistöä ei ole (mikroskoopit, anturit, spektrometri) | korkea (ei vahvistettu) | kokeet eivät toteudu | P-taso aina mahdollinen; V-vaihtoehto; tarkistuslista 2.1 ennen suunnittelua |
| Ahjon laitteet viivästyvät ("tuleva") | korkea | A-taso ei käytössä | Älä riippu A:sta; suunnittele P ensin |
| Aikaylitys (liian monta mittausta/tunti) | korkea | kokeita jää kesken | enintään yksi uusi väline per tunti; toisto 3×; analyysi kotona |
| Kognitiivinen ylikuorma (uusi väline + analyysi + tulkinta) | kohtalainen | opiskelijat eksyvät | ohjatut vaiheet, roolit, valmiit datapohjat; ydin vs. valinnainen |
| Kemikaalin väärinkäyttö tai vahinko | matala | vamma | vain turvalliset aineet; suojavarusteet; opettaja valvoo; varastointi lukittuna |
| Allergiat (kasvit, siitepöly, lateksi) | kohtalainen | oireet | allergiakysely, nitriilikäsineet, korvaava näyte (V) |
| Biologisen materiaalin hygienia | matala | tartunta/haju | ei ruumiinnesteitä eikä viljelmiä; kasvimateriaali biojätteeseen; käsienpesu |
| Opiskelijan DNA tai geenitieto päätyy käyttöön | matala | tietosuoja | **ei missään tapauksessa**; vain keinotekoiset profiilit; opettajan valvonta |
| Tulosten epävarmuus (mittaus epäonnistuu) | korkea | tapaus jää auki | varalla valmis esimerkkidata (V), tulos voi jäädä epävarmaksi (BRIEF kohta 5) |
| Kustannukset ylittävät budjetin | kohtalainen | kurssi supistuu | kolme skenaariota; ei lupauksia; vahvistettava rahoittajalta |
| Kemian ja biologian pätevyys (opettajan oma ala) | kohtalainen | virheet menetelmissä | aineenopettajien katselmointi (D1 §7 kysymys 7); laboratorioturvallisuuskatselmoija |
| Hinta- ja saatavuustiedot vanhenevat | korkea | arvio väärä | kaikki suuntaa-antavia; päivitettävä ennen hankintaa |
| Turvallisuusohjeita ei ole hyväksytty | korkea | käyttöönotto estyy | tila "valmisteilla"; ei toteuteta ennen koulun hyväksyntää |
| Näytteiden vaurioituminen ja kontaminaatio | kohtalainen | tulokset epäluotettavia | kontrollinäytteet; varanäytteet; etiketöinti; sama prosessi kaikille |
| Mikrofoni/kamera tietosuoja | matala | tietosuojarikkomus | vain paikallisesti; ei tallennusta; erillinen lupa |

## 7. Avoimet kysymykset (vahvistettava ennen Pilotti-vaihetta)
1. Mitä välineitä koululla ja Ahjossa todella on (lista 2.1)? Kemian/biologian tila Ahjossa?
2. Kuka koulussa hyväksyy CSI:n turvaohjeet ja jätehuollon?
3. Mikä on rahoituslähde ja kuka päättää hankinnoista (ei lupauksia)?
4. Pilotin kolme lukua (FY lämpöjäljet, KE kromatografia, BI kuidut) tarvitsevat vain: lämpömittarin, kellon/GA, suodatinpaperin, ruokavärit, mikroskoopit ja kuitunäytteet; ne kannattaa tarkistaa ensin.
