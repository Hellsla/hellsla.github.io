# Pedagogiikka-auditointi: fy14-iron-curtain (en), kierros 1, audit (full)

Yksikköhash (units.py): b94f961ff347095e. Huom: pakettiin merkitty `tasks.json` puuttuu (virhe "No such file"), eikä yksikölle ole erillistä Sovella-tehtäväjoukkoa. Arvioitu yksikön tekstit (unit.md, inquiry.json, teacher.md) yhtenä kokonaisuutena. practice.py hash antaa tyhjän tiivisteen (e3b0c44298fc1c14), joten sitä ei voi käyttää sidontaan.

## Critical
Ei löydöksiä.

## Major

**M1. why-invite: malliratkaisu ja kriteeri osoittavat lähteeseen, joka ei sisällä väitettä.**
Kohde: inquiry.json `why-invite` (prompt, model, criteria).
Todiste: tehtävä sanoo "Use Sources C and D" ja kriteeri "names the source of each reason". Malli kirjoittaa: "Artsimovich invited the British because his result was doubted in the West ... (Source C). He was confident that the result was correct, so he had little to lose." Source C kertoo vain, että Artsimovich teki tarjouksen ja että britit halusivat testata laseriaan. Source C ei kerro Artsimovichin motiivia. Epäilyn syy on Source B:ssä, ja "little to lose" ei ole missään lähteessä. Source D ei sisällä kummankaan osapuolen motiivia. Opiskelija, joka vastaa lähteiden perusteella, ei voi täyttää kriteeriä rehellisesti.
Korjaus: muuta kehote muotoon "Use Sources B and C" ja sano, että Artsimovichin syy pitää päätellä (infer). Vaihtoehtoisesti lisää Source C:hen lause hänen motiivistaan. Poista "little to lose" mallista tai merkitse se päätelmäksi.

**M2. Työmäärä ylittää 75 min, ja sama väite kirjoitetaan viisi kertaa.**
Kohde: inquiry.json sovella- ja tarkista-vaiheet, teacher.md Timing.
Todiste: teacher.md antaa vaiheelle 65–75 min kolme valintatehtävää, kirjoitustehtävän (3–4 virkettä), tiivistelmän ja ranskalaisen nurkan. Sovellan 15 min sisältää laskun (4), roolipelin (8) ja find-errorin (1). Aikaisemmin tulevat vielä think-kirjoitus, why-invite, back-to-predictions ja kaksi ennustetta. Väite "independent verification matters" toistuu report-, find-error-, check-1-, check-write- ja reflect-tehtävissä. Oppitunnilla syntyy kuusi kirjoitettua vastausta ja roolipeli, ja report siirtyy kotitehtäväksi jo suunnitelmassa.
Korjaus: yhdistä report ja check-write yhdeksi tehtäväksi tai tee toisesta valinnainen. Merkitse ranskalainen nurkka valinnaiseksi inquiry.jsoniin eikä vain teacher.md:hen. Poista find-error tai tee siitä uusi tilanne (ks. m3).

## Minor

**m1. thomson-data: keksitty mittaus kerrotaan historiallisena tosiasiana.**
Todiste: prompt sanoo "In Moscow in 1969 the scattered light from T-3 had a width of about 100 nm", mutta source_note kertoo, että arvo on valittu täsmäämään raportoituun lämpötilaan eikä ole artikkelista. Taulukko on laskettu ja merkitty `source: model`, mikä on rehellistä, mutta ennustetta 2 ei voi kumota riippumattomalla datalla, koska rivit ovat samaa kaavaa. Johtopäätös "about 1 keV, the value the Soviet team had claimed" on kehäpäätelmä.
Korjaus: muotoile "Suppose a spectrum of width about 100 nm is measured" ja kysy, mitä lämpötilaa se tukee. Lisää kysymys siitä, miksi taulukko on laskettu eikä mitattu.

