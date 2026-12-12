# A1. Benchmarking (Kiviruukki CSI, vaihe 81.0): tila KESKEN, lähteitä ei saatu luettua

Päiväys 2026-12-12. **Yhtään benchmarking-lähdettä ei saatu luettua**: WebFetch epäonnistui kaikilla yritetyillä isännillä
(`getaddrinfo ENOTFOUND`, isäntä ei kuulu istunnon sallittuihin verkkotunnuksiin). WebSearch toimi, mutta se palauttaa vain
otsikot, osoitteet ja hakukoneen tiivistelmän; se ei ole sivun lukemista. Tässä ei siksi väitetä mitään lähteiden sisällöstä,
ajantasaisuudesta, tieteellisestä pätevyydestä tai käyttöoikeuksista. Alla olevat hakutiivistelmät on merkitty
vahvistamattomiksi.

## Tarvittavat sallittavat isännät (koordinaattorille, opettajan päätettäväksi)
Vähimmäislista: `vernier.com` (www, turbo), `edu.rsc.org`, `dundee.ac.uk`, `nsta.org`, `nist.gov` (www) ja `nvlpubs.nist.gov`,
`nap.nationalacademies.org`, `obamawhitehouse.archives.gov`, `royalsociety.org`, `gov.uk`, `poliisi.fi`, `enfsi.eu`,
`ksyk.fi`, `opinkirjo.fi`, `aalto.fi`, `jyx.jyu.fi`. Kokeilematta (oletettavasti estettyjä): `brooklyntech.org`,
`uni-siegen.de`, `carolina.com`, `bio-rad.com`, `aafs.org`, `oercommons.org`, `ck12.org`, `theseus.fi`, LUMA-keskusten sivut.
Kun isännät on sallittu, benchmarking ajetaan uudelleen ja tämä tiedosto korvataan luetuilla tuloksilla (työjono 81.0 PR a:n jatko).

## Mitä hakutuloksista voi korkeintaan sanoa (ei luettu, vahvistamaton)
- Kulosaaren yhteiskoulun ja Lauttasaaren yhteiskoulun CSI-/rikostekniikkajaksoja ei löytynyt haulla; niiden olemassaoloa ei voi vahvistaa. Kulosaaren lukion opetussuunnitelma-PDF (`ksyk.fi`) voisi sisältää jakson.
- "International Forensic Science STEAM Project", Brooklyn Techin Forensic Science -kurssi ja Siegenin Forensics-materiaali eivät löytyneet hauilla.
- Hakutiivistelmien mukaan olemassa on ainakin: Opinkirjon teemakokonaisuus "Rikosetsivät" (6 tuntia), Aalto Juniorin "Rikos Aalto-yliopistossa" (kemiallinen luminesenssi, paperikromatografia), JYU:n pro gradu rikospaikasta kemian opetuksen kontekstina, RSC:n Chemistry at the Crime Scene (ikäryhmä 11–14 v), Dundeen Crime Lab Chemistry (10–13 v), Vernierin Forensics with Vernier ja Forensic Chemistry Experiments (skenaario + anturimittaus). Näiden kohdalla ikäryhmä viittaa siihen, että suurin osa aineistosta on lukiota alempaa ja vaatisi syventämistä (kvantitatiivinen Rf, virhearvio).
- NIST IR 8351 (DNA mixture interpretation) on hakutiivistelmän mukaan julkaistu lopullisena joulukuussa 2024; sisältöä ei luettu.

## Lähdetaulukot (yritetyt osoitteet ja tila)

