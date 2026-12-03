# Pedagoginen audit: fy14-nucleus (en), kierros 1, audit-tila (full)

Yksikön sisältöhash (`units.py hash`, ajettu alussa): 476b716cdaff8142. Arvioitu paketin tekstien perusteella (unit.md, inquiry.json, teacher.md). Erillistä Sovella itsenäisesti -tehtäväsarjaa (`sovella/tasks.json`) yksiköllä ei ole; paketin tarkistus kertoo tiedoston puuttuvan, joten "Sovella" tarkoittaa tässä inquiryn Esimerkit-vaihetta. Kaappauksia ei avattu, koska arvio koskee tekstejä ja tehtävien rakennetta.

## Critical
Ei löydetty.

## Major
1. **Vaihe `selita`, `## The force that holds the nucleus`, vs. tehtävä `coulomb` (`sovella`).** Teoria sanoo: "the electric repulsion of two protons is huge, about $58\ \text{N}$ at $2\ \text{fm}$". Tehtävä `coulomb` pyytää laskemaan täsmälleen tämän: kaksi protonia $2{,}0\ \text{fm}$:n päässä, vastaus $57{,}7\ \text{N}$. Vastaus paljastuu siis ennen kuin opiskelija toimii. Tehtävästä tulee tarkistus, ei soveltamista. Ratkaisun järkevyysosio "$58\ \text{N}$ is about the weight of a $6\ \text{kg}$ bag" on silti hyvä. Korjausehdotus: poista teoriasta tarkka arvo ("huge") tai vaihda tehtävän etäisyys (esim. $1{,}4\ \text{fm}$) ja pyydä lisäksi vertaamaan voimaa painovoimaan ($G m_\text{p}^2/(k e^2)$ on jo teacher.md:n laajennusidea).

## Minor
1. **Ennuste `pred-glue` (vahva voima) ei saa evidenssiä.** `reveal.after` on `theory-forces`. Tutki-vaiheessa mikään ei koske ennustetta, paitsi builderin tehtävä 6 (2 protonia ilman neutroneja), ja sekin vain vihjaa. Selitys annetaan tekstinä. Kilpailevat mallit ovat hyvät ja palautteet korjaavat harhakäsityksiä (elektronit ytimessä ennen 1932, neutroni "kumoaa varauksen"). Se on kuitenkin väite eikä todiste. Ehdotus: lisää yksi aineistopyyntö, esimerkiksi taulukko, jossa on voimien suuruudet ja kantamat, tai builder-tehtävä, jossa opiskelija vertaa tulosta ennusteeseensa.
2. **Ennuste `pred-neutron` on kevyt, ja tutkimus kertoo vastauksen.** Builder-tehtävä 1 sanoo: "Build **deuterium**, the isotope of hydrogen with mass number $A = 2$". Opiskelija suorittaa ohjeen eikä testaa omaa ennustettaan. Ehdotus: aloita tehtävällä "Add a neutron to $^{1}_{1}\text{H}$ and read the name", ja nimeä deuterium vasta tuloksessa (`done`).
3. **Käsitteet ennen teoriaa.** Ennusteet ja builder käyttävät sanoja $Z$, $N$, $A$, "isotope", "deuterium" ja merkintää $^{3}_{1}\text{H}$ ennen kuin teoria (`theory-main`) määrittelee ne. `prior` mainitsee vain Rutherfordin ytimen ja Coulombin lain. Builder näyttää nimen ja merkinnän, mutta kaappausta ei avattu. Ehdotus: lisää `prior`-listaan protoni- ja neutroniluvun käsite, jos kurssin aiempi luku (FY8:n ydinluku) ne opettaa, tai selitä $Z$ ja $N$ ennusteen 1 yhteydessä.
4. **Kaava $R = r_0 A^{1/3}$ esiintyy vain esimerkissä.** Teoria ei selitä, miksi säde kasvaa kuutiojuurena (vakiotiheys), ja yhteys yhteenvedon tiheyteen $2 \cdot 10^{17}\ \text{kg/m}^3$ jää opiskelijan pääteltäväksi. Esimerkin laskenta on oikein: tarkistin $R = 4{,}59\ \text{fm}$, $\rho = 2{,}29 \cdot 10^{17}\ \text{kg/m}^3$ ja järkevyysluvut. Ehdotus: yksi lause "jos $\rho$ on vakio, $V \propto A$, joten $R \propto A^{1/3}$".
5. **Soveltaminen on ohut.** Vaihe `sovella` sisältää yhden suoran sijoitustehtävän (`coulomb`, kaava ja vakiot annettu) ja yhden valinnaisen virheenetsintätehtävän. Esimerkki (Fe-56) toistaa builderin tehtävän 5 ja taulukon rivin. Itsenäistä siirtoa ei ole (esim. tuntematon ydin tai kuvaaja $N$ vs. $Z$ ja selitys kuvaajan poikkeamalle suoralta $N = Z$). Ehdotus: korvaa `find-error` tai lisää ytimen koon ja tiheyden tehtävä toiselle ytimelle ilman kaavaa.
6. **Stabiilisuusväite ja taulukon ratkaisu.** `stable-table`-ratkaisu sanoo "The heaviest stable nucleus has the most extra neutrons", ja teoria sanoo "Above lead, no amount of neutrons makes a nucleus fully stable". Taulukossa on vain seitsemän ydintä, ja $^{209}\text{Bi}$ jää pois. Muotoile "among the nuclei in the table" tai "the heaviest in the table". Fysiikan puolesta tämä kuuluu tieteelliselle arvioijalle.
7. **Syy $N \approx Z$ kevyille ytimille jää väitteeksi.** Teksti kertoo, mikä pakottaa raskaat ytimet neutronirikkaiksi, mutta ei sitä, miksi kevyissä $N \approx Z$ eikä enemmän neutroneja. Kirjaa, että tämä on tarkoituksellisesti rajattu pois, tai lisää yksi lause ("a nucleus with too many neutrons of one kind is not stable, a deeper reason belongs to later study").
8. **Arviointikriteerit.** `builder-conclusion` ja `check-explain` sisältävät kriteerin "uses a sentence starter to argue" tai "uses at least three words of the word bank". Ne arvioivat muotoa eivätkä kysymyksen fysiikkaa. CLIL-yksikössä kielikriteeri on perusteltu, mutta merkitse se kieliarvioksi, ettei se sekoitu fysiikan osaamiseen. Muut kriteerit ovat havaittavia ja tehtävän mukaisia.
9. **Työmäärä.** Opettajan aikataulu: Pohdinta ja ennusteet 12 min, joihin kuuluu kolme perusteltua ennustetta, ja Tutki 20 min, johon kuuluvat kuusi builder-tehtävää, taulukko ja parikeskustelu. Aikataulu on tiukka mutta mahtuu 75 minuuttiin, kun valinnaiset jäävät pois. Ranskalaisnurkka ja sanasto-osio eivät opeta fysiikkaa, mutta ovat selvästi merkityt oppiaineyhteyksiksi. Ehdotus: harkitse, jätetäänkö ennuste 1 ja 3 yhteen pohdintaan.
10. **Pieniä.** `stable-table`-ratkaisussa "$N/Z = 126 : 82$": käytä jakoviivaa $126/82$. Yhteenveto kirjoittaa "Hydrogen-1" ilman merkintää, vaikka muut ovat merkinnällä.

