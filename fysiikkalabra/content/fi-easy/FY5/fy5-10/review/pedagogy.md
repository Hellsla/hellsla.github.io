VERDICT: PASS
CONTENT-HASH: 3e3c7592f8d7c322

## Blocking

(none)

## Polish

- lesson.md, Ydinajatus (kappale "Aalto on etenevä häiriö") — kappale on pitkä ja sisältää slotin ulkopuolisia sivupolkuja (kaasun lämpöliike, pinta-aallon ajautuminen); kuuden lauseen "ideaalinen malli" -varaus riittäisi. Pilko kahteen kappaleeseen tai siirrä poikkeukset yhteen lyhyeen huomautukseen.
- lesson.md, "Nopeus riippuu väliaineesta, taajuus lähteestä" — dispersio ja tsunami (aallon nopeus kasvaa meren syvyyden mukana) ylittävät tavoitteen "poikittainen/pitkittäinen, v = fλ" ja kuormittavat helpon tason lukijaa. Poista tai tiivistä yhteen lauseeseen.
- inquiry.json, koe-1 intro ("Kirjaa mittaus") ja koe-2, koe-3 — sim-arvot ovat mallin arvoja, ei mittauksia (inquiry-spec). Käytä "kirjaa arvo" / "kirjaa rivi"; johtopäätöksen malli sanoo jo "mallin arvoja".
- inquiry.json, tarkistus-1 — kahden narun liitos tuo väliaineen vaihdon (taajuus säilyy), joka kuuluu vasta myöhempään lukuun. Tehtävä on hyvä käsitetesti, mutta mainitse tehtävänannossa, ettei heijastumista tarkastella; muuten sisältö on slotin reunalla.
- inquiry.json, koe-3 — ei omaa ennustetta; ennuste 2 kattaa vain taajuuden. Lisää kokeen introon yksi lause ("Ennusta ensin: kasvaako vai pieneneekö λ, kun jännitys pienenee?"), jotta tulos ei tule yllätyksenä.

## Checked

- Polku: kertaus (f, T) -> ennuste -> sim -> koe -> teoria -> esimerkki -> tarkistus; avauskysymys ("mikä kulki kädestä tolpalle") vastataan vasta ennusteiden jälkeen (pohdi).
- Ennuste 1: neljä kuvallista vaihtoehtoa (390 px -kaappaus), kuvat tunnistettavia, oranssi nuoli + muoto, ei vain väri; kuvat eivät paljasta oikeaa vastausta etukäteen.
- Ennusteet 1 ja 2 ovat kumottavissa kokeilla (xFront, dyMax/dxMax; lambda, v); väärien vaihtoehtojen palaute korjaa virhekäsityksen.
- Sim 390 px: aaltokuva, P-kuvaaja ja lukemat mahtuvat; Käyttöohje, Mallin oletukset ja Laskennan selitys nimettyjen laatikoiden takana.
- Kokeissa vain yksi muuttuja (aalto / f / jännitys), muut lukittu; koe 2 antaa fλ = v -taulukon, jota johtopäätös käyttää.
- Esimerkki porrastettu (7 vaihetta), pulssista nopeus, sitten λ; järkevyystarkistus mukana; ei toista tehtäviä.
- Siirtotehtävä: kolme vihjettä, virhepalaute (25, 9) nimeää todelliset virheet; ratkaisu seurattavissa.
- Etsi virhe (t,y vs x,y) tukee kuvaajaerottelua; tarkistus-2 (kuva) vaatii kuvan lukemisen, virhearvot todellisia.
- Suomi: termit (aallonpituus, pitkittäinen, väliaine) vastaavat sanastoa; kielioppivirheitä ei löytynyt. Poistumislippu testaa ydinajatuksen.
- Sisältö pysyy slotin sisällä (poikittainen/pitkittäinen, v = fλ), työmäärä noin tunti; harjoituksia ei arvioitu.
