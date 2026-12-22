# Kromatografia ja dokumenttitutkimus: tehtävät ja malliratkaisut

Tasot: **Perus**, **Soveltava**, **Haastava**. Ydintehtävät ovat 1, 3 ja 5. Kaikki aineistot ovat keksittyjä esimerkkejä. Laskut: `tarkista.py`.

## 1. Sinisen täplän Rf (Perus, ydintehtävä)

Kromatogrammissa sinisen täplän keskikohta on $31\,\text{mm}$:n ja liuotinrintama $74\,\text{mm}$:n päässä lähtöviivasta.

Mikä on sinisen väriaineen $R_\text{f}$-arvo?

**Vihjeet.** (1) Mistä kohdasta molemmat matkat mitataan? (2) $R_\text{f} = \dfrac{d_\text{aine}}{d_\text{liuotin}}$. (3) $\dfrac{31\,\text{mm}}{74\,\text{mm}}$.

### Malliratkaisu

**Annettu:** $d_\text{aine} = 31\,\text{mm}$, $d_\text{liuotin} = 74\,\text{mm}$

**Kysytty:** $R_\text{f}$

**Periaate:** $R_\text{f}$ on aineen ja liuottimen lähtöviivalta kulkemien matkojen suhde.

**Kaava:** $R_\text{f} = \dfrac{d_\text{aine}}{d_\text{liuotin}}$

**Muunnokset:** Ei tarvita: yksikkö supistuu pois.

**Sijoitus:** $R_\text{f} = \dfrac{31\,\text{mm}}{74\,\text{mm}} = 0{,}419$

**Vastaus:** $R_\text{f} = 0{,}42$ (kaksi merkitsevää numeroa, kuten lähtöarvoissa).

**Järkevyys:** Arvo on välillä $0$–$1$, ja täplä on kulkenut vähän alle puolet rintaman matkasta.

## 2. Lyijykynä ja liuottimen pinta (Perus)

Ryhmä valmistelee kromatografia-ajoa. Yksi jäsen ehdottaa, että lähtöviiva vedetään mustalla tussilla, jotta se näkyy paremmin. Toinen kaataa astiaan vettä niin paljon, että mustepisteet jäävät pinnan alle, ”jotta muste lähtee varmasti liikkeelle”.

Miksi kumpikin ehdotus pilaa ajon?

**Vihjeet.** (1) Mitä vesiliukoiselle tussille tapahtuu, kun vesi nousee sen läpi? (2) Mihin muste menee, jos piste on veden alla?

### Malliratkaisu

Tussilla vedetty lähtöviiva on itse mustetta. Kun vesi nousee viivan läpi, viivan väriaineet lähtevät liikkeelle koko paperin leveydeltä ja peittävät tutkittavien pisteiden vyöhykkeet. Lyijykynän grafiitti ei liukene veteen, joten lyijykynäviiva pysyy paikallaan eikä jätä omia täpliä.

Jos mustepiste on veden pinnan alapuolella, muste liukenee suoraan astian veteen. Paperia pitkin ei silloin nouse pistettä, josta väriaineet erottuisivat, ja astian vesi värjäytyy. Pinnan pitää jäädä lähtöviivan alapuolelle, jolloin vesi nousee paperissa pisteen läpi ja kuljettaa väriaineet mukanaan.

## 3. Kolme ajoa (Soveltava, ydintehtävä)

Sama kynä ajetaan kolme kertaa samoissa oloissa. Punaisen komponentin $R_\text{f}$-arvot ovat $0{,}52$, $0{,}47$ ja $0{,}50$.

Ilmoita tulos epävarmuuksineen.

**Vihjeet.** (1) Mikä luku kuvaa kolmea tulosta parhaiten? (2) Epävarmuus on puolet vaihteluvälistä. (3) Vaihteluväli on $0{,}52 - 0{,}47$.

### Malliratkaisu

**Annettu:** $R_1 = 0{,}52$, $R_2 = 0{,}47$, $R_3 = 0{,}50$

