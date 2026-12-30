# FY7: loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista (`53b2ea31`; FY7:n sisältö on sama myös commitissa `025ccde6`; opettajan lupa B 723). Vain raportti:
sivuja tai sisältöä ei ole muutettu. Polut ovat hakemiston `fysiikkalabra/content/fi/FY7/` alla, ellei toisin sanota.
"Ratkaisut" on `exercises/solutions.md` ja "tehtävät" `exercises/exercises.json`.

## Tulos

- **Väärää vastausavainta ei löytynyt.** Kaikki 375 tehtävää, koe ja Sovella-tehtävät on laskettu itse, ja jokainen vastaus ja
  monivalinnan avain täsmää. Kokeen pisteet täsmäävät (20 + 2 · 15 + 20 = 70).
- Löydöksiä on 29: keskitasoa 5, pieniä 19 ja epävarmoja 5. Vakavia ei ole.
- Jokainen löydös on tarkistettu toiseen kertaan raakatiedostosta ja laskulla, kuvasta tai vastauksen tarkistuskoodista
  (`templates/virhe.js:179–188`). Mikään ei ole tiedostossa `2026-12-22-fysiikan-tarkistus/KORJAUKSET.md` eikä avoimissa PR:issä
  #1875 ja #1897.

| Vakavuus | Merkitys |
|---|---|
| keskitaso | opiskelija voi oppia väärin tai saada oikeasta työstä hylkäyksen, tai ohje rikkoo talon sääntöä monessa kohdassa |
| pieni | epätarkkuus tai ristiriita, joka ei muuta vastausta |
| epävarma | voi olla tietoinen valinta, tai perustelua ei ole tarkistettu lähteestä |

Tarkistuskoodi hyväksyy vastauksen, jos poikkeama on enintään 2 % tai tehtävän toleranssi (suurempi näistä).

## Keskitaso

### 1. fy7-12, tutkimus: jyrkkä valo osuu seinään "loivemmin"

`fy7-12/inquiry.json:63` (en ja fi-easy samalla rivillä).

- **Nyt:** "Jyrkempi valo osuu seinään loivemmin eli pienemmällä tulokulmalla."
- **Ristiriita:** `fy7-12/lesson.md:41` sanoo päinvastoin: "hyvin loivasti eli suurella tulokulmalla".
- **Lasku** ($n = 1{,}48$): kun $\theta = 14^\circ$, seinän tulokulma on $80{,}59^\circ$; kun $\theta = 15^\circ$, se on $79{,}93^\circ$.
  Jyrkempi valo osuu siis pienemmällä tulokulmalla eli jyrkemmin.
- **Ehdotus:** "Jyrkempi valo osuu myös seinään jyrkemmin eli pienemmällä tulokulmalla."

### 2. fy7-15: polarisoimattoman valon yksi nuoli osoittaa etenemissuuntaan

Kuva `polariser`, `fy7-15/lesson.md:32` ja toinen samanlainen nuoli kohdassa $x = 150\ldots206$ (en `:32`, fi-easy `:40`).

- **Nyt:** `<line x1="90" y1="140" x2="146" y2="140">`. Säde kulkee samalla korkeudella $y = 140$ vaakasuoraan, joten nuoli on säteen
  suuntainen ja näyttää pitkittäiseltä värähtelyltä.
- **Ristiriita:** rivi 12 ja kuvan oma aria-teksti ("värähtelee kohtisuorassa etenemissuuntaa vastaan") sekä `fy7-15/inquiry.json:39`.
- **Syy:** `lessons/FY7/fy7-15/figures.py`, `star()`, yrittää lyhentää vaakasuunnan vinokuvaa varten, mutta `dbl()` normittaa suuntavektorin
  ykköseksi, joten vaakanuoli jää täysimittaiseksi. Simulaation `assets/sims/fy7/fy7-15/sim.js` koodi on samanlainen (ei ajettu).
- **Ehdotus:** nuolten vaakaosa lyhennetään samassa suhteessa kuin kalvon ellipsi (leveys noin kolmasosa korkeudesta), tai vaakanuolen
  tilalle piirretään piste (värähtely kuvan tasoa vastaan) kuten kuvissa `glare` ja `brewster`.

