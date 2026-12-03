# Pedagoginen auditointi: fy14-fusion-society (en), kierros 1

Sisältötiiviste: `188acab6cfacd0b5` (sama alussa ja lopussa). Tila: audit (full). Arvio perustuu pakettiin (teksti, inquiry.json, teacher.md); en avannut kaappauksia, joten puhelinkäytettävyydestä ja kuvien luettavuudesta en anna omaa havaintoa (ks. visuaalinen auditointi). Sovella-sarjaa (`tasks.json`) tälle yksikölle ei ole: paketin tarkistus ilmoittaa tiedoston puuttuvan, joten Sovella itsenäisesti -kriteerit eivät koske tätä kierrosta.

## Yhteenveto

Yksikkö on pedagogisesti selkeästi rakennettu ja ajankohtainen: avauskysymys, kertauskysymys Q:sta, kaksi ennustetta, taulukkoaineisto, lajittelutehtävä, vaiheistettu esimerkki ja neljä tarkistusta. Misconception-pohjaiset vääräkohdat ja palautteet ovat pääosin hyviä. Heikkouksia ovat lajittelun valmiiksi paljastuvat vastaukset, ennusteiden irtonaisuus Tutki-vaiheesta, johtopäätöksen perustelun aukko ja työmäärä 75 minuutille. Ei Critical-löydöksiä.

## Major

- **M1. Lajittelutehtävä (`sort`) ja sitä edeltävä teoria.**
  Evidence: teoria (`Claims`) antaa esimerkkinä "on 5 December 2022 the National Ignition Facility (NIF) released 3.15 MJ …" ja "ITER's 2024 baseline moved deuterium–tritium operation to 2039"; `pysahdy` kysyy "A company announces that it will deliver fusion electricity in 2028". Lajittelun kohteet 1, 5 ja 7 ovat samoja tapauksia lähes sanasta sanaan (NIF 2022; ITER 2039; Helion 2028). Lisäksi kaikki yhdeksän kohdetta ratkeavat aikamuodosta: `done`-teksti sanoo itse "results use the past tense … plans and claims use will, aims, targets and expects". Kolmesta kategoriasta erottelu institutional plan / corporate claim tulee vain lähteestä (valtio vs yritys), ja tämä on esimerkeissä valmiiksi nimetty.
  Vaikutus: opiskelija voi onnistua tunnistamalla verbin tai muistamalla esimerkin, eikä harjoittele sitä, mitä yksikkö väittää opettavansa: lähteen, tarkistettavuuden ja päivämäärän arviointia. Teacher.md kutsuu tehtävää "the core of the lesson".
  Ehdotus: vaihda tai lisää 2–3 kohdetta, joissa aikamuoto johtaa harhaan (yrityksen tiedote menneessä aikamuodossa ilman riippumatonta tarkistusta; julkinen laitos, joka ilmoittaa tavoitteen "is expected to"; mitattu tulos ilman päivämäärää), jätä teoriasta pois samat tapaukset (käytä siellä eri esimerkkejä) ja siirrä `done`-viesti selitystehtävän jälkeiseksi tai poista aikamuotovihje.

- **M2. Ennusteet eivät kohtaa Tutki-vaiheen aineistoa.**
  Evidence: `pred-fuel` ja `pred-waste` paljastuvat vasta `theory-main`-kohdassa (`reveal.after`); väliin jäävät energiaosio, sähkötaulukko, Claims/Uncertain ja lajittelu, jotka eivät liity kumpaankaan ennusteeseen. Ennustetta testaa vain teoriateksti, joka väittää vastauksen (0.21 mg, aktivoituminen); opiskelija ei tee mitään, mikä voisi kumota ennusteen.
  Vaikutus: ennusteet ovat järkeviä (pred-fuel antaa 1.5 kg bensiiniä ja kemiallisen ja ydinreaktion suuruusluokkaeron, joten päättely on mahdollista), mutta ne katkeavat 30 minuutiksi, ja `back-to-predictions` on lukukertaus, ei evidenssin tulkintaa. Standardin kohta 3: vaihe on mekaaninen.
  Ehdotus: anna Tutki-vaiheeseen lyhyt aineistokohta ennusteille (esim. JET-pulssin 69.26 MJ ja 0.21 mg: laske MJ/kg ja vertaa bensiiniin ennen teoriaa) tai siirrä `pred-fuel`in paljastus esimerkin jälkeiseen kohtaan, jossa laskenta tehdään. Pred-waste: kysy ensin neutronin energia (14.1 MeV) ja vasta sitten materiaali.