**Kysytty:** tulos muodossa keskiarvo $\pm$ epävarmuus

**Periaate:** Toistomittausten paras arvio on keskiarvo. Kolmesta mittauksesta hajontaa arvioidaan vaihteluvälin avulla.

**Kaava:** $\overline{R_\text{f}} = \dfrac{R_1 + R_2 + R_3}{3}$ ja $\Delta R_\text{f} = \dfrac{R_\text{f,suurin} - R_\text{f,pienin}}{2}$

**Muunnokset:** Ei tarvita.

**Sijoitus:** $\overline{R_\text{f}} = \dfrac{0{,}52 + 0{,}47 + 0{,}50}{3} = 0{,}497$ ja $\Delta R_\text{f} = \dfrac{0{,}52 - 0{,}47}{2} = 0{,}025$

**Vastaus:** $R_\text{f} = 0{,}50 \pm 0{,}03$. Epävarmuus pyöristetään ylöspäin, ja keskiarvo annetaan samalla tarkkuudella.

**Järkevyys:** Kaikki kolme mittausta ovat välillä $0{,}47$–$0{,}53$. Tällä toistettavuudella kaksi komponenttia erottuu varmasti vasta, kun niiden $R_\text{f}$-arvot eroavat yli $0{,}06$.

## 4. Lyhyt ja pitkä ajo (Soveltava)

Väriaineen $R_\text{f}$ on noin $0{,}50$. Lyhyessä ajossa rintama kulkee $40\,\text{mm}$ ja täplä $20\,\text{mm}$. Pitkässä ajossa rintama kulkee $90\,\text{mm}$ ja täplä $45\,\text{mm}$. Kummassakin etäisyydet luetaan tarkkuudella $\pm 1\,\text{mm}$.

Kuinka suuri on $R_\text{f}$-arvon epävarmuus kummassakin ajossa? Mitä tulos neuvoo tekemään?

**Vihjeet.** (1) Milloin suhde on suurimmillaan? (2) $R_\text{f,max} = \dfrac{d_\text{aine} + \Delta d}{d_\text{liuotin} - \Delta d}$. (3) Lyhyt ajo: $\tfrac{21}{39}$ ja $\tfrac{19}{41}$.

### Malliratkaisu

**Annettu:** lyhyt ajo $d_\text{aine} = 20\,\text{mm}$, $d_\text{liuotin} = 40\,\text{mm}$; pitkä ajo $d_\text{aine} = 45\,\text{mm}$, $d_\text{liuotin} = 90\,\text{mm}$; $\Delta d = 1\,\text{mm}$

**Kysytty:** $R_\text{f}$-arvon epävarmuus kummassakin ajossa

**Periaate:** Suhteen suurin arvo saadaan suurimmalla osoittajalla ja pienimmällä nimittäjällä, pienin arvo päinvastoin. Epävarmuus on puolet näiden erosta.

**Kaava:** $R_\text{f,max} = \dfrac{d_\text{aine} + \Delta d}{d_\text{liuotin} - \Delta d}$, $R_\text{f,min} = \dfrac{d_\text{aine} - \Delta d}{d_\text{liuotin} + \Delta d}$ ja $\Delta R_\text{f} = \dfrac{R_\text{f,max} - R_\text{f,min}}{2}$

**Muunnokset:** Ei tarvita.

**Sijoitus:** Lyhyt ajo: $R_\text{f,max} = \dfrac{21\,\text{mm}}{39\,\text{mm}} = 0{,}538$ ja $R_\text{f,min} = \dfrac{19\,\text{mm}}{41\,\text{mm}} = 0{,}463$, joten $\Delta R_\text{f} = 0{,}038$. Pitkä ajo: $R_\text{f,max} = \dfrac{46\,\text{mm}}{89\,\text{mm}} = 0{,}517$ ja $R_\text{f,min} = \dfrac{44\,\text{mm}}{91\,\text{mm}} = 0{,}484$, joten $\Delta R_\text{f} = 0{,}017$.