**m2. Sovella on ohut: vain yksi laskutehtävä, ja se on suora sijoitus.**
Todiste: kev-kelvin on yksivaiheinen T = E/k_B ilman tulkittavaa lähdettä. report tiivistää lähteet (muistamista), find-error toistaa lähes sanasta sanaan yksikön "Common misconception" -kappaleen. Itsenäinen siirto on vain check-write. Graph-, experiment- ja math-osaaminen ovat ohuesti edustettuina.
Korjaus: lisää tehtävä, jossa tulkitaan uutta tietoa, esim. toinen spektri tai nykyinen ennätysväite (check-write on lähin), tai kysy mitä leveys 100 nm kertoo epävarmuudesta. Vaihda find-error uuteen tilanteeseen (esim. toistomittaus vs. riippumaton menetelmä).

**m3. sort: kohteet luokittuvat sanahahmon perusteella.**
Todiste: kaikki "political circumstance" -kohteet sisältävät KGB, Warsaw Pact, distrust tai Soviet scientist, ja "evidence" -kohteet sisältävät laser, measured tai held. Vaikein ja opettavin tapaus puuttuu: tieteellinen väite, jota ei ole mitattu (esim. "the magnetic method measures the total energy of the electrons" tai Spitzerin epäily).
Korjaus: lisää 1–2 rajatapausta, joista perustelu on kirjoitettava.

**m4. Lähdekritiikki jää mainintaan.**
Todiste: read-guide pyytää arvioimaan lähteen tyypin ja luotettavuuden, mutta mikään tehtävä ei kysy, mitä "summary written for this course" tai muistelmat (Source C:n hehkulamppu-anekdootti) tarkoittavat luotettavuudelle. Teacher.md ohjeistaa tämän vain opettajalle.
Korjaus: yksi kysymys: "Which fact in Source C could not be checked by another scientist?"

**m5. Roolipeli ilman päätepistettä.**
Todiste: tehtävätyyppi `text`, ei kriteereitä eikä purkua. Tulos (päätös) tiedetään jo lähteistä, joten vahvin perustelu on jälkiviisautta.
Korjaus: lisää 1 lause purkuun: "Which argument would have been strongest in 1968, before the result was known?"

**m6. Ennuste 1 on helposti arvattava.**
Todiste: oikea vaihtoehto on ainoa, joka kuulostaa tieteelliseltä; erottelevana distraktorina on vain "repeat" (hyvä ja tarkoituksella käytetty virhekäsitys). Ennuste 2 on perusteltavissa, ja distraktorit ovat hyviä.
Korjaus: lisää väite "A second independent team repeats the magnetic measurement" erottamaan toisto ja eri menetelmä jo ennusteessa.

## Hyvää (ei löydöksiä)
Vaiheet Pohdinta, Ennusta, Tutki, Selitä, Sovella, Tarkista etenevät johdonmukaisesti. Ennusteet paljastuvat vasta lähteiden D ja Thomson-osion jälkeen (reveal.after). Palaute korjaa virhekäsitystä eikä toista vastausta: repeating vs verifying, politiikka vs todiste, spektrin keskiarvon siirtyminen vs leveneminen (check-2). Sanapankit ja lauseenaloitukset tukevat CLIL-kielenopiskelijaa. Laskun ratkaisu noudattaa muotoa Given/Find/Principle ja arvioi järkevyyden. Prerekvisiitit (Doppler) on kirjattu ja tarkistetaan unit.md:ssä ennen käyttöä.

## Scores
| Dimension (EDITORIAL_QUALITY_STANDARD) | Score |
|---|---|
| 2 Conceptual clarity | 4 |
| 3 Pedagogical effectiveness | 4 |
| 4 Exercise quality and variety | 3 |
| 5 YO examination readiness | 3 |
| 6 Experimental reasoning and data analysis | 3 |

Perustelut: 4 (dim 2) ydinajatus ja virhekäsitykset on nimetty, Thomson-mekanismi selitetty ja kuvattu. 4 (dim 3) vahva rakenne, mutta ennuste 1 on heikko ja työmäärä liian suuri (M2). 3 (dim 4) yksi suora sijoituslasku ja päällekkäiset tehtävät. 3 (dim 5) siirto vain check-writessa. 3 (dim 6) data on laskettu ja vain luettua, ei epävarmuutta eikä todellista mittausta.
