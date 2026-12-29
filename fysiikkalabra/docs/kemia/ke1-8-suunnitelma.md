# ke1-8 Pitoisuus: massaprosentti ja konsentraatio: lukusuunnitelma

Tekstiä, kuvia, tehtäviä tai simulaatiota ei ole vielä kirjoitettu. Merkinnät: `docs/chemistry-guardrails.md`.

## Tavoitteet
**LOPS 2019, KE1** (sanatarkasti; [ePerusteet](../lops2019/kemia/eperusteet-kemia-lops2019.json), peruste 6828810)
- Sisältö: "ainemäärä ja konsentraatio"
- Tavoite: "osaa tutkia kokeellisesti seoksen koostumusta ja pitoisuutta sekä ottaa huomioon työturvallisuusnäkökohdat."

**Tukimateriaali** (r. 266–275): vain ensimmäiset peruslaskukaavat, ei vielä liuosten valmistuksen laskuja kokonaisuudessaan; massaprosentti käsitellään, ja voidaan tutustua tilavuusprosenttiin ja ppm-merkintään.

**Tällä tunnilla opit** (ehdotus):
- laskemaan liuoksen massaprosentin
- laskemaan konsentraation ainemäärästä ja liuoksen tilavuudesta
- vertaamaan liuosten pitoisuuksia

## Johdantokysymys
"Kahdessa lasissa on sokerivettä. Miten kerrot toiselle täsmällisesti, kuinka väkevää liuos on, ilman että kumpikaan maistaa?"

## Pohjatiedot
- liuos, liuotin ja liuennut aine (luku *Puhtaat aineet ja seokset*)
- ainemäärä ja moolimassa (luku *Ainemäärä ja moolimassa*)
- prosenttilaskenta ja yksikkömuunnokset (ml → l)

## Luvun kulku
1. **Pohdinta.** Mehutiivisteen ohjeessa lukee "1 + 4". Mitä se tarkoittaa?
2. **Ennusta.** Lasiin A liuotetaan 10 g sokeria 90 g:aan vettä ja lasiin B 20 g sokeria 90 g:aan vettä. Onko liuoksen B massaprosentti kaksi kertaa niin suuri kuin liuoksen A? (ei: 10 % ja noin 18 %)
3. **Tutki** (alla).
4. **Teoria:** massaprosentti = liuenneen aineen massa / liuoksen massa · 100 % · **konsentraatio** $c = \dfrac{n}{V}$, yksikkö mol/l; *V* on liuoksen, ei liuottimen tilavuus · tilavuusprosentti ja ppm lyhyesti · pitoisuus ei riipu näytteen koosta.
5. **Esimerkit:** (1) 5,0 g sokeria ja 95,0 g vettä; (2) ruokasuolaliuos, massa → ainemäärä → konsentraatio.
6. **Tehtävät.** 7. **Testaa ja arvioi.**

Kaavojen muoto (esimerkki 2, liuoksen tilavuus 250 ml):

$$\begin{aligned} M(\ce{NaCl}) &= M(\ce{Na}) + M(\ce{Cl}) \\ &= 22{,}99\,\text{g/mol} + 35{,}45\,\text{g/mol} \\ &= 58{,}44\,\text{g/mol} \end{aligned}$$

$$n(\ce{NaCl}) = \frac{m(\ce{NaCl})}{M(\ce{NaCl})}$$

$$\begin{aligned} c(\ce{NaCl}) &= \frac{n(\ce{NaCl})}{V} = \frac{m(\ce{NaCl})}{M(\ce{NaCl}) \cdot V} \\ &= \frac{10{,}0\,\text{g}}{58{,}44\,\text{g/mol} \cdot 0{,}250\,\text{l}} \\ &\approx 0{,}684\,\text{mol/l} \end{aligned}$$

## Kokeet
**Koe 1: Valmista 5,0-prosenttinen liuos** (koti tai luokka)
- Kysytään: paljonko sokeria ja vettä tarvitaan 500 g:aan liuosta?
- Opiskelija tekee: punnitsee sokerin ja veden.
- Kirjataan: sokerin, veden ja liuoksen massa; massaprosentti.
- Ohje: 25 g sokeria ja 475 g vettä. Mittalaite: talousvaaka näyttää yleensä 1 g:n tarkkuudella, joten 5 g:n erällä ei saada tulosta 5,0 %.