### 3. fy7-12 L2-02: vähimmäisarvo on pyöristetty alaspäin

`fy7-12/exercises/solutions.md:68` (en ja fi-easy samalla rivillä).

- **Nyt:** "vähintään $1{,}41$".
- **Lasku:** $\sin^{-1}(1 : 1{,}41) = 45{,}17^\circ > 45^\circ$, joten arvolla $1{,}41$ valo ei kokonaisheijastu.
  $\sin^{-1}(1 : 1{,}42) = 44{,}77^\circ < 45^\circ$.
- **Ehdotus:** "vähintään $1{,}42$ (tarkemmin $1{,}414$); vähimmäisarvo pyöristetään ylöspäin." Avain ja toleranssi hyväksyvät molemmat.

### 4. fy7-10 L2-07: ratkaisun sallima vastaus 0,04 hylätään

`fy7-10/exercises/exercises.json:215` ja `fy7-10/exercises/solutions.md:177` (en ja fi-easy: sama avain ja toleranssi).

- **Nyt:** avain 0.0379, toleranssi 0.03. Ratkaisu sanoo, että epävarmuus ilmoitetaan "yhdellä tai kahdella merkitsevällä numerolla", ja
  antaa tuloksen $1{,}51 \pm 0{,}04$.
- **Lasku:** $0{,}04 : 0{,}0379 = 1{,}055$, poikkeama $5{,}5\,\%$. Vastaus on "väärin", ei edes "Lähellä" (raja $5\,\%$).
- **Ehdotus:** toleranssi 0.06, tai tehtävään lisäys "kahdella merkitsevällä numerolla".

### 5. fy7-9 L1-04, L1-09 ja L3-04: loppunollat on tulkittu merkityksettömiksi

`fy7-9/exercises/solutions.md:38`, `:260` ja `:205` (fi-easy samat rivit; en `:38`, `:254` ja `:201`).

| Tehtävä | Aallonpituus | Nyt | Lasku | Ehdotus |
|---|---|---|---|---|
| L1-04 | $290\,\text{nm}$ | $1{,}0 \cdot 10^{4}\,\text{K}$, "kaksi merkitsevää" | $9993\,\text{K}$ | $9{,}99 \cdot 10^{3}\,\text{K}$ |
| L1-09 | $350\,\text{nm}$ | $8{,}3 \cdot 10^{3}\,\text{K}$, "kaksi merkitsevää" | $8280\,\text{K}$ | $8{,}28 \cdot 10^{3}\,\text{K}$ |
| L3-04 a | $830$, $480$ ja $260\,\text{nm}$ | $3{,}5$; $6{,}0$ ja $11 \cdot 10^{3}\,\text{K}$ | $3492$, $6038$ ja $11\,146\,\text{K}$ | $3{,}49 \cdot 10^{3}$, $6{,}04 \cdot 10^{3}$ ja $1{,}11 \cdot 10^{4}\,\text{K}$ |

Talon säännön mukaan loppunollat ovat merkitseviä. L3-04:n b-kohta (samalla rivillä) laskee samat aallonpituudet kolminumeroisiksi, joten
rivi on ristiriidassa itsensä kanssa. Avaimet ja toleranssit ovat kunnossa.

## Pienet

