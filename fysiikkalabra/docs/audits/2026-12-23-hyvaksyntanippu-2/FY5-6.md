# Opettajalle: suomenkielisen lähdetekstin kohdat, FY5 ja FY6

Selkosuomen lukemisessa löytyi 20 kohtaa, joissa vika on myös suomenkielisessä tekstissä (`fysiikkalabra/content/fi`).
Näitä ei ole muutettu eikä otettu patch-tiedostoihin, koska suomenkielisen tekstin muutos tarvitsee hyväksyntäsi. Kun
suomi muuttuu, sama kohta korjataan selkosuomeen. Rivit ovat haarojen #1892 (FY5) ja #1894 (FY6) mukaan.

Vastaukseksi riittää esimerkiksi "kaikki" tai "kaikki paitsi 3 ja 9".

## Asia on väärin tai harhaanjohtava

1. **FY5/fy5-7/exercises/exercises.json:263**
   - Nyt: "Arvioi jaksonajan hajontaa puolella mittaustulosten vaihteluvälistä"
   - Ehdotus: "Arvioi jaksonajan hajontaa: ota puolet mittaustulosten vaihteluvälistä ja jaa se kymmenellä"
   - Miksi: mittaustulokset ovat kymmenen heilahduksen aikoja. Ratkaisu jakaa kymmenellä (0,3 s → 0,03 s), tehtävänanto ei.
2. **FY5/fy5-5/inquiry.json:247**
   - Nyt: "kolme merkitsevää numeroa kuten etäisyydessä ja kiertoajassa"
   - Ehdotus: "kolmen merkitsevän numeron tarkkuudella"
   - Miksi: lähtöarvoissa on vähintään neljä merkitsevää numeroa.
3. **FY5/fy5-6/lesson.md:125**
   - Nyt: "Kun satelliitin säde ja kiertoaika mitataan, samasta yhtälöstä voidaan ratkaista myös keskuskappaleen massa $M$."
   - Ehdotus: "Kun satelliitin radan säde ja kiertoaika mitataan, voidaan laskea myös keskuskappaleen massa $M$ (katso seuraava kohta)."
   - Miksi: edeltävässä yhtälössä $T = 2\pi r / v$ ei ole massaa. Mitattava säde on radan, ei satelliitin.
4. **FY5/fy5-15/exercises/solutions.md:252**
   - Nyt: "ilman ääntä vaimentava vaikutus, … tuuli ja lämpötilakerrokset sekä heijastukset rakennuksista voivat poiketa mallista"
   - Ehdotus: "ilman ääntä vaimentavan vaikutuksen, … tuulen ja lämpötilakerrosten sekä rakennusten heijastusten takia todellinen taso voi poiketa mallista"
   - Miksi: taso poikkeaa mallista, ei tuuli.
5. **FY6/fy6-2/inquiry.json:338**
   - Nyt: "virtamittarin pieni resistanssi ohittaa lampun rinnalla"
   - Ehdotus: "rinnalle kytketyn virtamittarin pienen resistanssin takia virta ohittaa lampun"
   - Miksi: virta ohittaa lampun, ei resistanssi.
6. **FY5/fy5-3/exercises/solutions.md:280**
   - Nyt: "$458 \cdot \dfrac{25}{58} = 197$, kuten lasketussa lopussa"
   - Ehdotus: "$458 \cdot \dfrac{25}{58} \approx 197$, pyöristystä lukuun ottamatta sama kuin laskettu lopun arvo $198\,\tfrac{1}{\text{min}}$"
   - Miksi: lopun arvo on laskettu ratkaisussa luvuksi 198, ei 197.

## Turvallisuusohjeen sanamuoto

7. **FY6/fy6-15/inquiry.json:265**
   - Nyt: "työmaalla johto puretaan kelalta kokonaan"
   - Ehdotus: "työmaalla johto pitää vetää kelalta kokonaan auki"
   - Miksi: ohje näyttää toteamukselta, ja "puretaan" voi tarkoittaa johdon hajottamista.
8. **FY6/fy6-15/lesson.md:113**
   - Nyt: "Junien ajojohdossa jännite on $25\,\text{kV}$, joten vaunujen katolle ei kiivetä."
   - Ehdotus: "Junien ajojohdossa, joka kulkee radan yläpuolella, jännite on $25\,\text{kV}$, joten vaunujen katolle ei saa kiivetä."
   - Miksi: kielto näyttää toteamukselta, eikä ajojohtoa selitetä.

## Lause on vaikea ymmärtää

9. **FY5/fy5-9/exit-ticket.json:3**
   - Nyt: "Jousen ja kappaleen jousi vaihdetaan jouseen, jonka jousivakio on nelinkertainen."
   - Ehdotus: "Kappale värähtelee jousen varassa. Jousi vaihdetaan jouseen, jonka jousivakio on nelinkertainen."
10. **FY5/fy5-12/exercises/exercises.json:388**
    - Nyt: "Mitattu kohta $y$ lasketaan kaiuttimien keskinormaalin ja viivan leikkauspisteestä"
    - Ehdotus: "Kohdan paikka $y$ mitataan kaiuttimien keskinormaalin ja viivan leikkauspisteestä"
11. **FY5/fy5-12/inquiry.json:424**
    - Nyt: "voimakkaampi kuin kahden lähes kumoutunut summa"
    - Ehdotus: "voimakkaampi kuin kahden kaiuttimen äänten summa, kun äänet lähes kumoavat toisensa"
12. **FY5/fy5-17/inquiry.json:326**
    - Nyt: "Kaikujen aikaerossa pulssi kulkee sarveiskalvolta verkkokalvolle ja takaisin"
    - Ehdotus: "Kaikujen aikaero on aika, jossa pulssi kulkee sarveiskalvolta verkkokalvolle ja takaisin"
13. **FY6/fy6-9/exercises/solutions.md:251**
    - Nyt: "tämän syytä ei tässä väitetä aineiston syyksi, ja se jää tämän luvun fysiikan ulkopuolelle"
    - Ehdotus: "syytä tähän ei anneta, koska se jää tämän luvun fysiikan ulkopuolelle"
14. **FY6/fy6-9/inquiry.json:214**
    - Nyt: "Mitä nopeampi lataus maksaa?"
    - Ehdotus: "Mitä haittaa nopeammasta latauksesta on?"
    - Miksi: "maksaa" ymmärretään helposti rahaksi.
15. **FY6/fy6-15/exercises/solutions.md:86**
    - Nyt: "järjestys olisi eri, A, B ja C, D"
    - Ehdotus: "järjestys olisi eri: ensin A, sitten B ja C, joiden jännite on sama, ja viimeisenä D"

## Samalla asialla kaksi nimeä tai sana selittämättä

16. **FY5/fy5-13/exercises/exercises.json:367**: "parittomat harmoniset" → "parittomat ominaistaajuudet". Oppitunti ei käytä sanaa harmoninen.
17. **FY5/fy5-14/exercises/solutions.md:51**: "sävelkorkeus" → "äänenkorkeus", joka on oppitunnin sana.
18. **FY5/fy5-10/exercises/solutions.md:126**: "jousen kierteet" → "jousen kierrokset", joka on oppitunnin sana.
19. **FY6/fy6-4/exercises/exercises.json:86 ja 109**: "ideaalinen paristo" → "ihanteellinen paristo", joka on luvun muu nimi.
20. **FY6/fy6-12/exercises/exercises.json:379**: "saapuvat hilalle" → "saapuvat hilalle eli ohuelle metalliverkolle".
