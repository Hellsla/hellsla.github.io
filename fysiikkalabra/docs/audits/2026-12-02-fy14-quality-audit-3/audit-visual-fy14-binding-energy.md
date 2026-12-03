# Visuaalinen auditointi: fy14-binding-energy (en, täysi, kierros 1)

CONTENT-HASH: 4c6b53fed45fe3e4 (alussa ja lopussa sama)

Yhteenveto: ei Critical- eikä Major-löydöksiä. Neljä Minor-löydöstä. Arvio perustuu avattuihin kaappauksiin, ei pelkkään lähteeseen.

## Critical
Ei löydöksiä.

## Major
Ei löydöksiä.

## Minor
1. **Esimerkki 2, tehtävänanto** (sovella-1280-1, sovella-390-1). Evidenssi: lause "Calculate the energy Q released in one reaction, in MeV." Yksikkö on pelkkänä tekstinä ("in MeV"), ja syöttökentän jälkeinen "MeV" on liittymän teksti. Tämä on muokkaamattomassa tekstissä Minor (NOTES §1). Ehdotus: `in $\text{MeV}$`.
2. **Selitä: Fission and fusion -kuva `qbars`** (selita-1280-2). Evidenssi: kuvassa on kaksi eri mittakaavassa piirrettyä paneelia (10,7→28,3 ja 1784→1957 MeV). Mittakaava on sanottu kuvatekstissä, mutta pylväiden korkeudet vaikuttavat vertailukelpoisilta, joten fuusio näyttää suhteessa suuremmalta kuin fissio. Samalla lähellä lukijaa on tekstin väite "fusion gives more per nucleon". Ehdotus: lisää panelien väliin pystysuora väliviiva tai merkitse kummankin paneelin y-akselin nolla näkyvästi, jotta eri mittakaava havaitaan ilman alatekstin lukemista.
3. **Selitä: `ladder`-kuva** (selita-390-1, selita-1280-1). Evidenssi: tekstit "add / B = 28.3 MeV" ja "released" ovat 390 px:llä pieniä (noin 11–12 px) ja vihreä/oranssi teksti on ohutta; massaero Δm ei ole kuvassa nimettynä, vaikka avainkohta määrittelee sen. Ehdotus: kasvata kuvan tekstit vähintään 24 px:iin viewBoxissa ja lisää tasojen väliin nimi $\Delta m$.
4. **Binding Energy Explorer -kuvaaja** (fx-1-1280, fx-1-390). Evidenssi: alueella $A<10$ nuklidit yhdistävä viiva siksakkaa pystysuoraan ja nimiöt ²H ja ⁴He osuvat datapisteisiin; peitto vaikeuttaa kevyiden ytimien lukemista. Kuvateksti selittää mallin ja datan (täytetty = stabiili, ontto = radioaktiivinen), mikä on hyvä. Ehdotus: nimiöt hieman pisteiden viereen ja kevyiden ytimien viiva vain yhden Z:n sarjan kautta tai pelkät pisteet alueella $A<10$.

## Mitä toimii hyvin
- Hero-kuva: tumma tausta, kaksi puoliskoa, ilmiö keskellä, ei tekstiä; lukee 390 px:llä.
- Kaavat: tasatut rivit, `\cdot`, sub- ja yläindeksit luettavissa, laskuketju jaettu riveihin (esimerkki 1 ja 2), ei punaista KaTeX-lähdettä missään kaappauksessa. Esimerkin järjestys periaate → kaava → sijoitus → vastaus → järkevyys toteutuu.
- Vihjeet, ratkaisut ja palaute avautuvat tehtävän kortin sisään, ei vaakavieritystä 390 px:llä.
- Taulukot ja sovittelutehtävä (match) toimivat puhelimella; sanapankki ja lauseenaloitukset selkeitä.

## Kieli (englanti, arvioitu omalla kielellään)
Sujuva ja yhtenäinen opetusääni; termit johdonmukaisia (mass defect, binding energy, Q-value). Ei mekaanista tekoälyfraseologiaa. Pieni huomio: "A nucleus has *less* mass…" ja "the same energy must be given back" ovat selkeitä. Ei korjattavaa.

## Avatut kaappaukset
Kaikki viisi kontaktisivua (contact-1…5); isossa koossa: intro-1280, selita-1280-1, selita-1280-2, selita-390-1, selita-390-4, sovella-390-1, sovella-1280-1, fx-1-1280. Muut (stage-herata, ennusta, tutki, tarkista, teacher, sources, credits) nähty kontaktisivuilta; niitä ei avattu täysikokoisina, joten niiden tarkkaa luettavuutta en vahvista yli kontaktikuvan tason. Kuvat `fig-N-390` erillisinä ei ollut; kaikki kolme kuvaa (hero, ladder, qbars) arvioitu stage-/intro-kaappauksista.

## Pisteet (1–5)
illustrations 4 · typography 5 · Finnish (here: English, own language) 5 · accessibility 4