| Nro | Paikka | Nyt → ehdotus | Lasku tai peruste |
|---|---|---|---|
| 6 | `koe/solutions.md:64–130`, k2 a, kuva `fy7-k2-graph` (myös en, fi-easy) | Tekstit "(240; 4,3)" ja "(80; 1,4)" peittävät suoraa, virhepalkkeja ja $120\,\text{V}$:n pisteen alaosan. → Tekstit tyhjään kohtaan suoran ala- ja yläpuolelle. | "(240; 4,3)" on $200\,\text{V}$:n pisteen vieressä ja näyttää sen koordinaateilta. Tehtävä koskee juuri virhepalkkeja. |
| 7 | `sovella/solutions.md:132–133`, s2 e (en, fi-easy sama) | "$0{,}955\,\text{N}$", sitten "$\approx 0{,}95\,\text{N}$" → sijoitusriville "$0{,}9549\,\text{N}$" | $5{,}0 : 5{,}236 = 0{,}9549$. Vastaus $0{,}95$ on oikein, mutta $0{,}955$ pyöristyisi lukuun $0{,}96$. |
| 8 | `fy7-12/exercises/exercises.json:328`, L2-10, vaihtoehto $10^{-6}\,\text{s}$ (en, fi-easy `:328`) | "kun kuidun pituus sijoitetaan metreinä" → "kun kilometrejä ei muunneta metreiksi vaan pituudeksi sijoitetaan luku $100$" | $1{,}47 \cdot 100 : (3{,}00 \cdot 10^{8}) = 4{,}9 \cdot 10^{-7}$. Metreinä sijoitettuna tulos on oikea $4{,}9 \cdot 10^{-4}\,\text{s}$. |
| 9 | `fy7-10/exercises/exercises.json:62`, L1-06 (en, fi-easy `:62`) | "Vinosti rajapintaan tuleva valo taittuu aina, kun aineiden taitekertoimet ovat eri suuret." → "Ilmasta lasiin vinosti tuleva valo taittuu aina." | Ei päde kokonaisheijastuksessa (luku 12). Sama virhe kuin PR #1875:n rivillä `fy7-12/inquiry.json:39`, mutta tämä paikka puuttuu sieltä. |
| 10 | `fy7-10/exercises/solutions.md:246`, L2-09 (en `:240`, fi-easy `:246`) | "noin $0{,}2^\circ$:n tarkkuudella" → "noin $0{,}5^\circ$:n tarkkuudella" | Yhden lukeman virhe $0{,}01$ muuttaa kulmakerrointa $0{,}025$ ja kulmaa noin $0{,}4^\circ$. Vastakkaiset virheet antavat $21{,}7^\circ$–$23{,}3^\circ$; toleranssi 3 % hyväksyy $21{,}8^\circ$–$23{,}2^\circ$, joten 0.04 sopisi paremmin (`exercises.json:259`). |
| 11 | `fy7-12/inquiry.json:301–302` (en, fi-easy samat rivit) | Palaute "Sijoitit matkan kilometreinä." → "Tarkista yksiköt: joko matka jäi kilometreiksi tai aika sekunneiksi." | Sama luku $0{,}0057428$ syntyy myös, kun matka on metreinä mutta sekunteja ei muunneta millisekunneiksi. |
| 12 | `fy7-12/exercises/solutions.md:200`, L3-05 (en `:194`, fi-easy `:200`) | "$16\,\text{mm}$ ($16{,}1\,\text{mm}$)" → "$R_\text{min} \approx 16{,}1\,\text{mm}$" | Raja on $16{,}056\,\text{mm}$. Säteellä $16{,}0\,\text{mm}$ suhde on $0{,}9394 < 0{,}9396$, joten valoa vuotaa. |
| 13 | `fy7-2/exercises/solutions.md:122`, L2-05 (en `:124`, fi-easy `:122`) | Kolmen sormen sääntö (etusormi, keskisormi) → "peukalo osoittaa nopeuden suuntaan eli oikealle ja muut sormet kentän suuntaan eli paperiin sisään, jolloin kämmen työntää ylös" | Kurssi opettaa kämmensäännön (`fy7-2/lesson.md:95`). Kolmen sormen sääntö esiintyy vain tässä. |
| 14 | `fy7-3/exercises/exercises.json:112`, L1-09 (en, fi-easy sama) | "kierrosten määrää ei ole jaettu käämin pituudella" → "kierrostiheys $\tfrac{N}{l}$ on unohtunut kokonaan" | $\mu_0 I = 2{,}5 \cdot 10^{-6}\,\text{T}$. Jos vain jako puuttuisi, tulos olisi $\mu_0 N I = 1{,}26 \cdot 10^{-3}\,\text{T}$. |
| 15 | `fy7-3/exercises/exercises.json:366`, L3-04 c (en, fi-easy sama) | "lähestyy kulmaa $90^\circ$, vaikka virtaa kasvatettaisiin paljon" → "lähestyy kulmaa $90^\circ$ mutta ei saavuta sitä, vaikka …" | $\tan\alpha = B : B_\text{h}$ on äärellinen kaikilla virroilla. Nykyisessä virkkeessä "vaikka" ei sovi pääväitteeseen. |
| 16 | `fy7-6/exercises/solutions.md:181`, L3-05 (en `:217`, fi-easy `:183`) | "Kun resistanssi pysyy samana, teho kasvaa jännitteen neliönä" → "Sydämen tilavuus ja raudan resistiivisyys pysyvät samoina, joten teho on verrannollinen levyyn indusoituvan sähkökentän neliöön. Kenttä on verrannollinen levyn paksuuteen, joten teho on verrannollinen paksuuden neliöön." | Levyn paksuus $d$: jännite $\sim d$, resistanssi $\sim 1/d$, levyjen määrä $\sim 1/d$. Yhteensä $\tfrac{1}{d} \cdot d^2 \cdot d = d^2$. Samalla resistanssilla tulisi $\tfrac{1}{d} \cdot d^2 = d$. |
| 17 | `fy7-7/exercises/solutions.md:183`, L3-04 (en `:201`, fi-easy `:183`) | "Pyörimättömässä käämissä …", "rullan ja käämin pyörimistaajuus" → "Kun dynamo ei pyöri, vuo ei muutu ja jännite on nolla", "rullan ja magneetin pyörimistaajuus" | `fy7-7/lesson.md:26`: pullodynamossa magneetti pyörii ja käämi on paikallaan. |
| 18 | `fy7-8/exercises/exercises.json:132`, L2-04 (en, fi-easy sama) | toleranssi 0.02 → 0.05 kuten L2-09:ssä | Ruudukko on $2\,\text{W}$. Lukemat $7\,\text{W}$ ($3\,\text{A}$), $12{,}5\,\text{W}$ ($4\,\text{A}$) ja $20{,}5\,\text{W}$ ($5\,\text{A}$) antavat $0{,}778$, $0{,}781$ ja $0{,}82\,\Omega$; hyväksytty väli on $0{,}784$–$0{,}816\,\Omega$. |
| 19 | `fy7-15/exercises/solutions.md:259`, L2-08 (en `:291`, fi-easy `:261`) | "Hyvä vastaus on $43\text{–}46^\circ$" → "$43\text{–}45^\circ$" | $44{,}2057 \pm 3\,\%$ on $42{,}9$–$45{,}5$, joten $46$ saa "Lähellä". |
| 20 | `fy7-15/exercises/solutions.md:238`, L1-10 (en `:270`, fi-easy `:240`) | "$260\text{–}280\,\text{W/m}^2$" jää, toleranssi 0.04 → 0.045 (`exercises.json:131`) | $268{,}404 \pm 4\,\%$ on $257{,}7$–$279{,}1$, joten $280$ saa "Lähellä". $4{,}5\,\%$ ulottuu arvoon $280{,}5$. |
| 21 | `fy7-14/exercises/solutions.md:72–73`, L1-08 (en `:83`, fi-easy `:73`) | "$1{,}5$ aallonpituutta, kaksi merkitsevää numeroa kuten paksuus $300\,\text{nm}$" → "$1{,}50$ aallonpituutta, kolme merkitsevää numeroa …" | $798 : 532 = 1{,}500$; $1{,}33$, $300$ ja $532$ ovat kolminumeroisia. |
| 22 | `fy7-15/exercises/solutions.md:8`, L1-01 (en `:10`, fi-easy `:8`) | "kaksi tai kolme merkitsevää numeroa" → "kolme merkitsevää numeroa" | $640\,\text{W/m}^2$ on kolminumeroinen, vastaus $320\,\text{W/m}^2$. |
| 23 | `fy7-16/inquiry.json:456–457`, tarkistus-2 (en, fi-easy samat rivit) | Arvon $40$ palaute "Vähensit desibelit suoraan prosenteista." → "Tulkitsit luvun $0{,}60$ hävinneeksi osuudeksi. Se on kymmenen potenssin eksponentti: $10^{-0{,}60} \approx 25\,\%$." Nykyinen palaute uudelle arvolle $94$. | Desibelien vähentäminen antaa $100 - 6 = 94$. Arvo $40$ on $100 - 60$. |
| 24 | `assets/pics/fy7/fy7-13-hero.webp` (`fy7-13/lesson.md:6`; kaikki kieliversiot) | Kirkkain säde ($k = 0$) taittuu hilassa vinosti ylös. → Keskisäde tulevan säteen jatkeelle ja kuvio varjostimella sen mukaan. | Keskimaksimi jatkaa suoraan, kuten luvun kuvissa `setup` ja `white`. Suora viiva pysyy suorana myös perspektiivikuvassa. |

