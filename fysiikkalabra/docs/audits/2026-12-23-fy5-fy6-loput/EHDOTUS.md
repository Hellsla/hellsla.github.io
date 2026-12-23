# FY5 ja FY6: työn 5d jäljelle jääneet löydökset (ehdotus, ei toteutettu)

Teksteihin ei ole koskettu. Rivit ovat #1756:n ja #1766:n mukaiset. Toteutus niiden yhdistämisen jälkeen.
NYT-tekstit on tarkistettu tiedostoista koneellisesti. UUSI on fi; fi-easy ja en käännetään toteutuksessa.

## A) Väärä tai harhaanjohtava

### A1. fy6-15 L3-04: virtaraja pyöristetty rajan yli
`content/fi/FY6/fy6-15/exercises/solutions.md`

- **NYT:** **Vastaus:** $21\,\text{A}$, kaksi merkitsevää numeroa kuten rajassa $50\,\text{K}$ (kohta a: $k \approx 0{,}30\,\text{K/W}$).
- **UUSI:** **Vastaus:** noin $20{,}5\,\text{A}$. Yläraja ilmoitetaan turvalliselle puolelle: $21\,\text{A}$ ylittäisi jo $50\,\text{K}$:n rajan.
- Miksi: $21\,\text{A}$ antaa $0{,}2974 \cdot 0{,}40 \cdot 21^2 = 52{,}5\,\text{K}$; $20{,}5\,\text{A}$ antaa $50\,\text{K}$. `exercises.json` jo 20,5.

### A2. fy6-15 L3-04 c: sama raja
`content/fi/FY6/fy6-15/exercises/solutions.md`

- **NYT:** $16\,\text{A}$ on pienempi kuin johdon sallima noin $21\,\text{A}$
- **UUSI:** $16\,\text{A}$ on pienempi kuin johdon sallima noin $20{,}5\,\text{A}$
- Miksi: sama kuin yllä.

### A3. fy5-11 aaltoallaskuvan selite ei vastaa kuvaa
`content/fi/FY5/fy5-11/lesson.md`

- **NYT:** Todellisuudessa aalto on raon takana heikompi ja heikkenee sivuille päin; kuvassa se näytetään selvyyden vuoksi samalla kontrastilla, eikä esteestä heijastuvaa aaltoa ole piirretty.
- **UUSI:** Todellisuudessa aalto on raon takana paljon heikompi kuin ennen rakoa, joten sitä on kuvassa vahvistettu. Aalto heikkenee, kun se etenee ja kääntyy sivuille. Esteestä heijastuvaa aaltoa ei ole piirretty.
- Miksi: `ripple_model.py` vahvistaa aaltoa yhdellä kertoimella, mutta se heikkenee yhä; kuvassa reunat ovat selvästi haaleammat. en sanoo samoin ("with the same contrast").

### A4. fy5-10: 2,4 m/s ei sovi "kireään" naruun (myös fi-easy, en "stretched taut")
`content/fi/FY5/fy5-10/lesson.md`

- **NYT:** Pitkä naru on vedetty kireälle pihan poikki.
- **UUSI:** Pitkä, paksu köysi on viritetty löysästi pihan poikki.
- Miksi: $6{,}0\,\text{m} : 2{,}5\,\text{s} = 2{,}4\,\text{m/s}$; kireässä pyykkinarussa nopeus on noin 10 m/s tai enemmän. Luvut eivät muutu. Saman tehtävän muut \"naru\"-sanat vaihdetaan \"köysi\"-sanaksi.

### A5. fy5-15-L2-10: oikean vastauksen palaute ei selitä pyöristystä
`content/fi/FY5/fy5-15/exercises/exercises.json`

- **NYT:** Intensiteetti on teho pinta-alaa kohti, joten se on noin $10^{-6}\,\text{W/m}^2$.
- **UUSI:** Intensiteetti on teho pinta-alaa kohti, noin $8 \cdot 10^{-7}\,\text{W/m}^2$. Kerroin $8$ on yli $3$, joten suuruusluokka on $10^{-6}\,\text{W/m}^2$.
- Miksi: $1{,}0\,\text{mW} : (4\pi \cdot (10\,\text{m})^2) = 7{,}96 \cdot 10^{-7}\,\text{W/m}^2$.

### A6. fy6-1-L3-05 b: välivaihe ei anna tulosta
`content/fi/FY6/fy6-1/exercises/solutions.md`

