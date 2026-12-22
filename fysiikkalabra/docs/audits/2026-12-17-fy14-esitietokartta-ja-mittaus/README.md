# FY14 Road to Fusion: esitietokartta ja mittausehdotus (työjono 97.2, vain docs)

2026-12-17. Lähteet: toimeksianto sanatarkasti `docs/briefs/fy14-road-to-fusion-2026-12-16.md` (osiot 3, 4, 8), 97.1-inventaario `docs/audits/2026-12-16-fy14-inventaario/README.md` ja opettajan linjaukset B 467 (tokamak saa olla pakollinen; oppitunti 75 min) ja B 468 (ei luokkaa "ei tehtävissä": kirjataan tarvittava laite tai vaihtoehto). Opettajan lupa: B 478 (kirjaus tulossa mainiin).

**Rajaus.** Tämä dokumentti on ainoa muutos. Sivuja, lähdekoodia, kurssisisältöä, `tyojono.md`:tä ja `local-courses.json`:ia ei muuteta. Kaikki opiskelijalle näkyvät tekstit, tukiosat ja mittaukset ovat **ehdotuksia**, ei toteutettuja. Ei oppilastietojen keruuta, kirjautumista tai tallennusta; ei arviointikehyksen julkaisua; ei uusia virallisia esitietovaatimuksia (toimeksianto 4); ei lupauksia rahoituksesta, matkoista eikä opintopisteistä.

**Menetelmä.** Luettu: kaikkien 29 `content/en/units/fy14-*/inquiry.json`in `prior`-listat (koneellisesti: jokainen "(chapter *…*)" on yhdistetty yksikköön `unit.json`in otsikon perusteella), `local-courses.json` (★), `unit.md`-tekstit kohdista, joissa esitieto määritellään (grep), `curriculum.json` (FY1–FY8 oppituntien otsikot) ja `docs/hyvaksynnat.md`-viittaukset. Ei rakennettu sivustoa, ei ajettu testejä, ei avattu selainta. **Mikään fysiikka-, ITER- tai lähdeväite ei ole tässä tarkistettu ulkoisesti** (merkintä [tarkistettava] = tarkistuksen kohde 97.7:ssä, ei virheväite). Sanamäärät ja virkepituudet on laskettu skriptillä `unit.md`:n proosasta (kaavat, SVG ja koodi poistettu; `inquiry.json` ei mukana), joten ne ovat suuntaa antavia, eivät 97.1:n arvioita.

---

## 1. Esitietokartta

### 1.1 FY14:n sisäinen esitietoverkko (luettu `prior`-listoista)

`★` = `optional` (`local-courses.json`). Nuoli = "nojaa yksikköön". Vain nuolet, jotka `prior` nimeää; yksikkö voi nojata muuhunkin tekstissä [ei tarkistettu rivi riviltä].

| yksikkö | pakollisuus | nojaa (FY14-sisäinen) | ★-riippuvuus |
|---|---|---|---|
| `classical-limits` | ★ | – | – |
| `photoelectric` | pakollinen | classical-limits★ | **kyllä** |
| `atom-models` | ★ | classical-limits★, photoelectric | ★→★ |
| `quantum-tunnelling` | ★ | atom-models★, photoelectric | ★→★ |
| `nucleus` | pakollinen | atom-models★ | **kyllä** (ketju atom-models → classical-limits, photoelectric) |
| `binding-energy` | ★ | nucleus | – |
| `sun-puzzle` | pakollinen | binding-energy★ | **kyllä** |
| `fusion-reactions` | pakollinen | binding-energy★, quantum-tunnelling★ | **kyllä** (ketju: nucleus, atom-models, photoelectric…) |
| `plasma` | pakollinen | fusion-reactions | – |
| `magnetic-confinement` | ★ | plasma | – |
| `secret-fusion` | pakollinen | fusion-reactions, magnetic-confinement★ | **kyllä** |
| `iron-curtain` | pakollinen | secret-fusion | – |
| `big-machines` | ★ | iron-curtain, plasma | – |
| `confinement-concepts` | ★ | magnetic-confinement★, plasma | ★→★ |
| `tokamak-stellarator` | ★ | magnetic-confinement★ | ★→★ |
| `iter-project` | pakollinen | big-machines★, tokamak-stellarator★ | **kyllä** |
| `inside-iter` | pakollinen | fusion-reactions, iter-project, magnetic-confinement★ | **kyllä** |
| `fusion-society` | pakollinen | fusion-reactions, inside-iter | – |
| `fotoni` | pakollinen | photoelectric, classical-limits★, atom-models★, quantum-tunnelling★, magnetic-confinement★ | **kyllä (4 ★)** |
| `fr-*` | pakollinen | vain ranskan sisällä (+ `fr-cadarache` → `iter-project`) | – |
| muut ★ (`binding-energy` yllä; `iter-media`, `iter-video`, `fusion-debate`, `fusion-timeline`, `global-fusion-explorer`) | ★ | pakollisiin ja ★-yksiköihin | – (★ saa nojata) |