## Epävarmat

- **25. fy7-6, pyörrevirtajarru.** `fy7-6/lesson.md:82`: jarru "jarruttaa sitä voimakkaammin, mitä suurempi vauhti on". Yleistiedon mukaan
  voima tasaantuu tai pienenee hyvin suurilla nopeuksilla; lähdettä ei tarkistettu. Ehdotus: "… tavallisilla vauhdeilla". Samasta syystä
  PR #1875:n ehdotus riville `fy7-6/exercises/solutions.md:109` ("lisäksi pyörrevirtajarrun voima pienenee") voi olla väärin
  $250\,\text{km/h}$:n vauhdissa. Varmempi: teho $P = Fv$ pienenee, jos voima ei kasva.
- **26. fy7-2 L1-08, kierrosaika.** `fy7-2/inquiry.json:373` sanoo, että tasolla 1 "käytetään yhtä kaavaa". L1-08 (`exercises.json:86`)
  tarvitsee kaavat $r = \tfrac{mv}{qB}$ ja $T = \tfrac{2\pi r}{v}$, eikä luvun teksti mainitse kierrosaikaa. Sitä tarvitaan myös tehtävissä L2-07, L3-02 ja
  L3-05. Ehdotus: teoriaan virke "Kierrosaika on radan pituus jaettuna vauhdilla", tai L1-08 tasolle 2.
