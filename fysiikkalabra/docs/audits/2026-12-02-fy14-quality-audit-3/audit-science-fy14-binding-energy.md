VERDICT: FAIL
CONTENT-HASH: 4c6b53fed45fe3e4

Auditointi (täysi), kierros 1: units/fy14-binding-energy (en). Hash on sama alussa ja lopussa. Pakettiin ei kuulu Sovella-tehtäväsarjaa: `sovella/tasks.json` puuttuu, joten arvioin jakson tekstit.

## Blocking

**Major (A, 7 arvioinnin oikeellisuus): mass-data-tehtävän virhearvo ei vastaa palautettaan.**
- *Kohde:* `inquiry.json` › `mass-data` › `question.mistakes[1]`.
- *Näyttö:* arvo `0.014165` ja palaute "You used one hydrogen atom and one neutron. Helium-4 has two of each." Kuvattu virhe antaa $1.007825 + 1.008665 - 4.002603 = -1.986\ \text{u}$. Toinen mahdollinen tulkinta, $(m_\text{H}+m_\text{n}) - m_\text{He}/2$, antaa $0.015189\ \text{u}$. Kokeilin kaikki pienet kokonaislukuyhdistelmät, eikä mikään niistä anna lukua $0.014165$. Palaute ei siis koskaan osu kuvattuun virheeseen, ja jos opiskelija syöttää luvun $0.014165$, palaute väittää laskusta jotain väärää.
- *Korjaus:* vaihda arvoksi todellinen yleinen virhe. Esimerkiksi protonin massa vetyatomin sijaan antaa $2\cdot1.007276 + 2\cdot1.008665 - 4.002603 = 0.029279\ \text{u}$, ja sille sopii find-error-tehtävän palaute. Vaihtoehtoisesti poista rivi.

## Polish

- **Minor (1 määritelmä):** sanaston vaihtoehto "1/12 of a carbon-12 atom". Korjaus: "1/12 of the mass of a carbon-12 atom".
- **Minor (4):** esimerkin vastauksen perustelu "Three significant figures are enough, because 931.5 MeV/u is given to four and the result is used only to three" on sekava. Data riittää neljään merkitsevään numeroon ($28.30\ \text{MeV}$). Korjaus: perustele pyöristys datan tarkkuudella, tai anna vastaus $28.30\ \text{MeV}$.
- **Minor (1):** mass-data-ratkaisun Reasonableness-kohta vertaa AME-arvojen epävarmuuteen "less than $10^{-9}$ u". Väite pitää paikkansa, mutta taulukon arvot on pyöristetty kuuteen desimaaliin ($\pm 5\cdot10^{-7}\ \text{u}$), ja juuri tämä rajaa tarkkuutta. Korjaus: mainitse pyöristys.
- **Minor (6, teacher.md):** "0.03 u ... changes the answer by 1 %". Oikea muutos on $1.2\ \%$. Väite "rounding the masses to three decimals ruins it" liioittelee, koska pyöristys antaa $0.031\ \text{u}$ eli noin $2\ \%$ virheen. Korjaus: "about 1 %" ja "about 2 %".
- **Minor (6):** find-error-tehtävän palaute sanoo "a bare proton was subtracted from a whole atom", vaikka protonin massa laskettiin yhteen. Korjaus: "a bare proton was compared with a whole atom".

## Checked

Laskin kaikki luvut uudelleen omalla skriptilläni AME2020- ja CODATA-arvoista (`nuclides.json`). Seuraavat täsmäävät:
- $1\ \text{u}\cdot c^2 = 931.494\ \text{MeV}$; $c^2 = 8.99\cdot10^{16}\ \text{J}$
- tee-esimerkki: $62.9\ \text{kJ}$ ja $7.0\cdot10^{-13}\ \text{kg}$
- He-4: $\Delta m = 0.030377\ \text{u}$, $B = 28.30\ \text{MeV}$, $B/A = 7.074\ \text{MeV}$, $0.753\ \%$
- D–T: $Q = 17.59\ \text{MeV}$, joulevirhearvo $2.82\cdot10^{-12}\ \text{J}$, ja tarkistus sidosenergioista $2.22$, $8.48$ ja $17.60\ \text{MeV}$
- find-error: $0.029279\ \text{u}$ eli $27.3\ \text{MeV}$
- deuteroni: $2.22\ \text{MeV}$
- U-235 → Ba-141 + Kr-92 + 3n: $1784$ ja $1957\ \text{MeV}$ sekä $Q = 173.3\ \text{MeV}$ massoista ja sidosenergioista; fragmenttien $B/A$ noin $8.40$
- qbars-kuvan pylväiden suhteet: $2.646$ ja $1.098$, eli kuva on oikeassa mittakaavassa
- $0.85$ ja $3.5\ \text{MeV}$ per nukleoni, suhde noin 4
- $2\,{}^{56}\text{Fe}\to A=112$: $Q\approx-33\ \text{MeV}$
- teacher.md: $3.4\cdot10^{14}\ \text{J/kg}$ ja D+He-3 $18.4\ \text{MeV}$
- explorer-reaktiot: dd-he3 $3.27\ \text{MeV}$, li6 $4.78\ \text{MeV}$

Muut tarkistukset:
- Jokaisessa monivalinnassa on täsmälleen yksi oikea vaihtoehto, ja harhautinten palautteet pitävät paikkansa.
- `binding.js` laskee $Q$:n massoista ja tarkistaa sen sidosenergioista. Sen 200 MeV -selitys vastaa teoriaa.
- Historialliset tiedot (Hahn ja Strassmann, Meitner ja Frisch, Nobel 1944, Becquerel 1896) ovat oikein.
- Hyväksyttäviä C-yksinkertaistuksia, eivät löydöksiä: "Iron-56 sits at the peak" (${}^{62}\text{Ni}$ on $0.004\ \text{MeV}$ korkeammalla, teoria sanoo "near"), elektronien sidosenergian laiminlyönti ja ehdon "$Q = B_\text{after}-B_\text{before}$, nukleoniluku säilyy" jättäminen mainitsematta.

## Scores

- **1 Fysiikan ja matematiikan oikeellisuus: 3.** Teoria, kuvat, ratkaisut ja simulaatio ovat oikein. Yksi virhe (A) on palautteen ja virhearvon parissa, eikä mitään opeteta väärin.
- **6 (fysiikka) Kokeellinen päättely ja data: 4.** Data on oikeaa, lähteistettyä AME2020-mittausdataa. Epävarmuuden käsittely on ohut: pyöristyksen merkitys jää mainitsematta.