### Osa: bench1-suomi
| Lähde | URL (yritetty) | Luettu? | Huomiot |
|---|---|---|---|
| (1) Kulosaaren yhteiskoulu, rikostekninen tutkinta | https://ksyk.fi/wp-content/uploads/2024/10/US-Kulosaaren-yhteiskoulun-lukion-opetussuunnitelma-2021-1.10.2024.pdf (löytyi haussa, tiedoston nimen mukaan päivätty 1.10.2024) | EI. WebFetch: ENOTFOUND, ksyk.fi estetty. | Haku ei löytänyt mainintaa rikostekniikkajaksosta. Opetussuunnitelma-PDF voisi sisältää sen, mutta sitä ei voitu tarkistaa. Jakson olemassaoloa ei voi vahvistaa. |
| (2) Lauttasaaren yhteiskoulu, CSI | haku "Lauttasaaren yhteiskoulu CSI opintojakso lukio" | EI. Hakutuloksia ei avattu. | Hakutuloksissa ei näkynyt CSI-jaksoa. Mitään jaksoa ei voi väittää olevan olemassa. |
| (3a) Opinkirjo, teemakokonaisuus "Rikosetsivät" | https://opinkirjo.fi/wp-content/uploads/2019/03/opinkirjo_teemakokonaisuus_rikosetsivat.pdf | EI. ENOTFOUND, opinkirjo.fi estetty. | Vain haun tiivistelmä (vahvistamaton): 6 tunnin kokonaisuus, sormenjäljet, hiukset/kuidut/DNA, muste ja paperi; lisenssi tiivistelmän mukaan vapaa muokkaus, ei kaupallinen; kohderyhmä aikuiset ohjaajat. Ei tarkistettu. |
| (3b) Aalto-yliopisto, "Rikos Aalto-yliopistossa" (opettajan ohje) | https://www.aalto.fi/sites/g/files/flghsv161/files/2023-04/junior_fi_ylä_Rikos%20Aalto-yliopistossa_opettaja.pdf | EI. ENOTFOUND, www.aalto.fi estetty. | Vain tiivistelmä (vahvistamaton): kuvitteellinen murto, kemiallinen luminesenssi ja paperikromatografia, yläkoulu/lukio; tiedoston polun mukaan 2023-04. Ei tarkistettu. |
| (3c) Jyväskylän yliopisto, pro gradu "Rikospaikkatutkimus kokeellisen kemian opetuksen kontekstina" | https://jyx.jyu.fi/handle/123456789/56342 | EI. ENOTFOUND, jyx.jyu.fi estetty. | Vain tiivistelmä (vahvistamaton): koulukäyntejä, rikospaikkakonteksti koettu kiinnostavaksi ja kemiaan sopivaksi. Ei tarkistettu. |
| (3d) Theseus, "Teknisen tutkinnan valokuvausopas" | https://www.theseus.fi/handle/10024/127917 | EI. Ei yritetty (pysähdyin ENOTFOUND-virheisiin). | Poliisikoulutuksen opinnäyte, ei lukiomateriaali. Vain hakutulos. |
| (3e) Yle-artikkeli | https://yle.fi/a/20-307677 | EI. Ei yritetty. | Aihe ei selvinnyt. Vain hakutulos. |
| (3f) LUMA Suomi / HY / Oulu / Turku / JYU LUMA, Gadolin, Heureka | ei yritetty | EI. | Haku ei tuottanut näistä osumia. Ei havaintoja. |
| (4) OPH eOppiva, Opetin, Solenovo, Sanoma/Otava, Tietomaa/Heureka/Pilke, Kemian Seura, BMOL | ei yritetty | EI. | Ei havaintoja. |

### Osa: bench2-kansainvalinen
| Lähde | URL (yritetty) | Luettu? | Huomiot |
|---|---|---|---|
| Vernier, Forensics with Vernier (FWV) | https://www.vernier.com/product/forensics-with-vernier/ ; https://turbo.vernier.com/fwv | EI (fetch estetty: www.vernier.com, turbo.vernier.com). Hakutiivistelmä saatavilla | Hakutiivistelmän mukaan: kokeet alkavat lyhyellä skenaariolla; esim. FWV 8 "No Dumping" = maaperän johtavuus (Conductivity-anturi, pH-anturi); hinta n. 28 USD (epävarma). Täysi kokeiden/anturien lista puuttuu. |
| Vernier, Forensic Chemistry Experiments (eri kirja) | https://www.vernier.com/hsb-fchem | EI (estetty). Hakutiivistelmä | 15 koetta lukio/korkeakoulu; anturit pH, paine, johtavuus, lämpötila; mainitaan spektrofotometri (myrkytetty viini). Hinta n. 35 USD (epävarma). |
| RSC, Chemistry at the Crime Scene | https://edu.rsc.org/resources/chemistry-at-the-crime-scene ; osoitteet edu.rsc.org/outreach/... | EI (estetty: edu.rsc.org). Hakutiivistelmä | Ikäryhmä 11-14 v, 4-5 h, kuusi todistepistettä (mm. valkoisen jauheen analyysi), opettaja-/teknikkoohjeet ja oppilaan työkirja PDF/Word. Erillinen mustekromatografia (kynät vs. rikospaikan viesti). Lisenssiä ei selvinnyt. Tekijä: LJMU/RSC. |
| Univ. of Dundee, Crime Lab Chemistry (Leverhulme Research Centre for Forensic Science) | https://www.dundee.ac.uk/projects/crime-lab-chemistry-forensic-chemistry-experiments-classroom-and-home | EI (estetty: www.dundee.ac.uk). Hakutiivistelmä | RSC-rahoitteinen, ikä 10-13 (S1-S3), koulu- ja kotipakkaukset, opettajien CPD, yli 600 lasta (2/2024). Sama keskus: veriroisketehtävä, Operation Raptor Rescue, murhamysteeripeli. Kokeiden sisältö ja lisenssi tuntematon. |
| Brooklyn Tech, Forensic Science | (haku) | EI löytynyt; hakutulokset muiden koulujen kursseja | Ei väitteitä. |
| Universität Siegen, Forensics | (ei yritetty erikseen) | EI | Ei tietoa. |
| International Forensic Science STEAM Project | (haku) | EI löytynyt; hakukone ei tunnistanut hanketta | Mahdollisesti eri nimellä. Ward's-yhtiön kansainvälinen kilpailu 11-18 v mainittu, ei luettu. |
| Ohio BCI Science School | https://ohioattorneygeneral.gov/BCIScienceSchool | EI (estetty). Hakutiivistelmä | 26 oppituntia 4. luokalle, STEAM, edulliset välineet; lopetetaan 1.6.2025 (hakutiivistelmä). Ikä liian alhainen. |
| NSTA, Fluorescence Files (forensics, 3/2024) | https://www.nsta.org/resources/archive-sponsored-fluorescence-files-... | EI (estetty: www.nsta.org) | Vain otsikko haussa. |
| NIJ Education; Science Buddies | https://www.nij.ojp.gov/education ; https://www.sciencebuddies.org/... | EI (estetty) | Ei tietoa. |
| dmccreary.github.io/forensic-science (kurssikuvaus) | https://dmccreary.github.io/forensic-science/course-description/ | EI (estetty) | Vain löytyi haussa. |

