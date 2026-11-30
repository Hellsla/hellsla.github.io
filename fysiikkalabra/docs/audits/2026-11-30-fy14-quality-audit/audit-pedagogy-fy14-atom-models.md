VERDICT: PASS
CONTENT-HASH: 67800f3e1f9a72ef

Auditointi (pedagogiikka, täysi katselmus), yksikkö fy14-atom-models (en). Hash tarkistettu `units.py hash`: täsmää. Huomio: pakettiin ei kuulu `sovella/tasks.json` (deterministinen tarkistus: "No such file"), joten arvioin yksikön tehtävät inquiry.json:n Sovella- ja Tarkista-vaiheessa; erillistä moduulin lopun tehtäväsarjaa ei ollut arvioitavana. 75 min:n fysiikkayksikkö.

## Critical
- Ei löytynyt.

## Major
- [Major] inquiry.json stage `sovella`: oppilaan oma laskettava tehtävä on yksi (`blue-line`, siirtymä 5→2) ja valinnainen `find-error`. Työstetty esimerkki ("closest approach", Coulombin energia) mallintaa eri laskun kuin oppilaan tehtävä; teacher.md myöntää tämän ("the worked example models a different calculation"). Esimerkin menetelmää (energiansäilyminen, E_p = kq₁q₂/r) ei harjoittele yksikään oppilastehtävä, vain `check-explain` käyttää sen lukua. Korjaus: lisää tehtävä, jossa oppilas laskee lähimmän etäisyyden toiselle energialle tai ytimelle (esim. protoni vs alfa), tai siirrä Bohr-laskun malliesimerkki esimerkin viereen.
- [Major] Bohrin kolmas ajatus ("A photon can be absorbed only if its energy is exactly the difference") esitetään tekstissä, mutta mikään tehtävä, ennuste tai tarkistus ei käytä sitä. Absorptio mainitaan vain teacher.md:n laajennuksessa (Auringon tummat viivat). Tämä on opintokokonaisuuden tavoite ilman näyttöä. Korjaus: yksi valinta- tai selitystehtävä absorptiosta (esim. miksi 2 eV fotoni ei kelpaa).

## Minor
- [Minor] `foil-read` (interpret): kysymys "Why did almost every alpha particle ... go nearly straight through" on vastattavissa tekstistä; kuvio (polut eri b-arvoilla) ei ole välttämätön. Kysy esim., mikä polku vastaa takaisinpomppausta ja millä b:llä, tai pyydä lukemaan raja-arvo kuvasta.
- [Minor] `pred-gold`: ennustetta edeltävä hook mainitsee "tiny negative electrons ... raisins in a pudding" ja paljastaa jo sen, mitä Thomsonin malli ennustaa; ennuste on kuitenkin argumentoitava ja vastausvaihtoehdot ovat hyviä (Thomson, kiinteä pallo, kaikki pysähtyvät). Palautteet korjaavat harhakäsityksen eivätkä vain toista vastausta.
- [Minor] `compare-spectra`: oppilas ei näe spektrejä itse (vain kuva ja taulukko), ellei opettaja näytä purkausputkea (teacher.md ehdottaa). Havainto kannattaisi sitoa kuvaan tai demoon eksplisiittisesti sivulla.
- [Minor] Tehtävien tolerance-arvot (1,889 / 0,01; 434 / 0,01) ovat sivulla näkymättömiä; tarkista, että `blue-line` hyväksyy pyöristetyn vastauksen 434 kun ratkaisu antaa 434,2.
- [Minor] Common misconception, kolmas kohta ("think that the electric repulsion stops the alpha particles in Thomson's atom too") on sanamuodoltaan hankala: se kuvaa harhan, jota oppilas ei ole aiemmin kohdannut.

## Vahvuudet
- Hook (suljettu laatikko ja marmorit) ja kaksi ennustetta; ennusteen 2 "bigger jump" rakentaa Bohr-mallin ilman liian aikaista paljastusta (`reveal` vasta teoriasta).
- Yhtenäinen lanka: punaisen viivan fotonienergia 1,89 eV lasketaan Tutki-vaiheessa, ja `back-to-predictions` pyytää tarkistamaan E₃−E₂ samaan lukuun; mittaustaulukko (NIST) ja malli yhdistyvät.
- `find-error` ja virheellisten arvojen palaute (väärä taso, väärä neliö) kohdistuvat todellisiin virheisiin; check-2 on hyvin suunniteltu (tasot tiivistyvät yläosassa).
- Fuusioyhteys (`check-explain`) käyttää esimerkin lukua ja valmistaa Fotoni-käyntiä; sanasto- ja kielitukea on runsaasti.
- Työstetty esimerkki on vaiheistettu ja järkevyystarkistus on aito (8,3 MeV, ytimen säde 7 fm < 27 fm).

## Scores
2 Conceptual clarity: 4
3 Pedagogical effectiveness: 4
4 Exercise quality and variety: 3
5 YO examination readiness: 3
6 Experimental reasoning and data analysis: 3
10 Accessibility and phone use of tasks (pedagogy part): 4

Context: arviolta noin 60 k tokenia.