- **M3. Key ideen johtopäätös ei seuraa perustelusta.**
  Evidence: "the public prototype plans (STEP, 2040) come after the 2030 target, so climate plans cannot count on fusion for the cuts needed by 2050." Tekstissä ei missään määritellä "2030 target" -tavoitetta (IPCC:n 45 % välitavoite on vain lähdeluettelon huomautuksessa; Energy-osio mainitsee vain 2050). Lisäksi 2040 on ennen 2050:tä, joten päätelmä "cannot count on fusion for cuts needed by 2050" vaatisi lisäperustelun (kapasiteetin kasvuaika, ei yhtään sähköä tuottanutta laitosta). Sama väite on `grid-discuss`-mallivastauksessa ("climate plans for 2030 cannot count on it"), mikä on johdonmukaisempi mutta eri väite kuin Key idea.
  Vaikutus: avauskysymyksen ehdollinen vastaus on yksikön ydin, ja sen viimeinen askel jää opiskelijalle epäselväksi.
  Ehdotus: lisää Energy-osioon IPCC:n 2030-välitavoite ja kirjoita Key idea kahdeksi kappaleeksi (ehdollinen vastaus; ajoitus): "A prototype in 2040 cannot deliver the cuts planned for 2030 and would need decades of building before it could matter by 2050." Yhdenmukaista Key idea ja `grid-discuss`-malli.

- **M4. Työmäärä ylittää 75 minuuttia.**
  Evidence: kirjoitettavia vastauksia viisi (`hook-discuss` 2–3 virkettä, `grid-discuss` 4–5, `sort-explain` 3–4, `back-to-predictions`, `check-explain` 5–7), lisäksi kuusi teoriaosiota, kaksi ennustetta, taulukko, 9 lajittelukohdetta, 6 sanaparia, 7-vaiheinen esimerkki, laskutehtävä, valinnainen virheenetsintä, kolme tarkistusta ja ranskan kulma. Teacher.md antaa Tutki-vaiheelle 28 min (kaksi teoriaosaa, taulukko, 8 min keskustelu, 8 min lajittelu, perustelu) ja Sovella-vaiheelle 12 min (esimerkki ja laskutehtävä) ja siirtää `check-explain`in kotitehtäväksi.
  Ehdotus: yhdistä `hook-discuss` suulliseksi kierrokseksi (ei kirjoitettua vastausta; ennusteet ja `back-to-predictions` kantavat ajattelun), tee ranskan kulma valinnaiseksi (`optional`) tai poista, ja merkitse `check-explain` Pohdintatehtäväksi/kotitehtäväksi. Näin tunti pysyy yhden tunnin sisällä ilman sisällön poistoa.

## Minor

