# Kemian sivut samalla logiikalla kuin fysiikka (työjono 121.10)

Opettaja 2026-12-31: "huom. ke sivut pitäisi tehdä samalla logiikalla kuin fy s.e. sielläkin olisi nuo tallenna edistyminen ja itsearviot".

## Ero ennen muutosta ja mitä tehtiin

Syy lähes kaikkeen oli sama: komponentit tunnistivat vain `fy`-tunnukset. Kemia käyttää nyt samoja komponentteja; omaa kemian kopiota ei ole.

| Toiminto | FY | KE ennen | Tehty | Syy, jos ei |
|---|---|---|---|---|
| Vastaukset ja tehdyt vaiheet selaimeen | on | on | ennallaan | |
| Omat ratkaisut (editori) | on | on | ennallaan | |
| Tallenna työ tiedostoon / Avaa (moduulin työtiedosto) | on | ei | kyllä | |
| Palauta-linkki ja opettajan arviointisivu | on | ei | ei | `palautukset.json`:ssa ja arviointisivulla on vain fysiikan ryhmät |
| Itsearvio tavoitteittain ja tehtävittäin | on | ei | kyllä, väitteet "Opin …" luvun tavoitteista | |
| Oma eteneminen ja Oma itsearvio moduulisivulla | on | ei | kyllä, vain julkaistut luvut; ilman julkaistuja lukuja ei mitään | |
| Siirrä edistyminen (tiedosto ja QR) | on | ei | kyllä | |
| Jatka-rivi ja luvun merkki laatassa | on | ei | kyllä | |
| Jatka-laatta moduulien etusivulla | on | ei | kyllä (`ke/`) | |
| Fysiikan etusivun Jatka näyttää kemian luvun | | osoitti olemattomaan sivuun | ei näytä | B 1153: etusivulle ei kemian linkkiä. Vika korjattu |
| Haku | on | vain fysiikan haku | kyllä, `ke/haku.html` (luvut ja moduulit) | |
| Verkoton käyttö | on | on | ennallaan | |
| Ääneenluku (selaimen ääni) | on | on | ennallaan | |
| Äänitetty ääni | FY1, FY2 | ei | ei | äänitteitä ei ole |
| Kertaa käsitteet, Käsitetakomo | on | ei | ei | kemian kortteja ei ole |
| Virhevihjeet (tyypilliset laskuvirheet) | osassa | ei | ei | yleiset säännöt toimivat (ke1-7, ke1-8); kemian omia sääntöjä ei ole |
| Kaavahakemisto, simulaatiogalleria | on | ei | ei | kemian aineisto puuttuu |
| Haastetehtävät, Esimerkkikoe, Rutiiniharjoitukset | on | ei | ei | sisältö puuttuu |
| Oppimisen ohjaus (`?ohjaus=1`) | kokeilu | ei | ei | rajattu pois |
| Tietosuoja: kaikki työ tiedostoon, poisto | on | osittain | kyllä, molemmat aineet samaan tiedostoon | |

## Tallennus ja siirto

- Kemian avaimet ovat lukutunnuksia (`ke1-3`), joten ne eivät osu fysiikan avaimiin. Viimeksi avattu luku on omassa avaimessaan `ruukkilabra:viimeisin-ke`.
- Fysiikan avaimet, tiedostomuoto ja QR-koodit ovat ennallaan. Vanhan tiedoston voi tuoda.
- "Korvaa" tiedostolla, jossa ei ole kemiaa, ei poista kemian tietoja.
- "Kaikki opintojaksot" vie sekä fysiikan että kemian; "Tämä opintojakso (KE1)" vain KE1:n.
- Vielä avoin raja: ennen tätä muutosta ladattuna pysynyt vanha sivu ei hyväksy uutta tiedostoa, jossa on kemiaa.

## Puuttuva sisältö (ei kirjoitettu)

1. Lukujen ke1-1 ja ke1-2 omat itsearvioväitteet (alla ehdotus).
2. Käsitekortit KE1 (fi ja en).
3. Virhevihjeiden säännöt kemian laskuihin (moolimassa, ainemäärä, massaprosentti, konsentraatio).
4. Äänitteet.
5. Kemian kaavahakemisto ja sanasto.
6. KE1:n Haastetehtävät, Esimerkkikoe ja Rutiiniharjoitukset.
7. Palautusryhmät ja arviointisivu, jos kemian töitä halutaan palauttaa.

## Itsearvioväitteet: ke1-3…ke1-8 lisätty haaraan, ke1-1 ja ke1-2 ehdotus

Koordinaattorin mukaan opettaja hyväksyi 2026-12-31 näkymän ja lukujen ke1-3…ke1-8 väitteet (rivi B 1239, ei vielä mainissa). Väitteet ovat tiedostoissa `itsearvio/fi.json` ja `en.json`. PR:ää ei yhdistetä ennen kuin rivi on mainissa. Lukujen ke1-1 ja ke1-2 väitteitä ei ole lisätty. Puuttuvan sisällön järjestys: [puuttuva-sisalto.md](puuttuva-sisalto.md).