- **NYT:** $t = \dfrac{1{,}0\,\text{m}}{1{,}92 \cdot 10^{-5}\,\text{m/s}} = 5{,}2 \cdot 10^{4}\,\text{s} = \dfrac{5{,}2 \cdot 10^{4}\,\text{s}}{3600\,\text{s/h}} = 14{,}5\,\text{h}$
- **UUSI:** $t = \dfrac{1{,}0\,\text{m}}{1{,}92 \cdot 10^{-5}\,\text{m/s}} = 5{,}21 \cdot 10^{4}\,\text{s} = \dfrac{5{,}21 \cdot 10^{4}\,\text{s}}{3600\,\text{s/h}} = 14{,}5\,\text{h}$
- Miksi: $5{,}2 \cdot 10^4 : 3600 = 14{,}4$; tarkempi aika $52\,083\,\text{s}$ on $14{,}5\,\text{h}$.

### A7. fy6-4: rinnankytkentä "aina pienempi" ei päde kohdassa R2 = 0
`content/fi/FY6/fy6-4/lesson.md`

- **NYT:** Rinnankytkennän kokonaisresistanssi jää aina pienemmäksi kuin kumpikaan vastuksista;
- **UUSI:** Kun $R_2$ on suurempi kuin nolla, rinnankytkennän kokonaisresistanssi on pienempi kuin kumpikaan vastuksista;
- Miksi: kuvaaja alkaa kohdasta $R_2 = 0$, jossa kokonaisresistanssi on yhtä suuri kuin $R_2$.

### A8. fy6-8: jännitettä E kutsutaan energiaksi
`content/fi/FY6/fy6-8/lesson.md`

- **NYT:** jokaisesta coulombista, jolle lähde antaa energian $E$:n verran, osa $R_\text{s} I$ muuttuu pariston omaksi sisäenergiaksi, ja vain loput $U$ siirtyy ulkoiseen piiriin.
- **UUSI:** lähde antaa jokaiselle coulombille $E$ joulea. Siitä $R_\text{s} I$ joulea muuttuu pariston omaksi sisäenergiaksi, ja vain loput $U$ joulea siirtyy ulkoiseen piiriin.
- Miksi: $E$ on jännite (V = J/C).

### A9. fy6-13: "säilyvät" ilman aikarajaa (mallivastaus ja kriteeri, rivit 579 ja 581)
`content/fi/FY6/fy6-13/inquiry.json`

- **NYT:** joten varaus ja jännite säilyvät.
- **UUSI:** joten varaus ja jännite säilyvät pitkään.
- Miksi: teoria sanoo "pitkään"; todellinen kondensaattori purkautuu hitaasti. Sama lisäys kriteeriin: "varaus ja jännite säilyvät pitkään".

### A10. fy6-10: maadoitusinfluenssi
`content/fi/FY6/fy6-10/lesson.md`

- **NYT:** Jos johde kuitenkin yhdistetään hetkeksi maahan johtimella, osa elektroneista siirtyy maahan tai maasta johteeseen, ja johde jää varatuksi.
- **UUSI:** Jos johde kuitenkin yhdistetään hetkeksi maahan johtimella, osa elektroneista siirtyy maahan tai maasta johteeseen. Kun johdin irrotetaan ensin ja varattu kappale viedään pois vasta sen jälkeen, johde jää varatuksi.
- Miksi: ilman järjestystä väite ei päde.

### A11. fy6-10: eristeen elektronit
`content/fi/FY6/fy6-10/lesson.md`

- **NYT:** Eristeessä elektronit eivät pääse liikkumaan kappaleesta toiseen,
- **UUSI:** Eristeessä elektronit eivät pääse liikkumaan vapaasti paikasta toiseen,
- Miksi: hankauksessa elektroneja siirtyy kappaleesta toiseen (rivi 27).

### A12. fy5-1: "voiman varren suuntainen" sekoittuu termiin voiman varsi
`content/fi/FY5/fy5-1/inquiry.json`

- **NYT:** voiman varren suuntaista
- **UUSI:** avaimen varren suuntaista
- Miksi: voiman varsi tarkoittaa kohtisuoraa etäisyyttä. Vaihda vain nämä sanat; virkkeen loppu tarkistetaan toteutuksessa.

### A13. fy5-14: "leveimmillään" voi tarkoittaa vaakasuuntaa (tehtävä, rivit 282 ja 296)
`content/fi/FY5/fy5-14/inquiry.json`

- **NYT:** täytetty alue on leveimmillään
- **UUSI:** täytetty alue on korkeimmillaan
- Miksi: kuvaajassa voimakkuus näkyy pystysuunnassa. Sama rivillä 296: "(täytetty alue korkeimmillaan)".

### A14. fy5-14: laulettu vokaali ei ole "soitettu"
`content/fi/FY5/fy5-14/inquiry.json`