**Löydökset (täydentävät 97.1 §2.1):**
1. Kahdeksan pakollista yksikköä nojaa ★-yksikköön (sama kuin 97.1), mutta riippuvuus on **ketjuinen**: `nucleus` → `atom-models`★ → `classical-limits`★. Pelkkä "yksi Essential background -osa per ★-yksikkö" ei riitä, jos ★-yksikkö itse nojaa toiseen ★-yksikköön; taustaosan on katettava ketju tai sen on nojattava vain pakollisiin.
2. `plasma` (luku 4) nojaa `fusion-reactions`iin (luku 3) mutta ei ★-yksikköön; hyvä.
3. `fusion-reactions` → `quantum-tunnelling`★ ja `binding-energy`★ ovat kriittisimmät: ilman niitä Q = 17,6 MeV ja Coulomb-esteen läpäisy jäävät perustelematta, ja ne kantavat `plasma`, `secret-fusion`, `inside-iter` ja `fusion-society` -ketjun.
4. `inside-iter` ja `secret-fusion` nojaavat `magnetic-confinement`★iin; `iter-project` kahteen ★:aan (`big-machines`, `tokamak-stellarator`). B 467 sallii tokamakin pakolliseksi, joten `tokamak-stellarator`in tokamak-osa on luonteva ydin (97.4–97.5 päättää rajauksen).
5. Fotoni nojaa neljään ★-yksikköön; Fotoni-yksikkö ei ole osa 8 kertaa, joten esitietoraja on erillinen päätös (kysymys 4).

### 1.2 Mitä oppilaan pitää osata ennen FY14:ää ja missä kohdassa (FY1–FY8/FY9)

Toimeksianto 4: motivoitunut FY1–FY2 suorittanut opiskelija. Taulukko kertoo, mihin yksikköön tieto tarvitaan, mistä se tulee kurssirakenteessa (`curriculum.json`; FY9 on kertauskurssi, ei uutta sisältöä) ja onko FY14:ssä tuki. "FY1–FY2 kattaa" tarkoittaa oppituntien otsikoita, ei sisältöä [sisältöä ei luettu].