- **27. fy7-11, termi ennen opetusta.** `fy7-11/inquiry.json:224` käyttää termiä "kokonaisheijastuksen rajakulma", joka opetetaan vasta luvussa 12.
  Ehdotus: "Kun $n \sin\alpha_3$ lähestyy ykköstä, …".
- **28. fy7-13 L1-10, suuruusluokan palaute.** `fy7-13/exercises/exercises.json:127–132`: etäisyys on $6{,}3 \cdot 10^{-3}\,\text{m}$ ja avain $10^{-2}\,\text{m}$ on
  oikein. Vaihtoehdon $10^{-3}\,\text{m}$ palaute olettaa rakojen välin luetuksi väärin, vaikka todennäköisempi syy on, ettei kerrointa pyöristetty
  ylöspäin. Oikean vaihtoehdon "muutaman millimetrin luokkaa" lisää epäselvyyttä. Ehdotus: molempiin "Kerroin $6{,}3$ on yli $3$, joten
  suuruusluokka on $10^{-2}\,\text{m}$" (kuten ratkaisussa, rivi 73).
- **29. fy7-16 L2-09, perustelu.** `fy7-16/exercises/solutions.md:240` (en `:256`, fi-easy `:240`): vuon pieneneminen kolmanneksella "sopii siihen,
  että hyötysuhde laski … jyrkästi". L2-05:n taulukossa hyötysuhde laskee $3\,\text{mm}$:stä $6\,\text{mm}$:iin vain $81 \to 73\,\%$. Ehdotus: vertaus
  simulaation jännitteeseen, joka pienenee mallin mukaan $4{,}40 \to 2{,}95\,\text{V}$ eli kolmanneksella.

## Uudet kuvat, jotka auttaisivat eniten