**Vastaus:** Lyhyessä ajossa $R_\text{f} = 0{,}50 \pm 0{,}04$ ja pitkässä $R_\text{f} = 0{,}50 \pm 0{,}02$. Liuottimen kannattaa antaa nousta mahdollisimman pitkälle.

**Järkevyys:** Sama millimetrin lukuvirhe on lyhyessä matkassa suurempi osuus. Kun matkat ovat noin kaksinkertaiset, epävarmuus on noin puolet.

## 5. Kolme kynää ja yksi näyte (Soveltava, ydintehtävä)

Lappuun kirjoitetusta viestistä otetaan mustenäyte N. Sitä verrataan kolmeen kynään P, Q ja R. Kaikki on ajettu samalla paperilla kolmesti, ja jokaisen $R_\text{f}$-arvon epävarmuus on $\pm 0{,}03$.

| | Komponentti 1 | Komponentti 2 |
|---|---|---|
| Näyte N | violetti, $0{,}24$ | sininen, $0{,}60$ |
| Kynä P | violetti, $0{,}21$ | sininen, $0{,}63$ |
| Kynä Q | violetti, $0{,}22$ | sininen, $0{,}61$ |
| Kynä R | violetti, $0{,}35$ | sininen, $0{,}62$ |

Minkä kynien musteen kanssa näyte N on yhteensopiva? Mitä tuloksesta voi sanoa?

**Vihjeet.** (1) Milloin kaksi väliä menevät päällekkäin? (2) Ero saa olla enintään epävarmuuksien summa eli $0{,}06$. (3) Vertaa jokaista komponenttia erikseen.

### Malliratkaisu

**Annettu:** taulukon $R_\text{f}$-arvot, jokaisen epävarmuus $0{,}03$

**Kysytty:** kynät, joiden kanssa N on yhteensopiva

**Periaate:** Musteet ovat yhteensopivia, jos komponentit ovat samat ja jokaisen komponentin $R_\text{f}$-välit menevät päällekkäin. Välit menevät päällekkäin, jos arvojen ero on enintään epävarmuuksien summa.

**Kaava:** ehto $|R_\text{f,1} - R_\text{f,2}| \le \Delta R_\text{f,1} + \Delta R_\text{f,2} = 0{,}06$

**Muunnokset:** Ei tarvita.

**Sijoitus:** Kynä P: violetti $|0{,}24 - 0{,}21| = 0{,}03$ ja sininen $|0{,}60 - 0{,}63| = 0{,}03$, molemmat enintään $0{,}06$. Kynä Q: $0{,}02$ ja $0{,}01$, molemmat enintään $0{,}06$. Kynä R: violetti $|0{,}24 - 0{,}35| = 0{,}11$, yli $0{,}06$; sininen $0{,}02$.

**Vastaus:** Näyte N on yhteensopiva kynien P ja Q kanssa, eikä niitä voi erottaa toisistaan tällä menetelmällä. Kynä R voidaan sulkea pois, koska violetti komponentti eroaa selvästi.

**Järkevyys:** Kaikissa neljässä on samat värit, joten pelkkä värien luettelo ei riittäisi: ero löytyi vasta $R_\text{f}$-arvosta. Oikea tulos on ”P tai Q, ei R”. Jos P ja Q pitäisi erottaa, kokeiltaisiin toista liuotinta. Tulos ei kerro, kuka viestin kirjoitti.

## 6. Missä täplän pitäisi olla (Soveltava)

Keltaisen väriaineen $R_\text{f}$ on aiemmissa ajoissa ollut $0{,}65 \pm 0{,}03$. Uudessa ajossa samoissa oloissa rintama on kulkenut $68\,\text{mm}$.

Mille välille lähtöviivasta keltaisen täplän keskikohdan pitäisi osua?

**Vihjeet.** (1) Ratkaise määritelmästä aineen matka. (2) $d_\text{aine} = R_\text{f}\,d_\text{liuotin}$. (3) Laske arvoilla $0{,}62$ ja $0{,}68$.

