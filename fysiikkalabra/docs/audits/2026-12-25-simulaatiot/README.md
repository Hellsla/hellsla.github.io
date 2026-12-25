# FY1–FY8:n simulaatioiden viimeistely (työjono 111, B 1034)

Opettajan toimeksianto 2026-12-25: viimeistellä FY1–FY8:n simulaatiot suomalaisen lukion fysiikan avoimeksi
simulaatiokirjastoksi. Järjestys: fysikaaliset virheet → käytettävyys ja yhdenmukaisuus → pedagogiset lisät.

## Toimeksiannon työvaiheet ja lähtötilanne

| Vaihe | Lähtötilanne (ei rakenneta uudelleen) | Tehtävä |
|---|---|---|
| 1 Inventointi | 97 simulaatiosivua FY1–FY8 | `inventaario.md`: rivi simulaatiota kohti |
| 2–3 Fysiikka | 110.10: vähintään yksi itse laskettu arvo simulaatiota kohti, 6 vikaa korjattu | yhtälöt, yksiköt, etumerkit, säilymislait, ääritapaukset, pätevyysalue koodista |
| 4 Animaatio, kuvaaja, lukemat | ei verrattu järjestelmällisesti | sama tila kolmessa esityksessä |
| 5 Yhdenmukaisuus | `templates/sim-embed.js`, jono 10 ja 53 | poikkeamien lista, korjaus vain perustellusti |
| 6 Mobiili, saavutettavuus, suorituskyky | CI + 110.10 (`selain.md`) | avoimet: pienet nimiöt, canvasin tekstivastine, suorituskyky |
| 7 Tutkimustehtävät | 237 koetta, ennusteet, selitystehtävät | mallivastaukset ja palaute simulaation lukemia vastaan |
| 8 Avoimet tehtävät, mallin rajat, aineisto | mallilaatikot; avoimia ei ole | ehdotukset vain perusteltuihin, tekstit opettajalle |
| 9 Vienti | "Kopioi taulukko" kaikissa; CSV-tuki (`export`) valmiina, ei kytketty | CSV käyttöön |
| 10 Kirjasto | `simulaatiot.html`: aidot esikatselukuvat, linkit `#tutki` | haku ja suodattimet |
| 11 Demotila, koko näyttö | "Suurenna" käyttää koko näyttöä | opettajan demonstraatiotila |
| 12 Testit | `test_sims.py`, `test_inquiry.py`, `check_layout.py`, `check_a11y.py` | puuttuvat laskenta- ja käyttöliittymätestit |

## Periaatteet (opettaja)

LOPS 2019 · vakiintunut suomenkielinen termistö · nykyinen visuaalinen identiteetti · ei koristeita eikä turhaa
monimutkaisuutta · toimivia tehtäviä ei korvata geneerisillä · todellinen ja simuloitu aineisto erotetaan · mallin
tulosta ei esitetä riippumattomana kokeellisena todisteena · sekä heikommat että korkeisiin arvosanoihin tähtäävät ·
yhteiset komponentit, mutta aihekohtaiset erityispiirteet säilyvät.

## Rajat

- Uudet tekstit, tehtävät ja ulkoasun muutokset: ehdotus (NYT/UUSI, kuva) opettajalle ennen käyttöönottoa.
- Lukijat kirjoittavat vain raportin. Korjaukset tekee kurssin tekijä, kun jonon 110 kurssihaara on valmis (sama kurssi peräkkäin).
- Verrataan aina haaran 110 tilaan (`claude/korjauslista-fyN`, simulaatiot `claude/korjauslista-selain`), ei pelkkään mainiin.
- Pysyvät osoitteet ja tallennettu edistyminen säilyvät. Desimaalipilkku/-piste simulaatioissa: ei muuteta (opettajan päätös).
- Voimanuolet: ei irti kappaleesta; työntö-, paine- ja vastusvoiman kärki koskettaa kappaletta (B 815, B 820, B 920).

## Raportin muoto (`FYn.md`), taulukko simulaatiota kohti

Simulaatio · havaittu ongelma (tiedosto:rivi, toisto) · luokka P0 fysiikka / P1 käytettävyys / P2 pedagogiikka · korjaus ·
perustelu · testi · jäljellä. Virheettömästäkin rivi: mitä tarkistettiin ja millä laskulla. Vain oman laskun tai
ajon vahvistamat viat ovat vikoja; epävarmat merkitään epävarmoiksi.