| esitieto (toimeksiannon 4 lista + löydetyt) | tarvitaan (yksikkö, kerta) | missä kurssirakenteessa | FY1–FY2-opiskelijalle | tuki FY14:ssä nyt | ehdotus (ei toteutettu) |
|---|---|---|---|---|---|
| Energia ja teho ($P = E/t$) | `sun-puzzle` (3), `big-machines`, `fusion-society`, `inside-iter` | FY2 (fy2-1…3) | kattaa | `prior` "earlier physics courses" | ei toimenpidettä |
| Liikemäärä, säilyminen | `fusion-reactions` (3: reaktiotuotteiden energiajako), `quantum-tunnelling`★ | FY4 (fy4-9, fy4-10) | **ei kata** | vain `prior`-rivi | 2–3 lauseen tukiosa tarvitaan: 3,5 + 14,1 MeV -jaon perustelu (liikemäärän säilyminen) [tarkistettava: onko jako jo perusteltu tekstissä] |
| Sähköinen potentiaaliero, $qU$ | `photoelectric` (1), `fotoni` | FY6 (fy6-1, fy6-12) | **ei kata** | `prior`: "a charge $q$ moving through a voltage $U$ gains $qU$" | `photoelectric`in eV-määrittely sisältää sen (rivi 60); riittää, jos $qU$ näytetään määritelmässä; tarkista |
| Sähkökenttä, Coulombin laki | `nucleus`, `atom-models`★, `quantum-tunnelling`★, `fusion-reactions` | FY6 (fy6-10, fy6-11) | **ei kata** | `prior`: "Coulomb's law $F = kq_1q_2/r^2$ (earlier physics courses)" | tukiosa: vain "samanmerkkiset varaukset hylkivät, voima kasvaa etäisyyden pienetessä", ei laskuja |
| Magneettikenttä, Lorentzin voima | `magnetic-confinement`★, `plasma`, `secret-fusion`, `inside-iter`, `fotoni` | FY7 (fy7-1, fy7-2) | **ei kata** | `magnetic-confinement` opettaa kentän ja ympyräliikkeen yhdistelmän; `prior` "earlier physics courses" | kuuluu 97.4:n Essential background -osaan; ydinosa = Lorentzin voima ja ympyrärata ilman johtoa |
| Ympyräliike, $F = mv^2/r$ | `magnetic-confinement`★ | FY5 (fy5-3, fy5-4) | **ei kata** | `prior`-rivi | 2 lauseen kertaus samassa osassa |
| Dopplerin ilmiö | `iron-curtain` (5: Thomson-sironnan Doppler-levenemä; `unit.md` rivi 60) | FY5 (fy5-14) | **ei kata** | `prior`: "Doppler effect… (earlier physics courses)" | grep: Doppler esiintyy FY14:ssä vain `iron-curtain`issa (97.1 arveli, että aihe voi olla tarpeeton; **ei ole**, mutta käyttö on sivuasia). Ehdotus: yksi lause ("moving source… wavelength shifts") riittää; ei erillistä tukiosaa |
| Sähkömagneettinen säteily, $c = f\lambda$ | `classical-limits`★, `photoelectric` | FY7 (fy7-9) ja kaikilla yleistieto | osittain | `prior`: "earlier physics courses" | ei toimenpidettä; tarkista, että `photoelectric` ei vaadi mustan kappaleen spektriä itse (se nojaa `classical-limits`iin) |
| Elektronivoltti (eV) | `photoelectric` (1) | FY8 (spektrit), FY14 itse | – | **FY14 määrittelee itse** (`photoelectric` rivi 60) | ei toimenpidettä (valmis; tarkistettu grepillä) |
| Atomimassayksikkö (u) | `nucleus`, `binding-energy`★, `fusion-reactions` | FY8 (fy8-10), FY14 itse | – | **`nucleus` määrittelee** (rivi 21); `binding-energy` käyttää MeV ja u | ei toimenpidettä; ★-yksikkö `binding-energy` ei saa olla ainoa paikka |
| Eksponenttimuoto, suuruusluokat, etuliitteet | kaikki fysiikkayksiköt | FY1 (fy1-1, fy1-2) | kattaa | – | ei toimenpidettä |
| Lämpötila kelvineinä, kaasun tila $p = nkT$ | `classical-limits`★, `plasma` | FY3 (fy3-3, fy3-10) | **ei kata** | `plasma` `prior`: $p = nkT$ "earlier physics courses" | tukiosa `plasma`-yksikköön: yksi kaava, kaksi lausetta |
| Induktio, muuntaja | `tokamak-stellarator`★ | FY7 (fy7-5, fy7-8) | **ei kata** | `prior`: "electromagnetism course" | jos tokamak nostetaan ydinosaksi (B 467), tarvitaan 2 lausetta induktiosta |
| Sähköteho $P = RI^2$, liike-energia | `big-machines`★ | FY6 (fy6-6), FY4 (fy4-7) | osittain (E_k FY4) | `prior` | ★, ei tarvita ydinosassa |
| Ydinfysiikka: ydin, isotoopit, massavaje, fuusio | `nucleus`, `binding-energy`, `fusion-reactions` | FY8 (fy8-8, fy8-10, fy8-11) | **päällekkäisyys**, ei aukko | FY14 opettaa itse | FY8:n suorittaneelle toistoa: harkitse "Go further" -merkintä, ei sisällön poistoa |
| Atomimallit, spektrit, kvantti | `atom-models`★, `quantum-tunnelling`★ | FY8 (fy8-2…4) | päällekkäisyys | FY14 opettaa itse | sama |