- **m1. Laskutehtävä (`tritium-task`) toistaa esimerkin rakenteen.** Esimerkissä lasketaan energia per kg (jakaja 5.030 u), tehtävässä E = Pt, N = E/E₁ ja m = N·m_T; ero on vain massa ja aika. Ensimmäinen virhepalaute (93.5 kg, molemmat ytimet) on hyvä, mutta tehtävä on taso 1–2. Verrattuna 25 kg:n varastoon tehtävä pyytää vain lukua; vertailu (laitos polttaisi varaston ~5 kk:ssa; hajoaminen ~5 %/v) on teacher.md:ssä laajennuksena. Ehdotus: lisää b-osa ("how long would the 25 kg last?") tai kysy päätelmä sanoin, jotta tehtävä vaatii tulkintaa.
- **m2. Tarkistus 1 toistaa `pysahdy`-kysymyksen sanasta sanaan** (kuinka fuusioplasma ei karkaa käsistä). Se mittaa muistia, ei siirtoa; muotoile tilanteeksi (esim. voiko jäähdytysvian jälkeen reaktio kasvaa?).
- **m3. `grid-data`-kysymyksen palaute väittää taulukon ulkopuolista.** Vääräkohdan "About one third" palaute sanoo "or of all renewables together" (33.8 %), mutta taulukossa ei ole uusiutuvien summaa, joten opiskelija ei voi tarkistaa sitä. Kysymys on yksi yhteenlasku; lisäosa tulkinnasta (esim. kuinka suuri osa on matalahiilistä mutta sääriippuvaista) nostaisi vaativuutta.
- **m4. `check-explain`in kriteerit ja malli eivät mittaa yksikön keskeistä erottelua** (tieteellinen Q / NIF:in tavoiteenergia vs. sähkö). Malli sanoo "NIF released more energy than its laser light delivered" mutta ei, että laserien sähkönkulutus oli noin 300 MJ. Lisää kriteeri: "The answer says that a gain above 1 is not net electricity."
- **m5. `hook-discuss`in kriteeri 2** ("separates what has already happened from what is hoped for") nojaa sanastoon, jota ei ole vielä opetettu; kriteeri sopii itsearviointiin vasta Tutki-vaiheen jälkeen. Vaihda se kriteeriksi "names one engineering and one non-engineering reason".
- **m6. Sorting-feedback.** JET-kohteen palaute "The future tense is missing: nothing here is promised." kuvaa puutetta eikä sitä, miksi tulos on tulos (mittaus, julkinen laitos, tarkistus). Tritium-puoliintumiskohde ("measured many times") ei ole "event that has happened" Claims-määritelmän mukaan; sano määritelmässä "measured result" tai poista kohde.
- **m7. `find-error`.** Ratkaisuun tarvittava 300 MJ esiintyy vain oikeassa vastausvaihtoehdossa; opiskelija voi silti päätellä virheen ("laser light is not electricity"). Neljäs vaihtoehto esittelee uuden faktan (NIF 8.6 MJ vuonna 2025), jota yksikön lähdeluettelossa ei ole; lisää lähde tai poista luku (science-arvioija tarkistaa).
- **m8. Ranskan kulma.** Fysiikan oppimistavoitteita se ei tue; aihe on oikea (energia, fuusio, jätteet), mutta kappaleen vihjeessä on näkyvissä merkintä `{fr}le{/fr}` ("the *e* of *{fr}le{/fr}*"), joka voi näkyä raakana. Tarkista sivun renderöinti.
- **m9. Kolmas sananpankki.** Neljä erillistä sanapankkia/lauseenaloitusta on hyödyllisiä CLIL-tuelle, mutta `hook-help` ja `sort-help` ovat lähes samanmuotoisia; yhdistä, jos tilaa tarvitaan.

## Vahvuudet (todettuja)

- Kertauskysymys (`review`) palauttaa Q:n ennen yksikköä ja korjaa harhan "Q = sähkö" jokaisessa vaihtoehdossa; palautteet korjaavat käsitteen eivätkä toista vastausta.
- Ennustevaihtoehdot ovat suuruusluokkapohjaisia ja palaute nimeää virheen syyn; `check-2` (puoliintuminen) sisältää klassisen "12.5 kg" -harhan.
- Aineisto on päivätty ja lähteistetty; taulukon muistiinpano kertoo "other"-rivin laskennallisen luonteen ja hydron pyöristyksen.
- Vaiheistettu esimerkki seuraa seitsemää vaihetta, ja järkevyystarkistus käyttää JET-mittausta.
- Selitystehtävien kriteerit ovat enimmäkseen havaittavia; mallivastaukset ovat toteutettavia.

## Scores

Asteikko 1–5, EDITORIAL_QUALITY_STANDARD.md §2–6.

| Dimensio | Pisteet | Perustelu |
| --- | --- | --- |
| 2. Käsitteellinen selkeys | 3 | Ydinajatus, kuva ja `pysahdy` toimivat; johtopäätöksen askel (M3) ja Q:n selitys yhdellä virkkeellä jäävät väitteiksi. |
| 3. Pedagoginen vaikuttavuus | 3 | Vaiheet ovat paikallaan ja palautteet hyviä, mutta lajittelu (M1) ja ennusteet (M2) ovat osin mekaanisia; työmäärä (M4) yli tunnin. |
| 4. Tehtävien laatu ja vaihtelu | 3 | Yksi laskutehtävä, joka lähes toistaa esimerkin (m1), plus valinta- ja selitystehtäviä; ei erillistä tehtäväsarjaa, tason 3 päättelyä vain `check-explain`issa. |
| 5. YO-valmius | 4 | Lähteen arviointi, aineiston tulkinta ja perusteleva kirjoitus ovat aitoja; Sovella itsenäisesti -sarjaa ei ole arvioitavana. Laskennan ja kuvaajan taitoja harjoitellaan vähän. |
| 6. Kokeellinen päättely ja data-analyysi | 3 | Todellinen, lähteistetty data luetaan ja tulkitaan, mutta epävarmuutta ja muuttujien hallintaa ei harjoitella; tehtävä on lukemista (taulukon yhteenlasku). Aiheen luonne rajaa. |
