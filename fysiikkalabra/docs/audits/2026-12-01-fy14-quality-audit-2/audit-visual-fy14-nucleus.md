# Visuaalinen audit: fy14-nucleus (en), kierros 1, audit-tila (full)

Sisältöhash (paketti): 476b716cdaff8142. `reviews.py hash fy14-nucleus` ei toiminut (suomenkielistä kansiota ei ole), joten hashia ei ajettu uudelleen; paketin hash on ainoa tieto.

## Critical
Ei löydetty.

## Major
Ei löydetty (tarkastettujen kaappausten perusteella).

## Minor
1. **Kuva `ranges` (unit.md:112–139), selita-1280-3, selita-390-3.** Vaaka-akselilla vahvan voiman palkki on vain ~110 px leveä, ja sen vasemman reunan "repels" -nimike on irrallaan viivoitetusta osasta. Viivoitus ja sen nimike eivät ole yhdessä. Sähkövoiman nuoli haalistuu oikealle ja ulottuu akselin 10 fm yli, mikä voi näyttää voiman heikkenemisenä. Teksti sanoo "any distance". Ehdotus: aseta "repels (< 0.7 fm)" viivoitetun osan viereen ja lopeta nuoli akselin päähän. Kuvan fysiikasta: for science: tarkista, että nuolen häivytys ei vihjaa Coulombin voiman heikkenemiseen.
2. **Kuvat `hydrogen` ja `notation` 390 px:llä (selita-390-2).** Kuvien tekstit ovat noin 10–11 px. Nuolten ja "chemical symbol (by Z)" -nimikkeen ympärillä on ahdasta. Ne ovat luettavissa mutta alle sivun 17 px:n tekstikoon. Ehdotus: suurenna kuvien tekstiä tai lisää kuvien viewBox-korkeutta puhelimella.
3. **Esimerkin nimeäminen (sovella-390-1).** Ensimmäinen esimerkki on otsikoitu "Example 1" ilman nimeä, mutta muut ovat "Example 2: How hard do two protons push?" ja "Example 3: Find the error". Projektin sääntö on "Esimerkki N: <nimi>". Lisää nimi, esim. "Example 1: Size and density of iron-56".
4. **Teoriavaiheen toistuvat ennustemuistutukset (selita-390-3, selita-1280-3).** "You have not answered yet: go to the prediction" toistuu kolmesti laatikoissa ja uudelleen "Back to your predictions" -laatikossa. Visuaalisesti raskasta, kun mikään ennuste ei ole vastattu. Kuuluu jaettuun komponenttiin, ei yksikköön; ehdotus: yksi rivi riittää.
5. **Pieniä typografiahuomioita.** Lainausmerkit ovat suoria (`"Isotopes are different elements."`, "Common misconception"); tiivistelmässä "Hydrogen-1" on ilman ydinmerkintää, vaikka deuterium ja tritium on kirjoitettu merkinnällä. Hiukkastaulukon sarakeotsikossa "Mass (u)" yksikkö on pelkkä teksti (otsikko, ei luku).

## Mitä toimii (todennettu)
- Avauskuva (intro-390): rauhallinen, ei tarroja, magnifier-asetelma selvä; protonit punaisia ja neutronit harmaita kaikissa kuvissa johdonmukaisesti.
- Työstetty esimerkki 2 (sovella-1280-2): kaava, muunnos, sijoitus, vastaus ja järkevyys ovat selkeissä lohkoissa; yksiköt LaTeXilla; jakolasku kaksoispisteellä; ei leikkautuneita kaavoja.
- Isotooppitaulukko (tutki-390-2) mahtuu puhelimelle; ydinmerkinnät toistuvat luettavasti.
- Ei vaakasuuntaista ylivuotoa missään avatussa kaappauksessa. Yhteensovitusvalikot ja lomakkeet ovat 390 px:llä riittävän suuria.

## Checked
Avattu: contact-1, -2, -3, -4, -5 (kaikki viisi); intro-390; stage-selita-390-2, selita-390-3, selita-1280-3; stage-sovella-390-1, sovella-1280-2; stage-tutki-390-2.
Ei avattu täysikokoisena: loput 390/1280-kaappaukset (herata, ennusta, tutki 1/3/4, selita 390-1/4/5 ja 1280-1/2/4, sovella 390-2..4 ja 1280-1/3, tarkista, fx-1..3, teacher, sources, credits); ne nähtiin vain kontaktilehdillä. Erillisiä `fig-N-390`-kaappauksia ei ollut kansiossa, joten kuvat `hydrogen`, `notation` ja `ranges` tarkastettiin sivukaappauksista; hero-kuvaa ei tarkasteltu 1280 px:llä täysikokoisena. Simulaatiota (Isotope Builder) arvioitiin vain contact-1:n ja fx-1-1280-1:n kautta (kontaktilehti), ei erikseen avattuna.

## Pisteet
illustrations 4 · typography 4 · Finnish n/a (englanninkielinen yksikkö; englannin laatu hyvä, luonnollinen ja johdonmukainen) · accessibility 4