1. **fy7-6, "Induktiovirran suunta kolmessa vaiheessa" (`lesson.md:42–49`).** Kiskot, vastus ja oikealle liikkuva tanko, kenttä paperiin sisään,
   kolmessa ruudussa: vuo kasvaa; induktiovirran kenttä ulos; virta vastapäivään ja voima vasemmalle. Miksi: kurssin vaikein suuntapäättely on nyt
   vain tekstinä, ja sitä tarvitaan tehtävässä L3-03 ja kokeen k3:ssa.
2. **fy7-15, kolme polarisaattoria (`lesson.md:145`).** Kalvot kulmissa $0^\circ$, $45^\circ$ ja $90^\circ$ ja jokaisen jälkeen
   sähkökentän vektori; intensiteetit $\tfrac12$, $\tfrac14$ ja $\tfrac18$ alkuperäisestä. Miksi: kolmas kalvo lisää valoa, mikä on arkijärjen vastaista, ja se
   on nyt yhden virkkeen varassa. Tukee tehtävää L3-04.
3. **fy7-12 L3-05, kuidun mutka (ratkaisuun ennen riviä 200).** Keskipiste O, säteet $R - a$ ja $R + a$, suora kulma ja tulokulma $\alpha$. Miksi:
   ratkaisu nojaa geometriaan, eikä opiskelijalla ole kuvaa, johon verrata omaansa.
4. **fy7-2, syklotronin periaate ("Hiukkaskiihdytin").** Kaksi D-elektrodia, raon sähkökenttä ja kasvavat puoliympyrät. Miksi: nyt on vain
   valokuva vuodelta 1939, ja tehtävät L3-02 ja L3-05 vaativat radan hahmottamista.
5. **fy7-14 L3-05, ilmakiila.** Kaksi lasilevyä sivulta, korkeus liioiteltuna: koskettumisviiva, folio, matka $L$ ja kaksi heijastunutta sädettä.
   Miksi: asetelmaa on vaikea hahmottaa sanoista. Aallon kääntymistä ei merkitä kuvaan, koska se on osa vastausta.

## Kieliversiot (pistokoe)

- Tehtävien, ratkaisujen, kokeen ja Sovellan luvut verrattiin koneellisesti suomeen (en ja fi-easy): ei fysiikkaan vaikuttavia eroja.
- `lesson.md`-tiedostoissa on muutama lukuero. Selvitetyt erot ovat harmittomia: "19th century" ja kuvien kuvaustekstit
  (fi-easy fy7-2 ja fy7-15). En fy7-9:n yhtä eroa (27) ei löydetty uudelleen.
- Luettu otos ratkaisuja joka luvusta. Yllä olevat löydökset koskevat myös en- ja fi-easy-versioita niissä kohdissa, joissa se on mainittu.

## Lasketut tehtävät

Oma tulos; kaikki täsmäävät avaimeen. "käs." on käsite- tai monivalintatehtävä, jonka avain on oikein. Yksiköt ovat tehtävän omat.