**Koe 2: Arvioi väristä** (luokassa): elintarvikevärin laimennossarja ja tuntematon näyte.
- Kirjataan: mihin kahden tunnetun väliin näyte kuuluu.
- Silmä vertaa vain värin voimakkuutta samanlaisissa astioissa samaa väriainetta käytettäessä; se ei anna lukuarvoa.

## Simulaatio
**Liuos astiassa.** Kaksi näkymää: (a) massa: liuenneen aineen ja veden massa → massaprosentti; (b) tilavuus: aineen massa (NaCl, sakkaroosi, glukoosi) ja liuoksen tilavuus viivaan asti → *n* ja *c*. Näkymiä ei muunneta toisikseen, koska se vaatisi liuoksen tiheyden. Jokaisen aineen määrä rajataan sen liukoisuuden alle. Moolimassat: NaCl 58,44, glukoosi 180,156, sakkaroosi 342,296 g/mol. Hiukkaset näytetään mallina.

## Valokuvat (lähteet ehdotuksia, tarkistetaan)
1. Mittapullot, joissa eri väkevyisiä kupari(II)sulfaattiliuoksia (Wikimedia Commons).
2. Kuollutmeri tai suolajärvi (NASA).
3. Mitta-astia ja keittiövaaka (Pexels tai Commons).

## Piirrokset
- avauskuva: kaksi lasia ja hiukkasmalli
- massaprosentin ympyräkaavio: liuennut aine ja liuotin
- mittapullon täyttö viivaan asti (liuoksen tilavuus)
- muuntokartta *m* → *n* → *c*
- laimennossarja

## Tehtävien aiheet (8 + 7 + 5; **K** = kuva tarvitaan, 6/20)
- **Perus (8):** massaprosentti annetuista massoista · liuenneen aineen massa prosentista · *c* = *n*/*V* · *n* = *cV* · ml → l · liuotin vai liuos nimittäjään · hiukkaskuvien väkevyys (K) · mittapullon tilavuus kuvasta (K)
- **Soveltava (7):** *m* → *c* · *c* → *m* · kaksi liuosta, kumpi väkevämpi (K) · näyte suuresta liuoksesta · etiketin pitoisuus ja aineen massa (K) · tilavuusprosentti tai ppm · virheen etsiminen (veden tilavuus)
- **Haastava (5):** laimennossarjan tuntematon näyte silmämääräisesti (K; laimennuslaskut KE3:ssa) · kuvaaja *n*(*V*), kulmakerroin = *c* (K) · g/l ja massaprosentti eivät ole sama asia · koesuunnitelma meriveden suolapitoisuudelle (haihdutus) · juoman sokerimäärän arviointi

## Pohdintatehtävä ja tarkistukset
- "Kaveri valmistaa 1,0 mol/l suolaliuoksen lisäämällä 58,44 g suolaa litraan vettä. Mikä meni pieleen?"
- Muuttuuko konsentraatio, jos puolet liuoksesta kaadetaan pois?
- Mitä massaprosentti 3,5 % tarkoittaa merivedelle?

## Yleiset virhekäsitykset
- liuoksen tilavuus = veden tilavuus
- massaprosentin nimittäjä on liuottimen massa
- puolet liuoksesta pois puolittaa konsentraation
- suurempi määrä liuosta on väkevämpää
- väkevä ja vahva ovat sama asia (hapot, KE6)

## Yhteydet
Moolimassa: ke1-7. Seokset ja erotus: ke1-5 ja ke1-6. Liuoksen valmistus ja laimentaminen KE3:ssa.

## Turvallisuus: opettajan hyväksyttävä
- Kotikokeessa vain sokeria, vettä ja talousvaaka; ei kuumennusta, mitään ei maisteta koeastioista.
- Luokkakokeessa elintarvikeväri ja vesi; lasiastiat ja suojalasit.
- Kuparisulfaatti näkyy vain valokuvassa, opiskelijat eivät käsittele sitä.