### Malliratkaisu

**Annettu:** $R_\text{f} = 0{,}65 \pm 0{,}03$, $d_\text{liuotin} = 68\,\text{mm}$

**Kysytty:** $d_\text{aine}$ välinä

**Periaate:** Samoissa oloissa väriaine kulkee saman osuuden rintaman matkasta, joten aiemmin mitattu $R_\text{f}$ ennustaa täplän paikan.

**Kaava:** $R_\text{f} = \dfrac{d_\text{aine}}{d_\text{liuotin}}$, josta $d_\text{aine} = R_\text{f}\,d_\text{liuotin}$

**Muunnokset:** Ei tarvita.

**Sijoitus:** $d_\text{aine} = 0{,}65 \cdot 68\,\text{mm} = 44{,}2\,\text{mm}$. Ääriarvoilla $0{,}62 \cdot 68\,\text{mm} = 42{,}2\,\text{mm}$ ja $0{,}68 \cdot 68\,\text{mm} = 46{,}2\,\text{mm}$.

**Vastaus:** Täplän keskikohdan pitäisi olla noin $42$–$46\,\text{mm}$:n päässä lähtöviivasta.

**Järkevyys:** Väli on noin kaksi kolmasosaa rintaman matkasta, kuten $R_\text{f}$-arvosta voi odottaa. Jos keltainen täplä löytyy selvästi tämän välin ulkopuolelta, joko olot ovat muuttuneet tai kyseessä on eri väriaine.

## 7. Kolme väitettä allekirjoituksesta (Haastava)

Urheiluseuran jäsenlomakkeessa on allekirjoitus. Sen mustenäyte ja seuran toimiston kynä antavat vedessä saman kromatogrammin: kaksi komponenttia, joiden $R_\text{f}$-arvot täsmäävät toistettavuuden rajoissa. Suolaliuoksessa ajoa ei ole tehty. Kokouksessa esitetään kolme väitettä:

1. ”Allekirjoitus on tehty toimiston kynällä.”
2. ”Allekirjoituksen muste on yhteensopiva toimiston kynän musteen kanssa, kun liuottimena on vesi.”
3. ”Koska muste on sama, allekirjoitus on tehty toimistossa.”

Arvioi jokainen väite. Ehdota yksi lisäkoe, joka vahvistaisi tai heikentäisi vertailua.

**Vihjeet.** (1) Mikä väitteistä sanoo vain sen, mitä mitattiin? (2) Kuinka monta samanlaista kynää on olemassa? (3) Mitä toinen liuotin voisi paljastaa?

### Malliratkaisu

**Väite 2** on ainoa, jota tulos tukee sellaisenaan. Se kertoo, mitä verrattiin, millä liuottimella ja mikä tulos oli, eikä väitä enempää.

**Väite 1** sanoo enemmän kuin tulos. Samaa mustetta on kaikissa saman mallin kynissä, joten sama kuvio ei yksilöi kynää. Lisäksi kaksi eri mustetta voi antaa vedessä saman kuvion, jos vesi ei erota niiden väriaineita. Tulos ei sulje toimiston kynää pois, mutta ei myöskään osoita, että juuri sitä käytettiin.

**Väite 3** tekee kaksi hyppyä. Ensin se olettaa, että sama muste tarkoittaa samaa kynää. Sitten se olettaa, että kynä on ollut koko ajan toimistossa. Kromatogrammi ei kerro paikkaa, aikaa eikä kirjoittajaa.

**Lisäkoe:** ajetaan samat näytteet toisella liuottimella, esimerkiksi suolaliuoksella. Jos kuviot täsmäävät myös siinä, yhteensopivuus on vahvempi, koska kahden eri musteen pitäisi sattua näyttämään samalta kahdessa eri kokeessa. Jos kuviot eroavat, toimiston kynä voidaan sulkea pois. Toinen hyödyllinen koe on ajaa muutama muu yleinen musta kynä: jos nekin antavat saman kuvion, vertailu erottelee huonosti.