| Luku | Omat tulokset |
|---|---|
| fy7-1 | L1: 01=60 000; 02=13,72; 03=50; 04–07 käs.; 08=51,43; 09 käs. · L2: 01=60,75; 02=49,73; 03=53,37; 04=9,82; 05=14,50; 06=70,7; 07=65,0; 08=53,1°; 09=52,2 ja 73,3° · L3: 01=−11; 02 käs.; 03=2,035; 04=61,6; 05=16,16 |
| fy7-2 | L1: 01=1,20; 02=7,58; 03=500; 04=4,81; 05=1,602; 06 käs.; 07=0,426; 08=1,786; 09=2,843 · L2: 01=6,46; 02=3449; 03=200; 04=2,049; 05=1,025; 06=78,9; 07–08 käs.; 09=3,35; 10=83,6 ja 0,60 nT/s; 11 käs. · L3: 01=4,006; 02=22,86; 03=1,409; 04=22,8; 05=1,047 |
| fy7-3 | L1: 01=80; 02=3,02; 03=10; 04=0,10; 05=1,005; 06 käs.; 07=4,71; 08=314; 09 käs. · L2: 01=3,98; 02=8,57; 03=2,50; 04=80; 05=1,256; 06=53,7; 07–08 käs.; 09=497 (sovitus 490); 10=6,0 · L3: 01=2,02; 02=15,0; 03=4,0; 04=16,0; 05=5,28 |
| fy7-4 | L1: 01=0,24; 02=0,193; 03=0,10; 04=1,02; 05=3,0; 06 käs.; 07=0,30; 08=0,0940 · L2: 01=3,2; 02=0,0736; 03=30; 04=18; 05=0,0851; 06=0,0406; 07=5,27; 08 käs.; 09=0,30 · L3: 01=2,35; 02=−266,7; 03=1,81; 04=0,351 (μ = 0,20); 05=54,3 |
| fy7-5 | L1: 01=5,04; 02=3,0; 03=0,20; 04=0,36; 05=0,50; 06 käs.; 07=2,25; 08=0,060; 09 käs. · L2: 01=48; 02=2,0; 03=0,30; 04=75; 05=1,452; 06=0,150; 07 käs.; 08=4,0 · L3: 01=4,233; 02=50; 03=0,060; 04=1,64; 05=0,0778 ja 0,0787 |
| fy7-6 | L1: 01=0,392; 02 käs.; 03=100,8; 04=73,6; 05–07 käs.; 08=6,0 · L2: 01=29,4; 02=0,20; 03=0,151; 04=4,17; 05=26,8; 06 käs.; 07=0,349; 08 käs.; 09=100 · L3: 01=0,0727; 02 käs.; 03=0,60; 04=2,65; 05=0,147; 06=0,276 |
| fy7-7 | L1: 01=8,48; 02=162,6; 03=6,01; 04=25; 05=1,0005; 06 käs.; 07=20; 08=12,02; 09 käs. · L2: 01=22,6; 02=0,1273; 03=9,00; 04=26,97; 05=5,94; 06=2,44; 07=0,261; 08=2,0 · L3: 01=10,0; 02=20; 03=414; 04=0,3404; 05=56,85 |
| fy7-8 | L1: 01=11,5; 02=1150; 03=5,0; 04=36; 05=554,3; 06 käs.; 07=210; 08=90 · L2: 01=826,4; 02=43,5; 03=0,992; 04=0,80; 05=485,7; 06=87,7; 07=0,20; 08 käs. (11,25 kW); 09=6,0; 10=13,22 ja 1,00 · L3: 01=0,75; 02=4,0; 03=3,31; 04=1,515; 05=54,35 |
| fy7-9 | L1: 01=3,191; 02=12,24; 03=9,440; 04=9993; 05=563,9; 06 käs.; 07=67,33; 08=8,571; 09=8280; 10 käs. · L2: 01=4,007; 02=2415; 03=4,826; 04=5796; 05=2683; 06=1,634; 07=2,897; 08 käs.; 09=1,698; 10=356,3; 11=14,48 · L3: 01=1,063; 02=89,1; 03=384 000; 04=3,192; 05=17,48 |
| fy7-10 | L1: 01=1,364; 02=1,240; 03=38; 04=34,73; 05=58,75; 06 käs.; 07=416,4; 08=25,50; 09=36,24 · L2: 01=36,60; 02=2,002; 03=34,67; 04=1,532; 05=1,4985; 06=35,17; 07=0,0379; 08 käs.; 09=22,48 · L3: 01=60; 02=52,94; 03=34,25; 04=1,330; 05=19,47 |
| fy7-11 | L1: 01=35,11; 02=196 078; 03=1,516; 04=37,0; 05=42,0; 06 käs.; 07=264,7; 08=12,3; 09 käs. · L2: 01=265; 02=34,98; 03=183 060; 04=15,65; 05=0,765; 06=42,29; 07=197 889 · L3: 01=0,966; 02=30,70; 03=1,665; 04=1,400; 05=7,417 |
| fy7-12 | L1: 01=48,75; 02=24,41; 03=61,04; 04=204 082; 05=0,50; 06 käs.; 07=63,20; 08=103,4; 09=34,4 · L2: 01=1,456; 02=1,414; 03=200 739; 04=1,217; 05=1,493; 06=800; 07=38,79; 08 käs.; 09=172 073; 10 käs. · L3: 01=2,053; 02=67,58; 03=77,61; 04=17,37; 05=16,06 |
| fy7-13 | L1: 01=3,333; 02=18,97°; 03=625; 04=14,04°; 05=1,690; 06 käs.; 07=32,14°; 08=4; 09=20,64°; 10=6,3·10⁻³ → 10⁻² · L2: 01=7; 02=16,28; 03=595,5; 04=9,39; 05=633,7; 06=5,53 %; 07–08 käs.; 09=630; 10=250 · L3: 01=466,7; 02=1,599; 03=532,6; 04=625; 05=0,7374 |
| fy7-14 | L1: 01=1117; 02=458,7; 03=90,58; 04=112,8; 05=1,265; 06 käs.; 07=96,94; 08=1,50; 09 käs. · L2: 01=638,4; 02=607,2; 03=282,6; 04=59,78; 05=1,315; 06=443,3; 07=97,83; 08=70 %; 09 käs. · L3: 01=442,9; 02=90,06; 03=592,1; 04=529 ja 360; 05=12,42; 06: k = 2, noin 350 |
| fy7-15 | L1: 01=320; 02=150; 03=9,358; 04=56,13°; 05=67,55°; 06 käs.; 07=98,70; 08=55,59°; 09 käs.; 10=268; 11=56,66° · L2: 01=264,1; 02=60,0°; 03=1,570; 04=33,69°; 05=313,9; 06=50,8°; 07=53,67°; 08=44,2°; 09 käs. · L3: 01=75,0; 02=36,94°; 03=117; 04=12,5 %; 05=7,144 |
| fy7-16 | L1: 01=9,0; 02=6,02; 03=1,6; 04=0,60; 05=72 %; 06 käs.; 07=0,504; 08=15,05 · L2: 01=3,52; 02=150; 03=5,24; 04=2,46; 05=12,86; 06=0,200; 07=1,0 %; 08 käs. (11,8 ms); 09=2,8; 10=0,78 % · L3: 01=10; 02=1,596; 03=0,441; 04=13,28; 05=42,4 |