**Lukemisen rajoitus.** "Ei kata" tarkoittaa, että aihe ei ole FY1/FY2:n oppituntien otsikoissa, ei sitä, että FY14 olisi vaikea. Useimmissa kohdissa FY14 jo rajaa käsittelyn käsitteelliseksi; tarkka tuen tarve ratkeaa, kun 97.4–97.5 lukee yksikön, johon tuki sijoitetaan.

### 1.3 Esitietopolku kertoina (ehdotus, B 467/B 468 huomioiden; ei päätös)

Käyttää 97.1 §3:n 8 kertaa. Alla vain esitiedon kannalta olennainen.

| kerta | pakollinen yksikkö | tarvittava tausta (ehdotettu tukiosa) | tuen paikka |
|---|---|---|---|
| 1 | `photoelectric` | mustan kappaleen säteily + Planckin vakio (`classical-limits`★ osaksi) | `photoelectric` alku |
| 2 | `nucleus` | Rutherfordin ydin (`atom-models`★ osaksi) | `nucleus` alku |
| 3 | `sun-puzzle`, `fusion-reactions` | massavaje/Q (`binding-energy`★), tunneloituminen käsitteellisesti (`quantum-tunnelling`★), liikemäärä 2–3 lausetta | `sun-puzzle` ja `fusion-reactions` alku |
| 4 | `plasma` | $p = nkT$, Lorentzin voima, ympyräliike | `plasma` ja `magnetic-confinement`-osa |
| 5 | `iron-curtain`, `secret-fusion` | Doppler (1 lause) | `iron-curtain` |
| 6 | (ei nykyisin pakollista yksikköä; B 467 sallii) | tokamak ydinosaksi `tokamak-stellarator`ista; induktio 2 lausetta | uusi pakollinen rajaus |
| 7 | `inside-iter`, `iter-project` | `big-machines`/tokamak-tausta lyhyenä | `iter-project` alku |
| 8 | `fusion-society` | Q_plasma vs. laitoksen sähkö (`inside-iter`) | – |

---

## 2. Mittausehdotus (vain ehdotus)

**Rajat.** Ei oppilastietojen keruuta, ei kirjautumista, ei tallennusta sivustolla, ei arviointikehyksen julkaisua. Sivusto ei lähetä mitään; ehdotukset toimivat paperilla, suullisesti tai opettajan omalla välineellä (laite, jos tarvitaan: ei mitään uutta; B 468). Kaikki mittaus on **opettajan omaa luokan tasolla** eikä tuota pisteitä, painoja tai arvosanoja.

### 2.1 Esitietojen mittaus (ennen kurssia ja ennen kutakin kertaa)

| mitä | miten (ehdotus) | laite | kesto | huom. |
|---|---|---|---|---|
| Lähtötaso, 8–10 kohtaa (taulukko 1.2: energia ja teho, liikemäärä, potentiaaliero, Coulomb, magneettikenttä, ympyräliike, $p = nkT$, eV/u, eksponenttimuoto) | **Itsearviointi paperilla** asteikolla "osaan selittää / tunnistan / en tunne" + yksi lyhyt oma esimerkki per kohta; opettaja laskee jakauman, ei nimiä | paperi | 10 min kurssin alussa | ei tallenneta sivustolle; tulos ohjaa vain tukiosien painotusta. **Kerääkö opettaja nimet?** → kysymys 3 |
| Rajatut tukiosat toimivat | opettaja kysyy suullisesti 2 min ennen kutakin kertaa ("Mitä tapahtuu varatulle hiukkaselle magneettikentässä?"), kirjaa käsien nostot | ei mitään | 2 min | luokan tasolla |
| Esitietoja ei oleteta | pakollinen yksikkö alkaa jo olemassa olevalla *Pohjatiedot*-rivillä (`prior`); ei uutta mittausta sivulla | – | – | sivun tekstiä ei muuteta |

