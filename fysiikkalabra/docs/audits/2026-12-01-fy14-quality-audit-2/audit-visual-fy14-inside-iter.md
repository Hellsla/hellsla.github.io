# Visuaalinen auditointi: fy14-inside-iter (en), kierros 1, täysi katselmointi

CONTENT-HASH: b9cbdd3f17e14056 (ajettu alussa; `units.py hash fy14-inside-iter --lang en`, sama lopussa)
Suositus (ei portin raportti): FAIL yhden Major-löydöksen vuoksi.

## Critical
Ei yhtään varmistettua.

## Major
1. **Herätä-vaihe, tarkistuskysymys "Review: the D–T neutron", 390 px** (`stage-herata-390`, contact-1 #3).
   - Todiste: kysymyksen reaktioyhtälö `$^{2}_{1}\text{H} + {}^{3}_{1}\text{H} \to {}^{4}_{2}\text{He}\ (3.5\ \text{MeV}) + \text{n}\ (14.1\ \text{MeV})$` on yksi rivi. Rivi katkeaa kortin oikeaan reunaan kesken sulun: "+ n (14.1". Neutronin energia `14.1 MeV` ja yksikkö jäävät näkymättömiin.
   - Vaikutus: kysymyksen oma data on leikkautunut puhelimella. Kappale ei kerro neutronin energiaa muualla.
   - Korjaus: jaa yhtälö kahteen riviin (esim. näytä reaktio `$$ … $$`-rivinä `aligned`-rakenteella, energiat omalla rivillään) tai kirjoita energiat proosaan: "The helium nucleus gets $3.5\ \text{MeV}$ and the neutron $14.1\ \text{MeV}$." Tarkista leikkautuminen myös 360 px:llä.

## Minor
1. **Kaikki yksiköt** (`\ \text{MW}`, `\ \text{MeV}` jne. koko yksikössä, sekä kuvissa että tehtävissä): käytetään tavallista välilyöntiä `\ ` eikä ohutta `\,`, kuten talon sääntö vaatii. Renderöitynä "500 MW" on leveämmin välitetty kuin kuvan tai esimerkkien `\,`-muotoiset. Korjaus: `\ ` → `\,` yksiköissä.
2. **Kuva "power" (pylväskaavio, selita-390-1 ja selita-1280-1):** (a) pystyakselilla ei ole nuolta eikä akselinäkyvää viivaa, vain ruudukko; (b) väriselitettä ei ole: oranssi lämmitys, punainen alfa ja sininen neutroni selviävät vain pylväiden sisäisistä tunnuksista; punainen ja sininen ovat FY4:n voima- ja nopeusvärit eri merkityksessä; (c) kolmas pylväs (110 ja 620 MW, katkoviivalla) sekoittaa laitoksen sähkön tehon plasman tehoihin. Se on aria-labelissa ja tekstissä selitetty, mutta kuvassa itsessään "grid electricity in" ei sano, että vaihteluväli on 110 ja 620 MW. Korjaus: lisää akseliviiva ja nuoli, harkitse muita värejä alfalle ja neutronille, lisää kolmanteen pylvääseen sulkulause (`$\text{range}$`) tai erota se pystyviivalla.
3. **Teksti "about 150 million °C"** (tutki-390-2): rivinvaihto jättää `°C`:n yksin seuraavan rivin alkuun ("150 million / °C"). Korjaus: sido ne yhteen (`150~million` ei toimi matematiikan kanssa; kirjoita `$150\ \text{million}\ ^\circ\text{C}$` yhtenä kaavana).
4. **Tritiumratkaisu, "Unit conversions" -lohko** (sovella-390-3, sovella-1280-2): lohko on kapeampi kuin viereiset Formula- ja Substitution-lohkot, joten laatikoiden reunat eivät ole samassa linjassa. Visuaalinen epäyhtenäisyys, ei vaikuta luettavuuteen. Jaettu komponentti, ei per-yksikkö-korjaus.
5. **Selitystehtävän "Show the model answer and assessment" -painike** (tutki-390-2): estotilassa valkoinen teksti vaalealla vihreällä, kahdella tiiviillä rivillä. Kontrasti on matala (estetty tila on WCAG:n poikkeus). Jaettu komponentti.
6. **Sanasto ja teacher.md:** opettajan sivulla on tavallisia lukuja yksiköineen ("500 MW", "110–620 MW", "400 s"). Opettajan teksti, ei opiskelijan lukema, joten vain Minor; kuvauksessa "units/fy14/..." näkyy sivulla (`sources`-kohta) ja on tekninen polku.

## Ei löydöksiä / vahvuudet
- Opening-kuva (intro-1280, top-390): selkeä, keskitetty, ei tekstiä; sopii tyyliin. Aria-label kuvaa sisällön.
- Poikkileikkauskuva (fx-1-390, fx-1-1280): numeroidut merkit, mittakaava `5 m`, selitys sanoo että kuva on likimain mittakaavassa ja ketkä yksinkertaistukset ovat; luettavissa 390 px:llä, merkit pieniä mutta erottuvia.
- Kaava, esimerkki ja tritiumratkaisu: järjestys periaate, symbolinen kaava, sijoitus, vastaus, järkevyys. Ketjut jakautuvat riveiksi, yhtäsuuruusmerkit samassa sarakkeessa, `\cdot` käytössä, ei punaista KaTeX-lähdettä.
- Englannin kieli: sujuva, yhtenäinen ääni, termit johdonmukaisia (fusion gain, scientific breakeven, burning plasma). Ei mekaanisia fraaseja.
- Taulukot (Le coin français) ja vastaavuustehtävä toimivat 390 px:llä ilman vaakavieritystä.

## Katsotut kaappaukset
Avasin kaikki viisi contact-arkkia (contact-1…5).
Täysikokoisina: stage-herata-390, stage-selita-390-1, stage-selita-1280-1, stage-ennusta-390-1, stage-tutki-390-2, stage-sovella-390-1, stage-sovella-390-3, stage-sovella-1280-2, fx-1-390, fx-1-1280, intro-1280.
En avannut täysikokoisina (nähty vain contact-arkeissa): top-390, intro-390, muut stage-osat (tutki 1/3/4, selita 2/3, sovella 2/4/5/6, tarkista 1–4) ja niiden 1280-vastineet, fx-2/3/4, credits, sources, teacher. Avattua tilaa, jossa opiskelija valitsee osan selaimessa (osapaneeli), ei ole kaappauksissa, joten sen sisältöä en arvioinut. Kuvan "power" ja hero:n SVG-lähdettä en lukenut (ei tarvetta).

## Pisteet
illustrations 4 · typography 3 (leikkautunut inline-kaava, `\ ` vs `\,`) · English 5 · accessibility 4