**Koe:** k1 kaikki kymmenen kohtaa (d 0,08 V; g 1/100; i rajakulma 73,7°) · k2 kulmakerroin 1,79–1,80·10⁻⁵, e/m = 1,74·10¹¹ C/kg, rajat 1,68 ja 1,85·10¹¹ ·
k3 0,30 V; 0,50 A; 0,060 N; 0,15 W · k4 40 Hz; 12,4 V; 0,0516 T; 2789 kierrosta; 3,72 A · k5 d = 3,327, 3,347 ja 3,321 µm, ±27, 12 ja 6 nm, suurin
kertaluku 6 · k6 600 A, 1,728 MW, 14,4 %; 109,1 A, 57,1 kW, 0,48 %; 500 kierrosta; 334 200 €, 8,98 a · k7 2,758·10⁻³; 4,8 %; 9,47 µm; 5269 K.

**Sovella:** s1 7,25·10⁵ m/s; 2900 V; 0,207 T; 7,24 cm; 0,91 · s2 33,3 Hz; 9,90 V; 18,85 ja 11,4 km/h; 0,9549 N · s3 846 kW, 14,1 %; 28,0 kW;
17,2 kV; 30,25-kertainen; 0,012 ja 8,53 N/m · s4 1176 °C; 80,44°; 13,84°; 362 nm · s5 600 rakoa/mm; 588,9–589,1 nm; ±3 nm.

## Mitä ei tarkistettu

- Simulaatioita ei ajettu selaimessa.
- Ulkoisia lähteitä ja linkkejä ei avattu.
- Tehtävien `mistakes`-arvoja luvuissa 13–15 ei laskettu järjestelmällisesti, eikä lukujen 9–12 pieniä vaihtoehtokuvia katsottu kaikkia.
- en- ja fi-easy-teoriaa ei luettu kokonaan.
- Luvut 1–16 luettiin neljässä osassa rinnakkain apuagenteilla; koe, Sovella ja jokaisen löydöksen toinen tarkistus tehtiin erikseen.
- Asettelua, tyyliä ja kieltä ei arvioitu.
