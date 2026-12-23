VERDICT: PASS
CONTENT-HASH: 99ecd8bba072ba20

## Blocking
Ei ole.

## Polish
- Koetilan Osan I laskussa Lähellä antaa 1 p ja väärä tulos 0 p, mutta itsearviointiohje antaa 1 p oikeasta menetelmästä. Uusi lause voisi mainita, että Osan I laskut kannattaa tarkistaa itse.

## Checked
Delta fe83f213..fd6c6703. s9 a: tehtävänanto pyytää nyt jatkon 6,0 km:iin ja vakioiden merkityksen, jotka pisteytys jo vaati; kohdat summautuvat 6 p ja mallivastaus sisältää molemmat. s5 e: tehtävä, pisteytys ja ratkaisu sanovat saman. Koetilan väitteet tarkistettu (templates/koetila.js, selfassess.js, scripts/koetila.py): vastaukset ja omat pisteet tallentuvat vain selaimen localStorageen, ja sivu laskee summan valintasääntöjen mukaan.

Toinen delta fd6c6703..79a4b6f0: opettajan sivun tallennusvirke nimeää nyt sivun eikä vain koetilaa, mikä pitää paikkansa (lesson.js ANS_KEY, koetila.js). s5 e:n pisteytysvirke tiivistetty, merkitys sama kuin tehtävässä ja ratkaisussa.