- **NYT:** Mikä on soitetun sävelen perustaajuus
- **UUSI:** Mikä on lauletun sävelen perustaajuus
- Miksi: opiskelija lauloi vokaalin.

### A15. fy5-14: kirjoitusvirhe kuvan vaihtotekstissä
`content/fi/FY5/fy5-14/lesson.md`

- **NYT:** äänirauralla
- **UUSI:** ääniraudalla
- Miksi: kirjoitusvirhe.

### A16. FY6 Sovella: "lähtee levossa"
`content/fi/FY6/sovella/tasks.json`

- **NYT:** lähtee levossa
- **UUSI:** lähtee levosta
- Miksi: sija.

### A17. FY6 Sovella s2: "Jos sulaketta ei olisi" antaa ymmärtää, että sulake estää 15 W:n heti
`content/fi/FY6/sovella/solutions.md`

- **NYT:** Jos sulaketta ei olisi, kaapeliin siirtyisi
- **UUSI:** Niin kauan kuin sulake ei ole palanut, kaapeliin siirtyy
- Miksi: kaapeli ottaa saman tehon sulakkeen kanssa, kunnes sulake palaa. Lisäksi d-kohta ei sano suoraan, toimiiko suoja: lisää vastaukseen \"Sulake ei katkaise näin pientä ylivirtaa luotettavasti.\"

### A18. en FY6 Sovella s2: "Also accepted" sisältää kohdan, jota fi:ssä ei ole
`content/en/FY6/sovella/solutions.md`

- **NYT:** - In part d the voltage of the lamps ($8.6\,\text{V}$) may also be calculated and it may be stated that the lamps shine dimmer than before.
- **UUSI:** (rivi poistetaan)
- Miksi: fi ja fi-easy -listoissa ei ole sitä; sama asia on jo ratkaisussa.

### Laskettu uudelleen, ei virhettä
- FY5 Sovella s1b, 2580 ja 2579 kg: $1\,012\,020 : (9{,}81 \cdot 40) = 2579{,}0$; 2580 on sama kolmella numerolla.
- FY5 Sovella s3d, 14 ja 15 g: 14 g on suoran leikkauskohdasta ($0{,}028 : 1{,}984$), 15 g on mallin $45\,\text{g} : 3$. Ratkaisu hyväksyy molemmat.
- FY5 fy5-6, Maan massa rivillä 135: edellinen kappale ja esimerkki puhuvat Maasta; täsmennys on tyyliasia (B).

## B) Tyyli ja pituus (vain otsikot, ei uusia tekstejä)

- FY5 Sovella: s2a tehtävänanto paljastaa mallin; s1c 1,9 t pisteitä ei kysytä; "1200 kNm" ja 392,4 m²/s² selittämättä; s3c epävarmuuden sanamuoto; s4 signaalin lämpötila; s4d oletukset; s1d/s2d listat viivariveinä; Jupiter-kuvan nimiöt; en "on the orbit of Io".
- fy5-2 lesson:64 vertaus "tapa / varsi". fy5-3 kierrostaajuus ja pyörimistaajuus. fy5-6: Maan massa sanomatta, "samasta yhtälöstä M" (rivi 125), :149 lihavoinnit, :203 toisto, ennuste-2:n palaute, Esimerkki 2:n γM.
- fy5-9: :74 pituus, :82 x/A perustelematta. fy5-10: inquiry:122 jousi, :296 ehto "ideaalinen aaltomalli" (en, fi-easy tarkistettava). fy5-11: :30 "mikään ei vedä sitä alas", :66 noin 1 m.
- fy5-14: spektrin akseli "korkeus", Esimerkki 1 "alapuolella", rivi 450 irtolause, Dopplerista ei exit ticket -kysymystä, Doppler-esimerkki ilman vaiheistusta (yhteinen skripti).
- FY6 Sovella: s2 en R_k; s3a "(c-kohta)"; s3 lähdehuomautus 5,0 m/s; s1 ajautumisnopeus; s4a lause alkaa suluilla; ekstrapoloinnin katkoviiva; "R_s laskee U : I"; s1b kehys; s2 Kysytty-listasta lamppujen jännite.
- FY6 tunnit: fy6-1 "alkavat liikkua"; fy6-6 fi-easy:89; fy6-10 inquiry:214 (nimeä −20 nC), lesson:225; fy6-11 fi-easy:67 ja E-merkinnän toisto; fy6-13 lesson:239 (2 W:n alkuperä), en:97 kaavan nimi; fy6-15 lesson:138 "niidenkin virta arvioidaan", inquiry:137/:178, exit-ticket:4 "jopa".