### 2.2 FY14:n oppimisen mittaus (mitä on jo, mitä ehdotetaan)

Nykyiset välineet [luettu 97.1:n kautta, ei tarkistettu rivi riviltä]: jokaisessa yksikössä pohdinta/itsearviointi ja kolme tarkistusta (*Testaa ja arvioi* -vaihe, yleinen Ruukkilabra-ratkaisu, ei tallennusta); `fusion-debate`ssa kriteerit; CER-rakenne osassa yksiköitä (`secret-fusion`, `fusion-society`, `fusion-debate`, `iron-curtain`, `iter-video`, `fusion-timeline`, `confinement-concepts` [97.1]).

| mitattava | ehdotettu keino | opettajan työ | onko jo olemassa |
|---|---|---|---|
| Käsitteet (Q-arvo vs. Q_plasma, koossapito, tunneloituminen) | yksi ydinkysymys per kerta "exit ticket" -tyyppisesti suullisesti ("Why does ITER not produce electricity?") | kerran 2 min | osittain (kolme tarkistusta) |
| Punainen lanka "Why is fusion still so difficult?" | oppilaan oma yhden lauseen vastaus kerran per kerta paperilla/muistiinpanoissa, ei kerätä | 0 min (oma) | ei; 97.6 ehdottaa |
| Englannin käyttö (CLIL) | suullinen pari-vastaus CER-kehyksellä (Claim–Evidence–Reasoning) kerran kahdessa kerrassa | 5 min havainnointi | osittain |
| Ranska | tehtävät yksiköissä; ranskan opettajan oma arvio | – | olemassa |
| Projekti | työversio 97.8:ssa; ei arviointiasteikkoa tässä | – | ei |
| Fotoni | vierailun kolme vaihetta (Before/During/After) | – | tekstissä |

**Ei ehdoteta:** pisteitä, painoja, asteikkoa, poissaolojen vaikutusta, oppilaskohtaista seurantaa, sivustolle tallennettavaa dataa, kirjautumista. Arviointikehys kuuluu 97.11:een ja opettajan päätökseen (toimeksianto 12).

### 2.3 CLIL-kuorman mittaus (97.1:n puute; luku 8)

Skriptillä laskettu `unit.md`:n proosasta (sanat; sanaa/virke; lihavoidut termit; kaavat, SVG ja koodi pois). Ei mittaa ymmärrettävyyttä eikä sanaston vaikeutta, vain kuormaa; toimii vertailuun.

| yksikkö | laji | sanaa | sanaa/virke | lihavoitua termiä |
|---|---|---|---|---|
| `fotoni` | lab | 2 817 | 20,4 | 42 |
| `secret-fusion` | history | 2 102 | 18,1 | 29 |
| `iron-curtain` | clil | 1 553 | 20,4 | 23 |
| `photoelectric` | physics | 1 496 | 15,7 | 21 |
| `fusion-society` | physics | 1 474 | 16,9 | 30 |
| `big-machines`★ | history | 1 456 | 16,9 | 25 |
| `atom-models`★ | physics | 1 382 | 15,4 | 21 |
| `quantum-tunnelling`★ | physics | 1 377 | 16,6 | 20 |
| `inside-iter` | physics | 1 346 | 17,3 | 30 |
| `fusion-reactions` | physics | 1 225 | 19,1 | 16 |
| `plasma` | physics | 1 169 | 15,8 | 26 |
| `confinement-concepts`★ | physics | 1 133 | 17,4 | 32 |
| `sun-puzzle` | history | 1 075 | 18,5 | 14 |
| `fusion-debate`★ | clil | 1 058 | 19,6 | 14 |
| `classical-limits`★ | physics | 1 065 | 15,2 | 19 |
| `tokamak-stellarator`★ | physics | 1 032 | 16,9 | 29 |
| `magnetic-confinement`★ | physics | 982 | 15,8 | 21 |
| `nucleus` | physics | 980 | 15,3 | 25 |
| `binding-energy`★ | physics | 907 | 15,9 | 18 |
| `iter-project` | history | 872 | 18,2 | 12 |
| `global-fusion-explorer`★ | explorer | 816 | 18,5 | 16 |
| `fusion-timeline`★ | explorer | 737 | 18,9 | 10 |
| `iter-media`★ | clil | 685 | 20,1 | 11 |
| `iter-video`★ | clil | 674 | 21,1 | 15 |
| `fr-bonjour` / `fr-cadarache` / `fr-cafe` / `fr-lire` / `fr-nombres` | french | 899 / 668 / 557 / 426 / 566 | 11,0–22,4 | 8–19 |

