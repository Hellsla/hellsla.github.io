VERDICT: PASS
CONTENT-HASH: d67a599230051bd6

## Blocking
Ei ole.

## Polish
- Koetilan Osan I laskussa Lähellä antaa 1 p ja väärä tulos 0 p, mutta itsearviointiohje antaa 1 p oikeasta menetelmästä. Uusi lause voisi mainita, että Osan I laskut kannattaa tarkistaa itse.
- unit.md: virkkeen "Muuten laske pisteet itse" voi lukea viittaavan merkitsemiseen. Selvempi: "Jos et käytä koetilaa, laske pisteet itse."

## Checked
Delta fe83f213..fd6c6703. s9 a: tehtävänanto pyytää nyt jatkon 6,0 km:iin ja vakioiden merkityksen, jotka pisteytys jo vaati; kohdat summautuvat 6 p ja mallivastaus sisältää molemmat. s5 e: tehtävä, pisteytys ja ratkaisu sanovat saman. Koetilan väitteet tarkistettu (templates/koetila.js, selfassess.js, scripts/koetila.py): vastaukset ja omat pisteet tallentuvat vain selaimen localStorageen, ja sivu laskee summan valintasääntöjen mukaan.