Sarake "Nyt" näkyy sivulla tämän muutoksen jälkeen (ke1-1 ja ke1-2 haarasta `claude/ke1-1`, c9d43e05, kun #2263 on yhdistetty). Fysiikassa väitteet ovat omia tekstejä (`itsearvio/<kieli>.json`). Selkosuomi käyttää silloin suomen väitteitä, kuten fysiikassa.

| Luku · väite | Nyt | Ehdotus (fi) | Ehdotus (en) |
|---|---|---|---|
| ke1-1 · 1 | Opin lukemaan kemikaalipakkauksen varoitusmerkit ja ohjeet. | Osaan lukea kemikaalipakkauksen varoitusmerkit ja ohjeet. | I can read the hazard pictograms and instructions on a chemical package. |
| ke1-1 · 2 | Opin valitsemaan tilanteeseen sopivat suojavarusteet. | Osaan valita tilanteeseen sopivat suojavarusteet. | I can choose protective equipment that suits the situation. |
| ke1-1 · 3 | Opin arvioimaan, voiko turvallisuustiedon lähteeseen luottaa. | Pystyn arvioimaan, voiko turvallisuustiedon lähteeseen luottaa. | I can evaluate whether a source of safety information can be trusted. |
| ke1-2 · 1 | Opin kuvaamaan, miten kemiaa käytetään eri ammateissa. | Osaan kuvata, miten kemiaa käytetään eri ammateissa. | I can describe how chemistry is used in different occupations. |
| ke1-2 · 2 | Opin etsimään sinua kiinnostavaan työhön johtavan koulutuksen. | Osaan etsiä minua kiinnostavaan työhön johtavan koulutuksen. | I can find the education that leads to a job that interests me. |
| ke1-2 · 3 | Opin arvioimaan, voiko ala- tai opintotietoa antavaan lähteeseen luottaa. | Pystyn arvioimaan, voiko ala- tai opintotietoa antavaan lähteeseen luottaa. | I can evaluate whether a source of career or study information can be trusted. |
| ke1-3 · 1 | Opin päättelemään atomin ja ionin protonien, neutronien ja elektronien lukumäärät. | Osaan päätellä atomin ja ionin protonien, neutronien ja elektronien lukumäärät. | I can work out the numbers of protons, neutrons and electrons in an atom and an ion. |
| ke1-3 · 2 | Opin piirtämään atomin elektronikuorimallin. | Osaan piirtää atomin elektronikuorimallin. | I can draw the electron shell model of an atom. |
| ke1-3 · 3 | Opin selittämään liekin värin elektronien energiatasojen avulla. | Pystyn selittämään liekin värin elektronien energiatasojen avulla. | I can explain flame colour using the energy levels of electrons. |
| ke1-4 · 1 | Opin lukemaan alkuaineen tiedot jaksollisesta järjestelmästä. | Osaan lukea alkuaineen tiedot jaksollisesta järjestelmästä. | I can read the information about an element from the periodic table. |
| ke1-4 · 2 | Opin päättelemään ulkoelektronien lukumäärän ryhmän numerosta. | Päättelen ulkoelektronien lukumäärän ryhmän numerosta. | I can work out the number of outer electrons from the group number. |
| ke1-4 · 3 | Opin ennustamaan alkuaineen ominaisuuksia sen paikan perusteella. | Osaan ennustaa alkuaineen ominaisuuksia sen paikan perusteella. | I can predict the properties of an element from its position. |
| ke1-5 · 1 | Opin luokittelemaan aineita puhtaisiin aineisiin ja seoksiin. | Luokittelen aineita puhtaisiin aineisiin ja seoksiin. | I can classify substances as pure substances and mixtures. |
| ke1-5 · 2 | Opin erottamaan hiukkasmallista alkuaineen, yhdisteen ja seoksen. | Erotan hiukkasmallista alkuaineen, yhdisteen ja seoksen. | I can tell an element, a compound and a mixture apart in a particle model. |
| ke1-5 · 3 | Opin päättelemään mittauksesta, onko neste puhdas aine vai seos. | Pystyn päättelemään mittauksesta, onko neste puhdas aine vai seos. | I can decide from a measurement whether a liquid is a pure substance or a mixture. |
| ke1-6 · 1 | Opin valitsemaan seokselle erotusmenetelmän aineiden ominaisuuksien perusteella. | Osaan valita seokselle erotusmenetelmän aineiden ominaisuuksien perusteella. | I can choose a separation method for a mixture from the properties of the substances. |
| ke1-6 · 2 | Opin määrittämään seoksen osien osuudet punnitsemalla. | Osaan määrittää seoksen osien osuudet punnitsemalla. | I can determine the proportions of the parts of a mixture by weighing. |
| ke1-6 · 3 | Opin tulkitsemaan kromatogrammia. | Tulkitsen kromatogrammia. | I can interpret a chromatogram. |
| ke1-7 · 1 | Opin laskemaan yhdisteen moolimassan kaavasta. | Osaan laskea yhdisteen moolimassan kaavasta. | I can calculate the molar mass of a compound from its formula. |
| ke1-7 · 2 | Opin muuntamaan massan ainemääräksi ja ainemäärän massaksi. | Muunnan massan ainemääräksi ja ainemäärän massaksi. | I can convert mass into amount of substance and back. |
| ke1-7 · 3 | Opin arvioimaan, montako hiukkasta näytteessä on. | Pystyn arvioimaan, montako hiukkasta näytteessä on. | I can estimate how many particles a sample contains. |
| ke1-8 · 1 | Opin laskemaan liuoksen massaprosentin. | Osaan laskea liuoksen massaprosentin. | I can calculate the mass percentage of a solution. |
| ke1-8 · 2 | Opin laskemaan konsentraation ainemäärästä ja liuoksen tilavuudesta. | Osaan laskea konsentraation ainemäärästä ja liuoksen tilavuudesta. | I can calculate the molar concentration from the amount of substance and the volume of the solution. |
| ke1-8 · 3 | Opin vertailemaan liuosten pitoisuuksia. | Pystyn vertailemaan liuosten pitoisuuksia. | I can compare the concentrations of solutions. |