### Osa: bench3-luotettavuus
| Lähde | Yritetty URL | Luettu? | Huomiot |
|---|---|---|---|
| NIST Forensic Science -sivusto | https://www.nist.gov/forensic-science | EI: ENOTFOUND (isäntä estetty) | pvm ei tiedossa |
| NAS 2009 Strengthening Forensic Science | https://nap.nationalacademies.org/catalog/12589/... | EI: ENOTFOUND | pvm ei tiedossa |
| PCAST 2016 | https://obamawhitehouse.archives.gov/.../pcast_forensic_science_report_final.pdf | EI: ENOTFOUND | pvm ei tiedossa |
| Royal Society / RSE DNA primer for courts 2017 | https://royalsociety.org/topics-policy/projects/forensic-dna-analysis/ | EI: ENOTFOUND | pvm ei tiedossa |
| UK Forensic Science Regulator | https://www.gov.uk/government/organisations/forensic-science-regulator | EI: ENOTFOUND | pvm ei tiedossa |
| KRP / NBI rikostekniikka | https://poliisi.fi/keskusrikospoliisi/rikosteknologia | EI: ENOTFOUND | pvm ei tiedossa |
| ENFSI | https://enfsi.eu/ | EI: ENOTFOUND | pvm ei tiedossa |
| NIST IR 8351 (DNA mixture), PDF | https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8351.pdf | EI: ENOTFOUND | haun mukaan lopullinen versio joulukuu 2024 |
| WebSearch "NIST Scientific Foundation Review DNA mixture NISTIR 8351" | (hakutulos, ei sivun luku) | OSITTAIN: vain hakutulosten otsikot ja lyhyt tiivistelmä | ks. alla |

## Suunnittelun lähtöoletukset ilman benchmarkingia (suunnittelijan oma näkemys, ei lähteistä; vahvistettava)
1. Erottautuminen: yksi koko jakson mittainen tapaus, jonka ratkaisu vaatii kaikkia kolmea tiedettä; kvantitatiivinen epävarmuus ja "mitä ei voi päätellä" joka luvussa; tutkintataulu ilman syyllisyyspisteitä; paikallinen selainpohjainen eteneminen ilman tilejä; Ahjo Makerspace -laajennukset.
2. Käytetään ideoina (ei kopioina) vain sitä, mikä vahvistetaan luetusta lähteestä; kolmannen osapuolen tekstiä, kuvia tai kokeiden ohjeita ei kopioida repoon ilman luettua ja kirjattua lisenssiä.
3. Luotettavuuskehys (herkkyys/spesifisyys, kognitiiviset vinoumat, todistearvo) rakennetaan vain NIST:n, NAS:n ja PCASTin kaltaisista luetuista lähteistä; siihen asti kurssin suunnitelmat (`C1`–`C3`) viittaavat tähän kehykseen yleisellä tasolla.