## Mikä toimii (todennettu)
- Pohdinta (stadion-vertaus, mitat täsmäävät: ydin noin $1{,}7$–$3{,}7\ \text{mm}$) kutsuu kysymään, miksi protonit pysyvät yhdessä; kertauskysymys (Rutherford) ja sen harhakäsityspalautteet ovat täsmällisiä, myös elektroni on noin 7300 kertaa kevyempi kuin alfa-hiukkanen.
- Ennusteissa on harhakäsityksiin perustuvat vaihtoehdot (neutroni kumoaa varauksen, elektronit ytimessä, painovoima) ja palaute korjaa syyn eikä toista vastausta. Palaute avautuu sitoutumisen jälkeen.
- Esimerkki on vaiheistettu seitsemään vaiheeseen, symbolinen ratkaisu ennen lukuja, järkevyysarvio ja pienet luvut tarkistettu laskemalla.
- Tarkistuskysymykset: check-1 ja check-2 testaavat käsitteitä ja $A$/$N$-sekaannusta, ja jokaisen väärän vaihtoehdon palaute nimeää virheen. `check-explain` testaa isotooppi-käsitystä (sama $A$, eri $Z$) ja vaatii vaihtoehtoisen isotoopin nimeämistä.
- `coulomb`-ratkaisu täyttää seitsemän kohdan mallin, ja "mistakes"-arvot vastaavat oikeita virheitä (jako $r$:llä, yksikkömuunnos).
- Kokonaisuus kuuluu yhteen: kolme ennustetta palautetaan vaiheessa `back-to-predictions` avauskysymykseen.

## Checked
Luettu koko paketti (unit.md, inquiry.json, teacher.md, unit.json). Laskettu uudelleen: $\rho$ Fe-56, $R$, $\rho$/rauta, teelusikka, $N/Z = 1{,}54$, $\text{Coulomb } 57{,}7\ \text{N}$ ja stadion-vertaus. Ei avattu: kaappauksia, builderin simulaatiota (ennuste 1:n rinnastusta ei voitu testata), `docs/pedagogiikka.md`. Hash lopussa sama kuin alussa (476b716cdaff8142, ajettu alussa; tiedostoja ei muokattu).

## Scores
- 2 Conceptual clarity: **4** (ydinidea, kuvat ja harhakäsitykset kunnossa; $R \propto A^{1/3}$ ja $N \approx Z$ kevyillä väitteinä)
- 3 Pedagogical effectiveness: **3** (kolme ennustetta, mutta `pred-glue` jää ilman evidenssiä ja `pred-neutron` on ohjattu; Coulombin vastaus paljastuu teoriassa)
- 4 Exercise quality and variety: **3** (yksi sijoitustehtävä, valinnainen virheenetsintä; ratkaisut täydelliset)
- 5 YO readiness: **3** (itsenäistä soveltamista ei ole; Sovella itsenäisesti -sarjaa ei yksiköllä)
- 6 Experimental reasoning and data analysis: **3** (aito, merkitty data ja päättely taulukosta, ei epävarmuutta eikä muuttujien hallintaa)