Havainnot [suuntaa antavia]:
- Virkepituus vaihtelee 15–21 sanaa; pisimmät (≥ 20) ovat `fotoni`, `iron-curtain`, `iter-media`, `iter-video`. Ne ovat kielellisesti raskaimpia: ehdotus on katsoa ne ensin (97.9), ei lyhentää mekaanisesti.
- Termitiheys (lihavoituja termejä / 1 000 sanaa): korkein `confinement-concepts`★ (28), `tokamak-stellarator`★ (28), `nucleus` (26), `plasma` (22), `inside-iter` (22), `fusion-society` (20); matalin `fusion-reactions` (13) ja `big-machines` (17). Korkea tiheys + ketjuesitieto (`nucleus` → `atom-models`) kasautuu juuri kerroille 2 ja 4.
- Yksiköt `fotoni` (2 817 sanaa, 150 min) ja `secret-fusion` (2 102) ovat selvästi muita pidempiä; 75 minuutin kerralle ne eivät sovi yhtenä lukemisena [`fotoni` on erillinen vierailu; `secret-fusion` kuuluu kerrat 5].
- Word bank/Sentence starters/CER: rakenne on `inquiry.json`issa; mittaus ei kerro, kuinka monta uutta sanaa kukin yksikkö ottaa käyttöön. Seuraava vaihe (97.9): sanasto per yksikkö vs. edellisen yksikön sanasto.

### 2.4 Suullinen englannin käyttö (toimeksianto 8)

Ehdotus mittaukseksi: opettaja merkitsee jokaiselle kerralle (ei oppilaskohtaisesti) onko siinä ≥ 1 pari- tai ryhmäsuullinen tehtävä englanniksi. 97.1 ei laskenut tätä; arvio [ei tarkistettu]: osassa yksiköitä on Think–Pair–Share, osassa ei. Selvitetään 97.9:ssä `teacher.md`-tiedostoista.

---

## 3. Mitä ydinosiin rajataan (97.2 → 97.3–97.5)

Ehdotus 97.4:lle ja 97.5:lle. **Ei toteutettu, vaatii opettajan hyväksynnän (uusi teksti).**

1. **Essential background** -osat vain niihin pakollisiin yksiköihin, jotka nojaavat ★-yksikköön (taulukko 1.1): `photoelectric`, `nucleus`, `sun-puzzle`, `fusion-reactions`, `secret-fusion`, `inside-iter`, `iter-project`, `fotoni`. Osan on katettava **ketju** (esim. `nucleus` tarvitsee Rutherfordin ytimen; `atom-models`in loppu on turha).
2. ★-yksikkö säilyy täytenä "Go further" -aineistona; sen sisältöä ei poisteta.
3. **Matemaattinen raja:** Q-arvo ja massavaje ydinosaan ilman johdon vaatimusta; tunneloituminen käsitteellisesti (ei sovellettua laskua); Lorentzin voima ja ympyrärata ilman Larmor-säteen laskua.
4. **Tukiosat** (liikemäärä 2–3 lausetta, $qU$, $p = nkT$, Doppler 1 lause, induktio 2 lausetta) **vain** kohtiin, joissa tieto käytetään (toimeksianto 4), ei erillisenä kertauslukuna.
5. **Päällekkäisyys FY8:n kanssa:** FY8:n suorittanut oppilas näkee ydinfysiikan ja kvanttimallit uudelleen; ehdotus on "Go further" -polku, ei poistoa.

## 4. Kysymykset opettajalle

1. **Ketjurajaus:** riittääkö, että Essential background kattaa vain ketjun pakolliseen tarpeeseen (ehdotus), vai halutaanko kokonaiset ★-yksiköt pakollisiksi joihinkin kohtiin?
2. **Tokamak (B 467):** nostetaanko `tokamak-stellarator`in tokamak-osa kerran 6 pakolliseksi ydinosaksi ja `confinement-concepts` ★:ksi? Vai uusi lyhyt pakollinen osa?
3. **Lähtötason kysely:** saako luokan tasolla tehdä paperikyselyn (ei nimiä, ei tallennusta, ei sivustolla)? Haluatko nimet nähtäviksi vai ei?
4. **Fotoni:** edellyttääkö vierailu neljän ★-yksikön lukua (taulukko 1.1), vai riittääkö Fotoni-yksikön oma "Before the visit" + lyhyt Essential background -osa?
5. **FY1–FY2-opiskelija:** hyväksytäänkö tukiosat (liikemäärä, potentiaaliero, $p = nkT$, Doppler, induktio) lyhyinä, kohtaan sijoitettuina lisäyksinä, vai pidetäänkö kurssi rajattuna ilman niitä? Tämä ei ole uusi virallinen esitietovaatimus (toimeksianto 4).
6. **FY8-oppilas:** "Go further" -merkintä ydinfysiikan ja kvanttimallien toistoon vai ei merkintää?
7. **Suullinen mittaus:** halutaanko kerran per kerta (ei oppilaskohtaista) suullinen englannin tehtävä merkitä `teacher.md`:hen?
8. **Uudet opiskelijanäkyvät tekstit** (ehdotuksia; ei toteutettu): "Essential background" ja "Go further" otsikoina (osa 97.1 kysymystä 9) — hyväksytäänkö ne englanniksi?

## 5. Epävarmuudet ja lähteet

| väite | tila | tarkistus |
|---|---|---|
| Esitietoverkko (taulukko 1.1) | koneellisesti `prior`-listoista; tekstissä voi olla muita riippuvuuksia | 97.4–97.5 lukee yksikön ennen tukiosaa |
| "FY1–FY2 ei kata" (1.2) | perustuu `curriculum.json`in lukuotsikoihin | luettava oppitunnin sisältö (97.4) |
| D–T 3,5 + 14,1 MeV, Q = 17,6 MeV; liikemäärän säilyminen tuotteiden energiajaossa | standardifysiikka; yksikön oma perustelu [tarkistamatta] | 97.7 (`docs/physics-guardrails.md`) |
| Doppler `iron-curtain`issa (Thomson-sironta) | grep osoittaa käytön; fysikaalinen tarkkuus ei tarkistettu | 97.7 tiedekatselmoija |
| ITER-/JET-lukuja ei käytetty tässä dokumentissa | – | 97.7 |
| Sanamäärät/virkepituudet | oma skripti, suuntaa antava; ei sisällä `inquiry.json`ia | 97.9 mittaa kokonaisuuden |
| Valmiit tuki-selitykset eV ja u | luettu `photoelectric` r. 60 ja `nucleus` r. 21 | – |

## 6. Rajat ja sääntöjen noudattaminen

- Ei muutettu sivuja, sisältöä, kuvia, skriptejä, `local-courses.json`ia eikä `tyojono.md`:tä.
- Ei lupauksia rahoituksesta, matkoista tai opintopisteistä; ei oppilastietojen keruuta; ei uusia virallisia esitietovaatimuksia, asteikkoa tai painoja. Ei henkilönimiä eikä logoja.
- Tämä PR ei ajanut testejä eikä rakennusta.
