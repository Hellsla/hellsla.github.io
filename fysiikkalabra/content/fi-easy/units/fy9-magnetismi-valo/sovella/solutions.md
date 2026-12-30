## fy9-magnetismi-valo-s1

### a)
**Annettu:** kierrokset $N = 60$, pinta-ala $A = 0{,}060\,\text{m}^2$, magneettivuon tiheys $B = 0{,}50\,\text{T}$, pyörimistaajuus $f = 50\,\text{Hz}$
**Kysytty:** jännitteen huippuarvo $u_0$ ja tehollinen arvo $U$
**Periaate:** Käämi pyörii tasaisesti homogeenisessa kentässä. Silloin käämin läpi kulkeva vuo vaihtelee jaksollisesti eli samalla tavalla yhä uudelleen. Induktiolain mukaan käämiin syntyy sinimuotoinen jännite. Jännite on huippuarvossaan, kun käämin taso on kentän suuntainen. Silloin vuo muuttuu nopeimmin (luvut *Sähkömagneettinen induktio* ja *Generaattori ja vaihtovirta*).

Tehollinen arvo on se tasajännite, joka antaisi vastukseen saman keskimääräisen tehon. Sinimuotoisella jännitteellä tehollinen arvo on huippuarvo jaettuna luvulla $\sqrt{2}$.
**Kaava:** $u_0 = NBA \cdot 2\pi f$ ja $U = \dfrac{u_0}{\sqrt{2}}$
**Muunnokset:** Suureet ovat perusyksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $$
\begin{aligned}
u_0 &= 60 \cdot 0{,}50\,\text{T} \cdot 0{,}060\,\text{m}^2 \\
&\cdot 2\pi \cdot 50\,\tfrac{1}{\text{s}} \\
&= 565{,}5\,\text{V}
\end{aligned}
$$ ja $U = \dfrac{565{,}5\,\text{V}}{\sqrt{2}} = 399{,}9\,\text{V}$
**Vastaus:** Huippuarvo on $u_0 \approx 570\,\text{V}$ ja tehollinen arvo $U \approx 400\,\text{V}$. Vastauksissa on kaksi merkitsevää numeroa, kuten magneettivuon tiheydessä $0{,}50\,\text{T}$ ja pinta-alassa $0{,}060\,\text{m}^2$.
**Järkevyys:** Yksiköt sopivat: $\text{T} \cdot \text{m}^2 \cdot \tfrac{1}{\text{s}} = \tfrac{\text{Wb}}{\text{s}} = \text{V}$. Tehollinen arvo on pienempi kuin huippuarvo, kuten pitää. Lisäksi $400\,\text{V}$ on tavallinen teollisuuden jännite.

### b)
**Annettu:** generaattorin tehollinen jännite $U_1 = 400\,\text{V}$, linjan jännite $U_2 = 20{,}0\,\text{kV}$, teho $P = 150\,\text{kW}$; muuntaja on ideaalinen
**Kysytty:** kierrosten suhde $N_2 : N_1$ sekä virrat $I_1$ ja $I_2$
**Periaate:** Ideaalisessa muuntajassa jännitteiden suhde on sama kuin kierrosten lukumäärien suhde. Teho säilyy: $U_1 I_1 = U_2 I_2$ (luku *Muuntaja ja sähköenergian siirto*). Kun jännite kasvaa, virta pienenee samassa suhteessa. Jännitteet ja virrat ovat tehollisia arvoja, joten $P = UI$.
**Kaava:** $\dfrac{N_2}{N_1} = \dfrac{U_2}{U_1}$, $I_1 = \dfrac{P}{U_1}$ ja $I_2 = \dfrac{P}{U_2}$
**Muunnokset:** $20{,}0\,\text{kV} = 20{,}0 \cdot 1000\,\text{V} = 20\,000\,\text{V}$ ja $150\,\text{kW} = 150 \cdot 1000\,\text{W} = 150\,000\,\text{W}$
**Sijoitus:** $\dfrac{N_2}{N_1} = \dfrac{20\,000\,\text{V}}{400\,\text{V}} = 50$, $I_1 = \dfrac{150\,000\,\text{W}}{400\,\text{V}} = 375\,\text{A}$ ja $I_2 = \dfrac{150\,000\,\text{W}}{20\,000\,\text{V}} = 7{,}50\,\text{A}$
**Vastaus:** Toisiokäämissä on $50$ kertaa niin monta kierrosta kuin ensiökäämissä. Generaattorin puolella virta on $I_1 \approx 375\,\text{A}$ ja linjassa $I_2 \approx 7{,}50\,\text{A}$. Vastauksissa on kolme merkitsevää numeroa, kuten jännitteessä $20{,}0\,\text{kV}$ ja tehossa $150\,\text{kW}$.
**Järkevyys:** Virtojen suhde on $375 : 7{,}50 = 50$. Se on sama kuin kierrosten suhde. Lisäksi $U_2 I_2 = 20\,000\,\text{V} \cdot 7{,}50\,\text{A} = 150\,\text{kW}$, eli teho on sama kuin ensiössä.

### c)
**Annettu:** linjan virta $I_2 = 7{,}50\,\text{A}$ (b-kohta), resistanssi $R = 6{,}0\,\Omega$, linjan jännite $U_2 = 20{,}0\,\text{kV}$, teho $P = 150\,\text{kW}$; vertailuksi jännite $U_1 = 400\,\text{V}$
**Kysytty:** linjan sisäenergiaksi muuttuvan tehon osuus $\tfrac{P_\text{h}}{P}$ ja mitä tapahtuisi jännitteellä $400\,\text{V}$
**Periaate:** Linjan resistanssissa sähköenergiaa muuttuu sisäenergiaksi teholla $RI^2$. Siirtojännite $20\,\text{kV}$ ei ole linjan resistanssin yli. Siksi häviö lasketaan virrasta. Virta saadaan siirrettävästä tehosta (luku *Muuntaja ja sähköenergian siirto*).
**Kaava:** $I = \dfrac{P}{U}$ ja $P_\text{h} = RI^2$, joten $P_\text{h} = \dfrac{RP^2}{U^2}$ ja häviön osuus siirretystä tehosta $\dfrac{P_\text{h}}{P} = \dfrac{RP}{U^2}$
**Muunnokset:** Lopuksi osuus muutetaan prosenteiksi: kerrotaan luvulla $100\,\%$.
**Sijoitus:** $P_\text{h} = 6{,}0\,\Omega \cdot (7{,}50\,\text{A})^2 = 337{,}5\,\text{W}$, joten $\dfrac{P_\text{h}}{P} = \dfrac{337{,}5\,\text{W}}{150\,000\,\text{W}} = 0{,}00225 = 0{,}225\,\%$. Jännitteellä $400\,\text{V}$: $I = 375\,\text{A}$ ja $RI^2 = 6{,}0\,\Omega \cdot (375\,\text{A})^2 = 843\,750\,\text{W} \approx 844\,\text{kW}$
**Vastaus:** Linjassa muuttuu sisäenergiaksi noin $0{,}23\,\%$ tehosta. Vastauksessa on kaksi merkitsevää numeroa, kuten resistanssissa $6{,}0\,\Omega$. Jännitteellä $400\,\text{V}$ lauseke $RI^2$ antaisi $844\,\text{kW}$. Se on yli viisi kertaa niin paljon kuin siirrettävä teho. Siirto ei siis onnistuisi lainkaan. Jo linjan jännitehäviö $RI = 6{,}0\,\Omega \cdot 375\,\text{A} = 2250\,\text{V}$ olisi suurempi kuin koko jännite.
**Järkevyys:** Häviö on verrannollinen virran neliöön. Virta on kääntäen verrannollinen jännitteeseen. Kun jännite on $50$-kertainen, häviö pienenee kertoimella $50^2 = 2500$: $844\,\text{kW} : 2500 \approx 340\,\text{W}$. Tulos on sama.

### d)
**Kysytty:** toimiiko muuntaja tasajännitteellä
**Periaate:** Muuntajan toisiojännite syntyy induktiolla. Ensiövirta synnyttää rautasydämeen magneettivuon. Vain vuon muutos indusoi eli synnyttää toisiokäämiin jännitteen (luvut *Sähkömagneettinen induktio* ja *Muuntaja ja sähköenergian siirto*).
**Mallivastaus:** Ehdotus ei toimi. Tasavirta synnyttää rautasydämeen vakiovuon eli vuon, joka ei muutu. Muuttumaton vuo ei indusoi toisiokäämiin jännitettä. Vuo muuttuu vain sillä hetkellä, kun virta kytketään. Silloin toisioon syntyy lyhyt jännitepiikki. Siksi aurinkopaneelien tasajännite muutetaan ensin vaihtojännitteeksi vaihtosuuntaajalla. Vasta sen jälkeen muuntaja voi nostaa sen linjan jännitteeksi. Lisäksi tasavirralla ensiökäämin virtaa rajoittaa vain käämin pieni resistanssi. Siksi käämi voisi ylikuumentua.

### Yleisiä virheitä
- a-kohdassa annetaan huippuarvo tehollisena arvona, tai jaetaan väärään suuntaan, $u_0 \cdot \sqrt{2} \approx 800\,\text{V}$.
- a-kohdassa unohdetaan kerroin $2\pi$. Silloin tulos on $u_0 = 90\,\text{V}$.
- b-kohdassa virrat käännetään väärin päin. Oikein on näin: suuremman jännitteen puolella virta on pienempi.
- c-kohdassa häviö lasketaan lausekkeesta $\tfrac{U^2}{R} = \tfrac{(20\,000\,\text{V})^2}{6{,}0\,\Omega} \approx 67\,\text{MW}$. Tämä on väärin, koska siirtojännite ei ole linjan resistanssin yli.

### Hyväksytään myös
- c-kohdassa vertailu suhteena: $\tfrac{P_\text{h,400}}{P_\text{h,20k}} = \left(\tfrac{20\,000}{400}\right)^2 = 2500$, kun todetaan, että siirto $400\,\text{V}$:n jännitteellä on mahdoton.

## fy9-magnetismi-valo-s2

### a)
**Annettu:** ytimen taitekerroin $n_1 = 1{,}470$, kuoren taitekerroin $n_2 = 1{,}455$
**Kysytty:** pienin tulokulma $\alpha_\text{r}$, jolla valo pysyy ytimessä, ja suurin kulma säteen ja kuidun akselin välillä
**Periaate:** Valo pysyy ytimessä, jos se kokonaisheijastuu ytimen ja kuoren rajapinnasta. Kokonaisheijastuminen tarkoittaa, että kaikki valo heijastuu takaisin. Se on mahdollista, koska valo tulee aineesta, jonka taitekerroin on suurempi, aineeseen, jonka taitekerroin on pienempi. Kokonaisheijastuminen tapahtuu, kun tulokulma on suurempi kuin rajakulma (luku *Kokonaisheijastuminen ja valokuitu*). Tulokulma mitataan rajapinnan normaalista. Normaali on kohtisuorassa kuidun akselia vastaan. Siksi säteen ja akselin välinen kulma on $90^\circ - \alpha$.
**Kaava:** $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$, joten $\sin\alpha_\text{r} = \dfrac{n_2}{n_1}$, ja akselin suhteen $\beta_\text{max} = 90^\circ - \alpha_\text{r}$
**Muunnokset:** Taitekertoimilla ei ole yksikköä, joten muunnoksia ei tarvita.
**Sijoitus:** $\sin\alpha_\text{r} = \dfrac{1{,}455}{1{,}470} = 0{,}9898$, joten $\alpha_\text{r} = 81{,}81^\circ$ ja $\beta_\text{max} = 90^\circ - 81{,}81^\circ = 8{,}19^\circ$
**Vastaus:** Tulokulman on oltava vähintään $81{,}8^\circ$. Säde saa siis olla enintään $8{,}2^\circ$:n kulmassa kuidun akseliin nähden. Taitekertoimien ero $0{,}015$ tunnetaan vain kahden numeron tarkkuudella. Jo $0{,}001$:n muutos erossa siirtää rajakulmaa noin $0{,}3^\circ$. Rehellinen tarkkuus on siis noin $82^\circ$ ja $8^\circ$. Kymmenesosa ilmoitetaan vain vertailua varten.
**Järkevyys:** Taitekertoimet ovat lähes yhtä suuret. Siksi rajakulma on lähellä $90^\circ$:ta: vain säteet, jotka kulkevat lähes akselin suuntaisesti, pysyvät ytimessä. Lasin ja ilman välillä rajakulma olisi noin $43^\circ$.

### b)
**Annettu:** kuidun pituus $s = 14{,}0\,\text{km}$, ytimen taitekerroin $n_1 = 1{,}470$, $c = 3{,}00 \cdot 10^8\,\text{m/s}$, $\sin\alpha_\text{r} = 0{,}9898$ (a-kohta)
**Kysytty:** akselin suuntaisen pulssin kulkuaika $t$ ja jyrkimmän säteen lisäaika $\Delta t$
**Periaate:** Aineessa valo etenee nopeudella $v = \tfrac{c}{n}$ (luku *Valon heijastuminen ja taittuminen*). Akselin suuntainen säde kulkee kuidun pituuden. Jyrkin säde, joka vielä pysyy ytimessä, etenee kulmassa $90^\circ - \alpha_\text{r}$ akseliin nähden. Sen kulkema matka on kuidun pituus jaettuna tämän kulman kosinilla eli $\tfrac{s}{\sin\alpha_\text{r}}$ (luku *Kokonaisheijastuminen ja valokuitu*). Molemmat säteet etenevät ytimessä samalla nopeudella.
**Kaava:** $t = \dfrac{n_1 s}{c}$, jyrkimmälle säteelle $t' = \dfrac{t}{\sin\alpha_\text{r}}$ ja $\Delta t = t' - t$
**Muunnokset:** $14{,}0\,\text{km} = 14{,}0 \cdot 1000\,\text{m} = 14\,000\,\text{m}$ ja lopuksi $1\,\text{s} = 10^6\,\mu\text{s}$
**Sijoitus:** $t = \dfrac{1{,}470 \cdot 14\,000\,\text{m}}{3{,}00 \cdot 10^8\,\text{m/s}} = 6{,}860 \cdot 10^{-5}\,\text{s} = 68{,}60\,\mu\text{s}$, $t' = \dfrac{68{,}60\,\mu\text{s}}{0{,}9898} = 69{,}31\,\mu\text{s}$ ja $\Delta t = 69{,}31\,\mu\text{s} - 68{,}60\,\mu\text{s} = 0{,}71\,\mu\text{s}$
**Vastaus:** Akselin suuntainen pulssi kulkee matkan ajassa $t \approx 68{,}6\,\mu\text{s}$. Vastauksessa on kolme merkitsevää numeroa, kuten pituudessa $14{,}0\,\text{km}$. Jyrkimmin etenevä pulssi tulee perille noin $0{,}7\,\mu\text{s}$ myöhemmin. Tämä erotus tunnetaan vain yhden tai kahden numeron tarkkuudella.
**Järkevyys:** Valo etenee kuidussa nopeudella $\tfrac{3{,}00 \cdot 10^8\,\text{m/s}}{1{,}470} \approx 2{,}04 \cdot 10^8\,\text{m/s}$. Se on noin kaksi kolmasosaa valon nopeudesta tyhjiössä. Ero on noin $1\,\%$. Se vastaa matkojen suhdetta $\tfrac{1}{0{,}9898} \approx 1{,}010$. Jos pulssit lähtisivät tiheämmin kuin noin mikrosekunnin välein, ne voisivat sekoittua.

### c)
**Annettu:** vaimennuskerroin $a = 0{,}22\,\text{dB/km}$, pituus $L = 14{,}0\,\text{km}$, neljä jatkosta (lukumäärä $N_\text{j} = 4$), kunkin vaimennus $A_\text{j} = 0{,}10\,\text{dB}$, lähetysteho $P_0 = 2{,}0\,\text{mW}$; desibeliasteikon kerroin $\beta = 10\,\text{dB}$ (määritelmä)
**Kysytty:** vastaanotettu teho $P$
**Periaate:** Kuidun lasi vaimentaa eli heikentää valoa samassa suhteessa joka kilometrillä. Vaimennus ilmoitetaan desibeleinä. Peräkkäisten osien ja jatkosten vaimennukset desibeleinä lasketaan yhteen (luku *Soveltava luku: langaton lataus, induktioliesi ja kuituyhteys*).
**Kaava:** $A = aL + N_\text{j}A_\text{j}$ ja $A = \beta \cdot \lg \dfrac{P_0}{P}$, joten $P = P_0 \cdot 10^{-A/\beta}$
**Muunnokset:** Pituus on jo kilometreinä ja teho milliwatteina, joten muunnoksia ei tarvita.
**Sijoitus:** $A = 0{,}22\,\tfrac{\text{dB}}{\text{km}} \cdot 14{,}0\,\text{km} + 4 \cdot 0{,}10\,\text{dB} = 3{,}08\,\text{dB} + 0{,}40\,\text{dB} = 3{,}48\,\text{dB}$, joten $P = 2{,}0\,\text{mW} \cdot 10^{-0{,}348} = 2{,}0\,\text{mW} \cdot 0{,}4487 = 0{,}897\,\text{mW}$
**Vastaus:** Vastaanottimeen saapuu noin $0{,}90\,\text{mW}$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähetystehossa $2{,}0\,\text{mW}$ ja vaimennuskertoimessa $0{,}22\,\text{dB/km}$.
**Järkevyys:** $3\,\text{dB}$ vastaa suunnilleen sitä, että teho puolittuu. Siksi $3{,}5\,\text{dB}$ jättää vähän alle puolet, $45\,\%$. Tulos on uskottava, koska tietoliikennekuidussa valo kulkee kymmeniä kilometrejä ilman vahvistusta.

### d)
**Kysytty:** miksi loivasti kaartuva kuitu johtaa valoa mutta jyrkkä mutka päästää valon ulos
**Periaate:** Valo pysyy ytimessä, kun tulokulma ytimen ja kuoren rajapinnassa on suurempi kuin rajakulma. Tässä kuidussa tulokulman on oltava vähintään $81{,}8^\circ$ (luku *Kokonaisheijastuminen ja valokuitu*).
**Mallivastaus:** Loivassa kaaressa rajapinnan suunta muuttuu säteen matkalla vain vähän. Siksi säde osuu rajapintaan edelleen lähes sen suuntaisesti, ja tulokulma pysyy suurempana kuin rajakulma. Valo kokonaisheijastuu ja seuraa kuitua.

Jyrkässä mutkassa ulkokaaren rajapinta kääntyy säteen eteen. Siksi säde osuu rajapintaan jyrkemmin. Tulokulma pienenee alle $81{,}8^\circ$:n, valo taittuu kuoreen ja vuotaa ulos. Rajakulma on lähellä $90^\circ$:ta. Siksi jo melko pieni muutos tulokulmassa riittää. Tämän vuoksi kuitukaapelille ilmoitetaan pienin sallittu taivutussäde.

### Yleisiä virheitä
- a-kohdassa taitekertoimet käännetään väärin päin, $\sin\alpha_\text{r} = \tfrac{n_1}{n_2} > 1$, tai kulma akselin suhteen annetaan tulokulmana.
- b-kohdassa käytetään valon nopeutta tyhjiössä. Silloin tulos on $t \approx 46{,}7\,\mu\text{s}$.
- c-kohdassa vaimennus jaetaan kymmenellä ja kerrotaan tehoon, tai jatkosten vaimennus unohdetaan. Silloin tulos on $P \approx 0{,}98\,\text{mW}$.

## fy9-magnetismi-valo-s3

### a)
**Kysytty:** kuvaaja, jossa magneettivuon tiheys on etäisyyden funktiona, ja onko magneettivuon tiheys kääntäen verrannollinen etäisyyteen
**Kuvaaja:** Vaaka-akselilla on $r\ (\text{cm})$ ja pystyakselilla $B\ (\mu\text{T})$. Akselit alkavat nollasta. Kuusi pistettä merkitään taulukosta. Pisteitä ei yhdistetä murtoviivaksi. Niiden kautta voi piirtää tasaisen käyrän.

<svg data-fig="fy9-magnetismi-valo-s3-B" viewBox="0 0 600 440" role="img" aria-label="Kuvaaja: magneettivuon tiheys B mikrotesloina etäisyyden r funktiona senttimetreinä. Kuvassa on kuusi mustaa pistettä etäisyyksillä 2–12 cm. Arvot ovat 132 mikroteslasta 31 mikroteslaan. Pisteiden kautta kulkee katkoviivakäyrä. Käyrä laskee ensin jyrkästi ja sitten loivenee eli laskee hitaammin. Kun etäisyys kaksinkertaistuu 2 senttimetristä 4 senttimetriin, kenttä pienenee vain 132:sta 72:een. Kenttä ei pienene puoleen." style="max-width:100%;font-size:30px">
  <line x1="121.5" y1="380" x2="121.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="147.5" y1="380" x2="147.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="173" y1="380" x2="173" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="199" y1="380" x2="199" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="224.5" y1="380" x2="224.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="250" y1="380" x2="250" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="276" y1="380" x2="276" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="301.5" y1="380" x2="301.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="327" y1="380" x2="327" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="353" y1="380" x2="353" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="378.5" y1="380" x2="378.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="404.5" y1="380" x2="404.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="380" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="359.5" x2="430" y2="359.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="339.5" x2="430" y2="339.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="319" x2="430" y2="319" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="299" x2="430" y2="299" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="278.5" x2="430" y2="278.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="258.5" x2="430" y2="258.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="238" x2="430" y2="238" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="218" x2="430" y2="218" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="197.5" x2="430" y2="197.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="177.5" x2="430" y2="177.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="157" x2="430" y2="157" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="137" x2="430" y2="137" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="116.5" x2="430" y2="116.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="96.5" x2="430" y2="96.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="76" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="380" x2="444" y2="380" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M456,380 L443,386 L443,374 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="381" x2="96" y2="62" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,50 L102,63 L90,63 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="121.5" y1="380" x2="121.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="147.5" y1="380" x2="147.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="135.5" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$2$</div></foreignObject>
  <line x1="173" y1="380" x2="173" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="199" y1="380" x2="199" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="187" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$4$</div></foreignObject>
  <line x1="224.5" y1="380" x2="224.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="250" y1="380" x2="250" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="238" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$6$</div></foreignObject>
  <line x1="276" y1="380" x2="276" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="301.5" y1="380" x2="301.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="289.5" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$8$</div></foreignObject>
  <line x1="327" y1="380" x2="327" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="353" y1="380" x2="353" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="333.5" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$10$</div></foreignObject>
  <line x1="378.5" y1="380" x2="378.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="404.5" y1="380" x2="404.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="385" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$12$</div></foreignObject>
  <line x1="430" y1="380" x2="430" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="359.5" x2="96" y2="359.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="339.5" x2="96" y2="339.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="319" x2="96" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="299" x2="96" y2="299" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="278.5" x2="96" y2="278.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="45" y="260.5" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$50$</div></foreignObject>
  <line x1="89" y1="258.5" x2="96" y2="258.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="238" x2="96" y2="238" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="218" x2="96" y2="218" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="197.5" x2="96" y2="197.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="177.5" x2="96" y2="177.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="159.5" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$100$</div></foreignObject>
  <line x1="89" y1="157" x2="96" y2="157" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="137" x2="96" y2="137" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="116.5" x2="96" y2="116.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="96.5" x2="96" y2="96.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="76" x2="96" y2="76" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="58" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$150$</div></foreignObject>
  <foreignObject x="62" y="382" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$0$</div></foreignObject>
  <foreignObject x="462" y="362" width="91" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$r\ (\text{cm})$</div></foreignObject>
  <foreignObject x="86" y="16" width="75" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$B\ (\mu\text{T})$</div></foreignObject>
  <polyline points="142,86 144.5,99.5 147,112 149.5,123 152,133 154,142.5 156.5,151 159,158.5 161.5,166 164,173 166,179 168.5,185 171,190.5 173.5,196 176,201 178,205.5 180.5,210 183,214 185.5,217.5 188,221.5 190,225 192.5,228 195,231.5 197.5,234.5 200,237.5 202,240 204.5,242.5 207,245 209.5,247.5 212,250 214,252 216.5,254 219,256 221.5,258 224,260 226,262 228.5,263.5 231,265.5 233.5,267 236,268.5 238,270 240.5,271.5 243,273 245.5,274.5 248,275.5 250,277 252.5,278 255,279.5 257.5,280.5 259.5,282 262,283 264.5,284 267,285 269.5,286 271.5,287 274,288 276.5,289 279,290 281.5,290.5 283.5,291.5 286,292.5 288.5,293.5 291,294 293.5,295 295.5,295.5 298,296.5 300.5,297 303,298 305.5,298.5 307.5,299 310,300 312.5,300.5 315,301 317.5,302 319.5,302.5 322,303 324.5,303.5 327,304 329.5,304.5 331.5,305.5 334,306 336.5,306.5 339,307 341.5,307.5 343.5,308 346,308.5 348.5,309 351,309.5 353.5,309.5 355.5,310 358,310.5 360.5,311 363,311.5 365.5,312 367.5,312.5 370,312.5 372.5,313 375,313.5 377,314 379.5,314.5 382,314.5 384.5,315 387,315.5 389,315.5 391.5,316 394,316.5 396.5,317 399,317 401,317.5 403.5,318 406,318 408.5,318.5 411,318.5 413,319 415.5,319.5 418,319.5 420.5,320 423,320 425,320.5 427.5,320.5 430,321" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <circle cx="147.5" cy="112.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="173" cy="197.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="199" cy="234" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="250" cy="278.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="301.5" cy="297" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="404.5" cy="317" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="263" y="169.5" width="133" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px;color:#6b7480">$\text{loivenee}$</div></foreignObject>
</svg>

**Mallivastaus:** Kenttä pienenee yhä hitaammin, kun etäisyys kasvaa. Kenttä ei kuitenkaan ole kääntäen verrannollinen etäisyyteen.

Jos se olisi, kaksinkertainen etäisyys puolittaisi kentän. Kun etäisyys kasvaa $2{,}0\,\text{cm}$:stä $4{,}0\,\text{cm}$:iin, kenttä pienenee vain $132\,\mu\text{T}$:sta $72\,\mu\text{T}$:iin. Kun etäisyys kasvaa $4{,}0\,\text{cm}$:stä $8{,}0\,\text{cm}$:iin, kenttä pienenee $72\,\mu\text{T}$:sta $41\,\mu\text{T}$:iin. Myös tulo $Br$ kasvaa: $264$, $270$, $288$, $300$, $328$ ja $372\,\mu\text{T} \cdot \text{cm}$. Jos riippuvuus olisi kääntäen verrannollinen, tulo olisi vakio.

Käyrä ei siis lähesty nollaa vaan jotakin positiivista arvoa. Kentässä näyttää olevan osa, joka ei riipu etäisyydestä.

### b)
**Kysytty:** aineiston esitys niin, että pisteisiin sopii suora, perustelu ja sovitettu suora
**Kuvaaja:** Pitkän suoran johtimen kenttä on $B = \tfrac{\mu_0 I}{2\pi r} = \tfrac{\mu_0 I}{2\pi} \cdot \tfrac{1}{r}$. Siksi $B$ on suoraan verrannollinen etäisyyden käänteislukuun. Jos mukana on lisäksi vakiokenttä $b$, $B = k \cdot \tfrac{1}{r} + b$. Se on edelleen suora $(\tfrac{1}{r}, B)$-koordinaatistossa.

Lasketaan käänteisluvut: $50{,}0$, $33{,}3$, $25{,}0$, $16{,}7$, $12{,}5$ ja $8{,}33\,\tfrac{1}{\text{m}}$. Vaaka-akselilla on $\tfrac{1}{r}\ (\tfrac{1}{\text{m}})$ ja pystyakselilla $B\ (\mu\text{T})$.

Suora sovitetaan pisteiden lomitse eli niiden välistä. Suoraa ei pakoteta kulkemaan origon kautta, jotta mahdollinen vakiokenttä näkyy.

<svg data-fig="fy9-magnetismi-valo-s3-lin" viewBox="0 0 600 440" role="img" aria-label="Kuvaaja: magneettivuon tiheys B mikrotesloina etäisyyden käänteisluvun 1 per r funktiona yksikössä 1 per metri. Kuvassa on kuusi mustaa pistettä välillä 8–50 per metri. Arvot ovat 31:stä 132 mikroteslaan. Pisteisiin on sovitettu nouseva suora. Suoraa on jatkettu katkoviivana pystyakselille. Suora leikkaa pystyakselin noin arvossa 11 mikroteslaa, selvästi origon yläpuolella. Suoralta on ympyröity kaksi pistettä, (5,0; 23) ja (50; 132). Niistä luetaan kulmakerroin, noin 2,42 mikroteslaa kertaa metri." style="max-width:100%;font-size:30px">
  <line x1="126.5" y1="380" x2="126.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="156.5" y1="380" x2="156.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="187" y1="380" x2="187" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="217.5" y1="380" x2="217.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="248" y1="380" x2="248" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="278" y1="380" x2="278" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="308.5" y1="380" x2="308.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="339" y1="380" x2="339" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="369.5" y1="380" x2="369.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="399.5" y1="380" x2="399.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="380" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="359.5" x2="430" y2="359.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="339.5" x2="430" y2="339.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="319" x2="430" y2="319" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="299" x2="430" y2="299" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="278.5" x2="430" y2="278.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="258.5" x2="430" y2="258.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="238" x2="430" y2="238" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="218" x2="430" y2="218" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="197.5" x2="430" y2="197.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="177.5" x2="430" y2="177.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="157" x2="430" y2="157" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="137" x2="430" y2="137" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="116.5" x2="430" y2="116.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="96.5" x2="430" y2="96.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="76" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="380" x2="444" y2="380" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M456,380 L443,386 L443,374 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="381" x2="96" y2="62" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,50 L102,63 L90,63 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="126.5" y1="380" x2="126.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="156.5" y1="380" x2="156.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="137" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$10$</div></foreignObject>
  <line x1="187" y1="380" x2="187" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="217.5" y1="380" x2="217.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="198" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$20$</div></foreignObject>
  <line x1="248" y1="380" x2="248" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="278" y1="380" x2="278" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="258.5" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$30$</div></foreignObject>
  <line x1="308.5" y1="380" x2="308.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="339" y1="380" x2="339" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="319.5" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$40$</div></foreignObject>
  <line x1="369.5" y1="380" x2="369.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="399.5" y1="380" x2="399.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="380" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$50$</div></foreignObject>
  <line x1="430" y1="380" x2="430" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="359.5" x2="96" y2="359.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="339.5" x2="96" y2="339.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="319" x2="96" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="299" x2="96" y2="299" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="278.5" x2="96" y2="278.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="45" y="260.5" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$50$</div></foreignObject>
  <line x1="89" y1="258.5" x2="96" y2="258.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="238" x2="96" y2="238" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="218" x2="96" y2="218" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="197.5" x2="96" y2="197.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="177.5" x2="96" y2="177.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="159.5" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$100$</div></foreignObject>
  <line x1="89" y1="157" x2="96" y2="157" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="137" x2="96" y2="137" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="116.5" x2="96" y2="116.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="96.5" x2="96" y2="96.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="76" x2="96" y2="76" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="58" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$150$</div></foreignObject>
  <foreignObject x="62" y="382" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$0$</div></foreignObject>
  <foreignObject x="462" y="362" width="75" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$\tfrac{1}{r}\ (\tfrac{1}{\text{m}})$</div></foreignObject>
  <foreignObject x="86" y="16" width="75" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$B\ (\mu\text{T})$</div></foreignObject>
  <polyline points="146.5,318 399.5,113.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="96,358.5 146.5,318" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <circle cx="399.5" cy="112.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="298.5" cy="197.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="248" cy="234" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="197" cy="278.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="172" cy="297" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="146.5" cy="317" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="126.5" cy="333.5" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="126.5" y1="333.5" x2="126.5" y2="380" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="333.5" x2="126.5" y2="333.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="399.5" cy="112.5" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="399.5" y1="112.5" x2="399.5" y2="380" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="112.5" x2="399.5" y2="112.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="96" cy="358.5" r="6" fill="#2b8a3e"/>
  <line x1="101" y1="353.5" x2="114" y2="254.5" stroke="#2b8a3e" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="105" y="216" width="102" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px;color:#2b8a3e"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$b \approx 11\,\mu\text{T}$</span></div></foreignObject>
  <foreignObject x="108" y="78.5" width="148" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$k \approx 2{,}42\,\mu\text{T}\cdot\text{m}$</div></foreignObject>
</svg>

**Mallivastaus:** Pisteet asettuvat hyvin suoralle. Siksi pitkän suoran johtimen malli kuvaa aineistoa. Suora ei kuitenkaan kulje origon kautta. Se leikkaa pystyakselin noin arvossa $10$–$11\,\mu\text{T}$. Tätä tulkitaan d-kohdassa.

### c)
**Annettu:** kuvaajaan sovitettu suora; suoralta luetut pisteet $(5{,}0\,\tfrac{1}{\text{m}};\ 23\,\mu\text{T})$ ja $(50\,\tfrac{1}{\text{m}};\ 132\,\mu\text{T})$; virta $I = 12{,}0\,\text{A}$
**Kysytty:** tyhjiön permeabiliteetti $\mu_0$ ja sen vertailu taulukkoarvoon
**Periaate:** Mallin $B = \tfrac{\mu_0 I}{2\pi} \cdot \tfrac{1}{r} + b$ mukaan $(\tfrac{1}{r}, B)$-kuvaajan kulmakerroin on $k = \tfrac{\mu_0 I}{2\pi}$ (luku *Virtajohtimen ja käämin magneettikenttä*). Kulmakerroin luetaan sovitetulta suoralta kahdesta pisteestä, jotka ovat kaukana toisistaan. Mittauspisteitä ei käytetä (luku *Graafinen esitys ja suoran sovittaminen*). Vakiokenttä siirtää suoraa, mutta se ei muuta suoran kulmakerrointa. Siksi vakiokenttä ei vaikuta tulokseen.
**Kuvaajan lukeminen:** Suoralta luetaan kohdissa $\tfrac{1}{r} = 5{,}0\,\tfrac{1}{\text{m}}$ ja $\tfrac{1}{r} = 50\,\tfrac{1}{\text{m}}$ arvot $B \approx 23\,\mu\text{T}$ ja $B \approx 132\,\mu\text{T}$.
**Kaava:** $k = \dfrac{\Delta B}{\Delta(1/r)}$ ja $k = \dfrac{\mu_0 I}{2\pi}$, joten $\mu_0 = \dfrac{2\pi k}{I}$
**Muunnokset:** $1\,\mu\text{T} = 10^{-6}\,\text{T}$, ja $\text{T} = \tfrac{\text{Vs}}{\text{m}^2}$, joten $\tfrac{\text{T} \cdot \text{m}}{\text{A}} = \tfrac{\text{Vs}}{\text{Am}}$.
**Sijoitus:** $k = \dfrac{132\,\mu\text{T} - 23\,\mu\text{T}}{50\,\tfrac{1}{\text{m}} - 5{,}0\,\tfrac{1}{\text{m}}} = \dfrac{109\,\mu\text{T}}{45\,\tfrac{1}{\text{m}}} = 2{,}422\,\mu\text{T} \cdot \text{m} = 2{,}422 \cdot 10^{-6}\,\text{T} \cdot \text{m}$, joten $\mu_0 = \dfrac{2\pi \cdot 2{,}422 \cdot 10^{-6}\,\text{T} \cdot \text{m}}{12{,}0\,\text{A}} = 1{,}268 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$
**Vastaus:** $\mu_0 \approx 1{,}27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$. Vastauksessa on kolme merkitsevää numeroa, kuten virrassa $12{,}0\,\text{A}$ ja kuvaajalta luetuissa arvoissa.
**Järkevyys:** Taulukkoarvo on $4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}} = 1{,}257 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$. Ero on siis noin $0{,}9\,\%$. Lukemat vaihtelevat noin $1\,\mu\text{T}$. Suurimmilla $\tfrac{1}{r}$-arvoilla vaihtelu on alle $1\,\%$. Ero on siis mittaustarkkuuden rajoissa.

### d)
**Annettu:** suoran kulmakerroin $k \approx 2{,}42\,\mu\text{T} \cdot \text{m}$ ja vakiotermi $b \approx 10{,}9\,\mu\text{T}$ (c-kohdan luetuista pisteistä: $23\,\mu\text{T} - 2{,}422\,\mu\text{T} \cdot \text{m} \cdot 5{,}0\,\tfrac{1}{\text{m}}$), etäisyys $r = 50\,\text{cm}$, johtimen pituus $2{,}0\,\text{m}$
**Kysytty:** mitä vakiotermi kertoo mittauksesta ja anturin lukema $50\,\text{cm}$:n päässä
**Periaate:** Johtimen oma kenttä on kääntäen verrannollinen etäisyyteen. Siksi vakiotermi on kenttää, joka ei riipu virrasta eikä etäisyydestä.

Anturi pysyi samassa asennossa, eikä sitä nollattu. Siksi sen lukemaan sisältyy kaksi asiaa: Maan magneettikentän komponentti anturin suunnassa ja anturin oma nollakohta (luvut *Magneetit, magneettinen dipoli ja magneettikenttä* ja *Mittaaminen ja mittauksen luotettavuus*). Lukema kauempana saadaan sovitetun suoran yhtälöstä. Pitkän johtimen malli pätee kuitenkin vain, kun etäisyys on paljon pienempi kuin johtimen pituus.
**Kuvaajan lukeminen:** Suora leikkaa $B$-akselin noin arvossa $11\,\mu\text{T}$. Luetuista pisteistä saadaan $b = 23\,\mu\text{T} - 2{,}422\,\mu\text{T} \cdot \text{m} \cdot 5{,}0\,\tfrac{1}{\text{m}} = 10{,}9\,\mu\text{T}$.
**Kaava:** $B = \dfrac{k}{r} + b$
**Muunnokset:** $50\,\text{cm} = 50 \cdot 0{,}01\,\text{m} = 0{,}50\,\text{m}$
**Sijoitus:** $B = \dfrac{2{,}422\,\mu\text{T} \cdot \text{m}}{0{,}50\,\text{m}} + 10{,}9\,\mu\text{T} = 4{,}84\,\mu\text{T} + 10{,}9\,\mu\text{T} = 15{,}7\,\mu\text{T}$
**Vastaus:** Vakiotermi on noin $11\,\mu\text{T}$. Se on vakiokenttä, joka ei riipu johtimen virrasta. Se on Maan magneettikentän komponentti anturin suunnassa ja anturin nollakohdan siirtymä.

Tämän voi tarkistaa: mitataan lukema, kun virta on katkaistu. Silloin anturin pitäisi näyttää noin $11\,\mu\text{T}$. Mallin mukaan anturi näyttäisi $50\,\text{cm}$:n päässä noin $16\,\mu\text{T}$. Vastauksessa on kaksi merkitsevää numeroa, koska tulos riippuu kuvaajalta luetusta vakiotermistä.

Tulos on vain arvio, koska $50\,\text{cm}$ on mitatun alueen ($2$–$12\,\text{cm}$) ulkopuolella. Lisäksi johtimen pituus $2{,}0\,\text{m}$ ei ole enää paljon suurempi kuin etäisyys. Siksi johtimen oma kenttä on hieman pienempi kuin $4{,}8\,\mu\text{T}$.
**Järkevyys:** Etelä-Suomessa Maan kentän vaakakomponentti on noin $14\,\mu\text{T}$. Siksi $11\,\mu\text{T}$:n komponentti anturin suunnassa on uskottava. Vakiotermin saa myös kahdesta mittauksesta. Jos $B = \tfrac{k}{r} + b$, niin $b = 2B(4{,}0\,\text{cm}) - B(2{,}0\,\text{cm}) = 2 \cdot 72\,\mu\text{T} - 132\,\mu\text{T} = 12\,\mu\text{T}$. Tulos on lähes sama.

### Yleisiä virheitä
- a-kohdassa pisteet yhdistetään murtoviivaksi, tai kääntäen verrannollisuus päätellään pelkästä laskevasta käyrästä.
- b-kohdassa $B$ piirretään etäisyyden funktiona logaritmiasteikolla ilman perustelua, tai suora pakotetaan kulkemaan origon kautta. Silloin kulmakerroin ja $\mu_0$ tulevat liian suuriksi.
- c-kohdassa unohdetaan muuntaa mikroteslat tesloiksi tai etäisyys metreiksi. Silloin tulos on kertaluokkia väärä.
- d-kohdassa vakiotermi selitetään satunnaisvirheellä. Vakiotermi nostaa kuitenkin kaikkia lukemia saman verran.

### Hyväksytään myös
- c-kohdassa sovitusohjelman kulmakerroin $2{,}42\,\mu\text{T} \cdot \text{m}$ ja $\mu_0 \approx 1{,}27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$.
- d-kohdassa johtimen oman kentän arvio $4{,}8\,\mu\text{T}$ ja toteamus, että lukema on vakiokentän kanssa noin $16\,\mu\text{T}$.

## fy9-magnetismi-valo-s4

### a)
**Kysytty:** miten sateenkaari syntyy ja kummalla reunalla punainen on
**Periaate:** Taitekerroin riippuu aallonpituudesta. Tätä kutsutaan dispersioksi. Vedessä violetin taitekerroin on suurin ja punaisen pienin. Sateenkaaressa valo taittuu pisaraan, heijastuu pisaran takapinnasta ja taittuu ulos (luku *Dispersio: prisma ja sateenkaari*).
**Mallivastaus:** Auringonvalo tulee pisaraan ja taittuu sen etupinnassa. Sitten valo heijastuu pisaran takapinnasta ja taittuu uudelleen ulos. Veden taitekerroin on punaiselle $1{,}331$ ja violetille $1{,}343$. Siksi värit taittuvat eri määrän ja lähtevät pisarasta hieman eri suuntiin. Kirkkain valo lähtee punaisella noin $42^\circ$:n kulmassa ja violetilla noin $40{,}6^\circ$:n kulmassa vastapisteen suuntaan nähden. Vastapiste on katsojan pään varjon suunta.

Katsoja näkee punaista niistä pisaroista, jotka ovat $42^\circ$:n kulmassa. Violettia hän näkee pisaroista, jotka ovat hieman sisempänä. Siksi punainen on kaaren ulkoreunalla ja violetti sisäreunalla.

Sateenkaaren kohdalla juhlavieraan väite pitää paikkansa: värit erottuvat, koska eri värit taittuvat vedessä eri määrän.

### b)
**Kysytty:** miten saippuakuplan värit syntyvät ja miksi ohuin kohta näyttää tummalta
**Periaate:** Aallot heijastuvat ohuen kalvon kahdesta pinnasta ja interferoivat eli yhdistyvät. Kun valo tulee kohtisuoraan, aaltojen matkaero on $2nd$. Aalto kääntyy, kun se heijastuu ainetta vasten, jonka taitekerroin on suurempi (luku *Ohuen kalvon interferenssi*).
**Mallivastaus:** Kupla on ohut saippuavesikalvo. Kalvon molemmin puolin on ilmaa. Osa valosta heijastuu kalvon ulkopinnasta ja osa sisäpinnasta. Nämä aallot interferoivat.

Niiden matkaero $2nd$ riippuu kalvon paksuudesta $d$. Joillakin aallonpituuksilla aallot vahvistavat toisiaan, toisilla ne heikentävät toisiaan. Valkoisesta valosta jää jäljelle aallonpituuksien sekoitus, ja se näkyy värinä. Kalvon paksuus vaihtelee, joten väri vaihtuu raidoittain.

Vain ulkopinnan heijastus kääntää aallon, koska siinä valo heijastuu ilmasta saippuavettä vasten. Juuri ennen puhkeamista kuplan yläosa on hyvin ohut, $2nd \approx 0$. Siksi heijastuneet aallot ovat lähes vastakkaisessa vaiheessa. Ne kumoavat toisensa kaikilla aallonpituuksilla, ja kohta näyttää tummalta.

Kuplan kohdalla väite on väärä. Värit syntyvät interferenssistä, eivät taittumisesta. Väri riippuu kalvon paksuudesta.

### c)
**Kysytty:** miten CD-levy synnyttää värit, punaisen ja violetin ensimmäisen kertaluvun kulmat ja arvio väitteestä
**Periaate:** CD-levyssä on tiheitä uria, jotka toistuvat säännöllisin välein. Urat toimivat heijastushilana. Vierekkäisistä urista heijastuneet aallot vahvistavat toisiaan niissä suunnissa, joille $d\sin\theta = k\lambda$ (luku *Valon interferenssi ja diffraktio*).
**Mallivastaus:** CD-levyn pinnassa on ura, joka kulkee spiraalina. Uran vierekkäiset kierrokset ovat $1{,}6\,\mu\text{m}$:n päässä toisistaan. Jokainen ura heijastaa valoa. Eri urista heijastuneet aallot vahvistavat toisiaan vain niissä suunnissa, joissa niiden matkaero on kokonainen määrä aallonpituuksia.

Kun valo tulee kohtisuoraan, ensimmäinen kertaluku on punaiselle $\sin\theta = \tfrac{650 \cdot 10^{-9}\,\text{m}}{1{,}6 \cdot 10^{-6}\,\text{m}} = 0{,}41$ eli $\theta \approx 24^\circ$. Violetille se on $\sin\theta = \tfrac{400 \cdot 10^{-9}\,\text{m}}{1{,}6 \cdot 10^{-6}\,\text{m}} = 0{,}25$ eli $\theta \approx 14{,}5^\circ$. Punainen poikkeaa siis eniten. Pisarassa ja prismassa on päinvastoin. Tämä osoittaa, että värit syntyvät eri tavalla.

Kokonaisuutena juhlavieraan väite on väärä. Se pitää paikkansa vain sateenkaaressa. Kuplan värit syntyvät, kun kalvon kahden pinnan heijastukset interferoivat. CD-levyn värit syntyvät, kun monen uran heijastukset interferoivat. Niissä ei tarvita taittumista.

### Yleisiä virheitä
- a-kohdassa sanotaan, että punainen taittuu eniten, koska sen aallonpituus on pisin. Vedessä violetti taittuu kuitenkin eniten.
- b-kohdassa värit selitetään saippuan väriaineella tai taittumisella. Tai unohdetaan, että heijastus kääntää aallon. Silloin väitetään, että ohuin kohta on kirkas.
- c-kohdassa kulma lasketaan ilman sinin käänteisfunktiota, tai sanotaan, että violetti poikkeaa hilassa eniten.

## fy9-magnetismi-valo-s5

### a)
**Annettu:** hilassa on $N = 600$ viivaa millimetrillä, $L = 80{,}0\,\text{cm}$, $x_1 = 27{,}0\,\text{cm}$, $x_2 = 66{,}4\,\text{cm}$
**Kysytty:** laserin aallonpituus $\lambda$ kummastakin maksimista
**Periaate:** Hilan maksimit ovat niissä suunnissa, joille $d\sin\theta = k\lambda$. Hilavakio on viivojen välin pituus (luku *Valon interferenssi ja diffraktio*). Kulma saadaan varjostimen suorakulmaisesta kolmiosta: $\tan\theta = \tfrac{x}{L}$. Sini ja tangentti ovat lähes yhtä suuret vain pienillä kulmilla. Siksi kulma lasketaan ensin tangentista. Kulman sini lasketaan vasta sitten.
**Kaava:** $d = \dfrac{1}{N}$, missä $N$ on viivojen määrä pituusyksikköä kohti, $\theta_k = \tan^{-1}\dfrac{x_k}{L}$ ja $\lambda = \dfrac{d\sin\theta_k}{k}$, eli $\lambda = \dfrac{1}{kN}\sin\left(\tan^{-1}\dfrac{x_k}{L}\right)$
**Muunnokset:** $d = \dfrac{1\,\text{mm}}{600} = \dfrac{1 \cdot 10^{-3}\,\text{m}}{600} = 1{,}667 \cdot 10^{-6}\,\text{m}$. Etäisyyksien suhteessa yksiköt supistuvat pois. Lopuksi $1\,\text{m} = 10^9\,\text{nm}$.
**Sijoitus:** $\tan\theta_1 = \dfrac{27{,}0\,\text{cm}}{80{,}0\,\text{cm}} = 0{,}3375$, joten $\theta_1 = 18{,}65^\circ$ ja $\lambda = 1{,}667 \cdot 10^{-6}\,\text{m} \cdot \sin 18{,}65^\circ = 1{,}667 \cdot 10^{-6}\,\text{m} \cdot 0{,}3198 = 533{,}0\,\text{nm}$. $\tan\theta_2 = \dfrac{66{,}4\,\text{cm}}{80{,}0\,\text{cm}} = 0{,}830$, joten $\theta_2 = 39{,}69^\circ$ ja $\lambda = \dfrac{1{,}667 \cdot 10^{-6}\,\text{m} \cdot 0{,}6386}{2} = 532{,}2\,\text{nm}$
**Vastaus:** Ensimmäisestä kertaluvusta saadaan $\lambda \approx 533\,\text{nm}$ ja toisesta $\lambda \approx 532\,\text{nm}$. Vastauksissa on kolme merkitsevää numeroa, kuten etäisyyksissä.
**Järkevyys:** Molemmat kertaluvut antavat saman tuloksen. Se on vihreän valon aallonpituus, kuten laserin väri kertoo. Kulma $\theta_2 \approx 40^\circ$ on niin suuri, että $\sin\theta_2 = 0{,}64$ ja $\tan\theta_2 = 0{,}83$ eroavat selvästi.

### b)
**Kysytty:** ovatko ryhmän johtopäätökset perusteltuja
**Periaate:** Pienen kulman oletus $\sin\theta \approx \tfrac{x}{L}$ pätee vain pienillä kulmilla. Tulosta verrataan valmistajan arvoon epävarmuuden avulla. Ehto $k\lambda < d$ rajoittaa maksimien määrää (luvut *Valon interferenssi ja diffraktio* ja *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:** Kumpikaan johtopäätös ei ole perusteltu. Virhe on laskutavassa, ei laserissa. Pienen kulman oletus antaa ensimmäisestä kertaluvusta $\tfrac{1{,}667\,\mu\text{m} \cdot 0{,}270\,\text{m}}{0{,}800\,\text{m}} \approx 562\,\text{nm}$, eli noin $6\,\%$ liikaa. Toisesta kertaluvusta se antaa $692\,\text{nm}$, eli noin $30\,\%$ liikaa. Ero tangentin ja sinin välillä kasvaa, kun kulma kasvaa. Oikein laskettuna tulos on $532$–$533\,\text{nm}$.

Oletetaan, että etäisyydet tunnetaan noin $0{,}3\,\text{cm}$:n tarkkuudella. Silloin toisen kertaluvun ääriarvot antavat noin $530$–$535\,\text{nm}$. Tulos on siis sopusoinnussa eli sopii yhteen valmistajan arvon $532\,\text{nm}$ kanssa. Lisäksi laser näytti vihreältä. Jo se sulkee pois punaisen valon.

Kolmas kertaluku on olemassa, koska $$
\begin{aligned}
&3\lambda \\
&= 1{,}60\,\mu\text{m} \\
&< d \\
&= 1{,}667\,\mu\text{m}
\end{aligned}
$$. Kuitenkin $\sin\theta_3 = 0{,}958$, $\theta_3 \approx 73^\circ$, ja maksimi on $x_3 = 0{,}800\,\text{m} \cdot \tan 73{,}3^\circ \approx 2{,}7\,\text{m}$:n päässä keskimaksimista. Se on todennäköisesti seinän reunan ulkopuolella. Tai se on niin himmeä, ettei sitä huomattu. Hila ei siis ole viallinen.

### c)
**Kysytty:** miten mittausta parannetaan
**Periaate:** Suhteellinen epävarmuus pienenee, kun mitattava etäisyys on suuri verrattuna lukemisen epävarmuuteen. Systemaattiset virheet poistetaan mittaustavalla. Systemaattinen virhe on esimerkiksi vino asettelu, ja se vaikuttaa kaikkiin mittauksiin samalla tavalla. Tulos ilmoitetaan epävarmuuksineen (luvut *Mittaaminen ja mittauksen luotettavuus* ja *Oma kokeellinen tutkimus: suunnittelu, toteutus ja raportointi*).
**Mallivastaus:** Mitataan keskimaksimin molemmin puolin olevien maksimien $+k$ ja $-k$ välinen etäisyys ja puolitetaan se. Kahden valopisteen välin mittaaminen on tarkempaa kuin keskimaksimin keskikohdan arvioiminen. Jos etäisyydet eri puolille ovat yhtä suuret, säde osuu hilaan kohtisuoraan.

Käytetään toista kertalukua, jonka $x$ on suuri, tai kasvatetaan etäisyyttä $L$. Silloin lukemisen epävarmuus, noin $0{,}3\,\text{cm}$, on pieni osa mitatusta etäisyydestä. Arvioidaan $\Delta x$ ja $\Delta L$. Lasketaan aallonpituus niiden ääriarvoilla. Ilmoitetaan tulos muodossa $\lambda \pm \Delta\lambda$, esimerkiksi $(532 \pm 3)\,\text{nm}$, jotta sitä voi verrata valmistajan arvoon.

Mittaus toistetaan, mieluiten niin, että eri henkilöt lukevat tulokset. Laskussa käytetään tangenttia eikä pienen kulman oletusta. Turvallisuus: lasersäteeseen ei katsota, eikä sädettä suunnata kenenkään silmiin. Säteen tielle ei jätetä esineitä, jotka heijastavat valoa.

### Yleisiä virheitä
- a-kohdassa käytetään $\sin\theta = \tfrac{x}{L}$, tai käytetään $\sin\theta = \tfrac{x}{\sqrt{x^2 + L^2}}$ mutta unohdetaan jakaa kertaluvulla.
- a-kohdassa hilavakioksi otetaan $600\,\text{mm}$ tai $\tfrac{1}{600}\,\text{m}$.
- b-kohdassa johtopäätös hyväksytään, koska laskettu luku ”näyttää punaiselta”, tai epävarmuutta ei verrata eroon.
- c-kohdassa ehdotetaan vain toistoja. Toistot eivät poista laskutavan systemaattista virhettä.

## fy9-magnetismi-valo-s6

### a)
**Annettu:** magneettivuon tiheys $B = 1{,}20\,\text{T}$, protonin massa $m = 1{,}673 \cdot 10^{-27}\,\text{kg}$ ja varaus $q = 1{,}602 \cdot 10^{-19}\,\text{C}$; nopeus on kohtisuorassa kenttää vastaan
**Kysytty:** osoitus, että kierrosaika ei riipu vauhdista, ja jännitteen taajuus $f$
**Periaate:** Magneettinen voima $qvB$ on kohtisuorassa nopeutta vastaan. Siksi protoni on elektrodin sisällä tasaisessa ympyräliikkeessä. Voima on sen keskeisvoima eli voima, joka osoittaa ympyrän keskipisteeseen (luvut *Varatun hiukkasen liike sähkö- ja magneettikentässä* ja *Normaalikiihtyvyys ja ympyräliikkeen liikeyhtälö*). Yhdellä kierroksella protoni kulkee ympyrän kehän $2\pi r$ (luku *Ympyrärata: jaksonaika ja ratanopeus*). Protoni ylittää raon joka puolikierroksella. Silloin jännitteen suunnan on vaihduttava. Siksi jännitteen taajuus on sama kuin kierrostaajuus.
**Kaava:** $qvB = \dfrac{mv^2}{r}$, joten $r = \dfrac{mv}{qB}$, ja $T = \dfrac{2\pi r}{v} = \dfrac{2\pi m}{qB}$; vauhti supistuu pois, ja $f = \dfrac{1}{T} = \dfrac{qB}{2\pi m}$
**Muunnokset:** Suureet ovat perusyksiköissä. Lopuksi $1\,\text{MHz} = 10^6\,\text{Hz}$.
**Sijoitus:** $$
\begin{aligned}
T &= \dfrac{2\pi \cdot 1{,}673 \cdot 10^{-27}\,\text{kg}}{1{,}602 \cdot 10^{-19}\,\text{C} \cdot 1{,}20\,\text{T}} \\
&= 5{,}468 \cdot 10^{-8}\,\text{s}
\end{aligned}
$$, joten $f = \dfrac{1}{5{,}468 \cdot 10^{-8}\,\text{s}} = 1{,}829 \cdot 10^{7}\,\text{Hz} = 18{,}29\,\text{MHz}$
**Vastaus:** Kierrosaika $T = \tfrac{2\pi m}{qB}$ ei riipu vauhdista eikä säteestä. Nopeampi protoni kulkee suuremman ympyrän samassa ajassa. Jännitteen on vaihdeltava taajuudella $f \approx 18{,}3\,\text{MHz}$. Vastauksessa on kolme merkitsevää numeroa, kuten magneettivuon tiheydessä $1{,}20\,\text{T}$.
**Järkevyys:** Yksiköt: $\tfrac{\text{kg}}{\text{C} \cdot \text{T}} = \tfrac{\text{kg}}{\text{C} \cdot \tfrac{\text{N}}{\text{A} \cdot \text{m}}} = \tfrac{\text{kg} \cdot \text{m}}{\text{N} \cdot \text{s}} = \text{s}$. Taajuus on radiotaajuusaluetta. Syklotronien kiihdytysjännitteillä on tällaisia taajuuksia.

### b)
**Annettu:** liike-energia $E_\text{k} = 8{,}0\,\text{MeV}$, $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$, $m$, $q$ ja $B$ kuten a-kohdassa
**Kysytty:** protonin vauhti $v$ ja radan säde $r$, kun protoni tulee ulos
**Periaate:** Klassisessa mekaniikassa liike-energia on $\tfrac12 mv^2$. Radan säde saadaan keskeisvoiman yhtälöstä kuten a-kohdassa (luku *Varatun hiukkasen liike sähkö- ja magneettikentässä*). Klassinen mekaniikka riittää, jos vauhti jää selvästi pienemmäksi kuin valon nopeus.
**Kaava:** $v = \sqrt{\dfrac{2E_\text{k}}{m}}$ ja $r = \dfrac{mv}{qB}$
**Muunnokset:** $8{,}0\,\text{MeV} = 8{,}0 \cdot 10^6 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 1{,}282 \cdot 10^{-12}\,\text{J}$
**Sijoitus:** $v = \sqrt{\dfrac{2 \cdot 1{,}282 \cdot 10^{-12}\,\text{J}}{1{,}673 \cdot 10^{-27}\,\text{kg}}} = 3{,}914 \cdot 10^{7}\,\text{m/s}$ ja $r = \dfrac{1{,}673 \cdot 10^{-27}\,\text{kg} \cdot 3{,}914 \cdot 10^{7}\,\text{m/s}}{1{,}602 \cdot 10^{-19}\,\text{C} \cdot 1{,}20\,\text{T}} = 0{,}3406\,\text{m}$
**Vastaus:** Protonin vauhti on $v \approx 3{,}9 \cdot 10^7\,\text{m/s}$ ja radan säde $r \approx 0{,}34\,\text{m}$. Vastauksissa on kaksi merkitsevää numeroa, kuten energiassa $8{,}0\,\text{MeV}$.
**Järkevyys:** $\tfrac{v}{c} = \tfrac{3{,}914 \cdot 10^7\,\text{m/s}}{3{,}00 \cdot 10^8\,\text{m/s}} \approx 0{,}13$. Se on alle viidesosa. Tehtävän ehdon mukaan klassinen malli siis riittää. Elektrodien halkaisija on noin $70\,\text{cm}$. Se sopii sairaalan laitteeseen.

### c)
**Annettu:** raon jännite $U = 50\,\text{kV}$ ylityksellä, kaksi ylitystä kierroksessa, $E_\text{k} = 8{,}0\,\text{MeV}$, $T = 5{,}468 \cdot 10^{-8}\,\text{s}$ (a-kohta)
**Kysytty:** kierrosten lukumäärä $n$ ja kiihdytyksen kesto $t$
**Periaate:** Magneettinen voima on kohtisuorassa nopeutta vastaan. Siksi se ei tee työtä eikä muuta vauhtia. Vain raon sähkökenttä tekee työtä. Jokaisella ylityksellä protonin liike-energia kasvaa määrän $qU$ (luku *Potentiaalienergia ja potentiaali sähkökentässä*). Protoni ylittää raon kahdesti kierroksessa. Kierrosaika pysyy samana koko kiihdytyksen ajan (a-kohta).
**Kaava:** $n = \dfrac{E_\text{k}}{2qU}$ ja $t = nT$
**Muunnokset:** Protonin varaus on alkeisvaraus eli pienin vapaa varaus. Siksi $qU = 50\,\text{keV} = 0{,}050\,\text{MeV}$. Lopuksi $1\,\text{s} = 10^6\,\mu\text{s}$.
**Sijoitus:** $n = \dfrac{8{,}0\,\text{MeV}}{2 \cdot 0{,}050\,\text{MeV}} = 80$ ja $t = 80 \cdot 5{,}468 \cdot 10^{-8}\,\text{s} = 4{,}37 \cdot 10^{-6}\,\text{s} = 4{,}37\,\mu\text{s}$
**Vastaus:** Protoni tekee noin $80$ kierrosta, ja kiihdytys kestää noin $4{,}4\,\mu\text{s}$. Vastauksissa on kaksi merkitsevää numeroa, kuten energiassa $8{,}0\,\text{MeV}$.
**Järkevyys:** Ilman magneettikenttää sama energia vaatisi $8{,}0\,\text{MV}$:n jännitteen. Syklotroni saavuttaa sen $50\,\text{kV}$:n jännitteellä, koska samaa rakoa käytetään $160$ kertaa. Kulkumatka on alle $80 \cdot 2\pi \cdot 0{,}34\,\text{m} \approx 170\,\text{m}$. Siksi lyhyt aika on uskottava.

### d)
**Annettu:** $v = 3{,}914 \cdot 10^{7}\,\text{m/s}$ ja $r = 0{,}3406\,\text{m}$ (b-kohta)
**Kysytty:** kiihtyvyys $a$ ja sen suunta, kun protoni tulee ulos
**Periaate:** Elektrodin sisällä protoni on tasaisessa ympyräliikkeessä. Siksi sen kiihtyvyys on normaalikiihtyvyys. Normaalikiihtyvyys osoittaa radan keskipisteeseen (luku *Normaalikiihtyvyys ja ympyräliikkeen liikeyhtälö*). Saman tuloksen antaa Newtonin toinen laki magneettiselle voimalle.
**Kaava:** $a_\text{n} = \dfrac{v^2}{r}$, ja tarkistukseksi $a = \dfrac{qvB}{m}$
**Muunnokset:** Suureet ovat perusyksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $a_\text{n} = \dfrac{(3{,}914 \cdot 10^{7}\,\text{m/s})^2}{0{,}3406\,\text{m}} = 4{,}498 \cdot 10^{15}\,\text{m/s}^2$
**Vastaus:** Kiihtyvyys on $a \approx 4{,}5 \cdot 10^{15}\,\text{m/s}^2$, ja se osoittaa radan keskipisteeseen. Vastauksessa on kaksi merkitsevää numeroa, kuten b-kohdan tuloksissa.
**Järkevyys:** $$
\begin{aligned}
\tfrac{qvB}{m} &= \tfrac{1{,}602 \cdot 10^{-19}\,\text{C} \cdot 3{,}914 \cdot 10^{7}\,\text{m/s} \cdot 1{,}20\,\text{T}}{1{,}673 \cdot 10^{-27}\,\text{kg}} \\
&\approx 4{,}5 \cdot 10^{15}\,\text{m/s}^2
\end{aligned}
$$. Tulos on sama. Kiihtyvyys on valtava, koska protonin massa on hyvin pieni. Voima on noin $7{,}5 \cdot 10^{-12}\,\text{N}$.

### Yleisiä virheitä
- a-kohdassa kierrosaika lasketaan erikseen jollekin vauhdille, eikä todeta, että vauhti supistuu pois.
- b-kohdassa megaelektronivoltteja ei muunneta jouleiksi, tai käytetään elektronin massaa.
- c-kohdassa unohdetaan, että rako ylitetään kahdesti kierroksessa. Silloin kierroksia tulee $160$.
- d-kohdassa sanotaan, että kiihtyvyys osoittaa nopeuden suuntaan tai kiihdyttää protonia magneettikentässä.

### Hyväksytään myös
- a-kohdassa taajuuden laskeminen suoraan lausekkeesta $f = \tfrac{qB}{2\pi m}$.
- c-kohdassa vastaus $n = 80$ ilman desimaaleja, koska kierrosten määrä on kokonaisluku.

## fy9-magnetismi-valo-s7

### a)
**Annettu:** aineistosta (CERN, tarkistettu 16.11.2026) LHC:n kehän pituus $l = 26\,659\,\text{m}$ ja kierrosten määrä $N = 11\,245$ ajassa $t = 1\,\text{s}$; valon nopeus $c = 2{,}99792458 \cdot 10^8\,\text{m/s}$
**Kysytty:** protonien vauhti $v$ ja sen vertailu valon nopeuteen
**Periaate:** Kiihdytyksen jälkeen protonit kiertävät rengasta vakiovauhdilla. Siksi vauhti on kuljettu matka jaettuna ajalla, joka matkaan kului (luku *Ympyrärata: jaksonaika ja ratanopeus*). Yhdellä kierroksella protoni kulkee kehän pituuden. Sekunnissa se kulkee siis matkan $s = Nl$.
**Kaava:** $v = \dfrac{s}{t} = \dfrac{Nl}{t}$
**Muunnokset:** Suureet ovat perusyksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $$
\begin{aligned}
v &= \dfrac{11\,245 \cdot 26\,659\,\text{m}}{1\,\text{s}} \\
&= 299\,780\,455\,\text{m/s} \\
&\approx 2{,}9978 \cdot 10^{8}\,\text{m/s}
\end{aligned}
$$
**Vastaus:** Protonien vauhti on $v \approx 2{,}9978 \cdot 10^8\,\text{m/s}$. Vastauksessa on viisi merkitsevää numeroa, kuten aineiston luvuissa.

Vertailu: $$
\begin{aligned}
\dfrac{v}{c} &= \dfrac{2{,}9978 \cdot 10^{8}\,\text{m/s}}{2{,}99792458 \cdot 10^{8}\,\text{m/s}} \\
&\approx 0{,}99996
\end{aligned}
$$ Vauhti on siis käytännössä valon nopeus.

Laskettu ero on noin $12\,\text{km/s}$ eli $0{,}004\,\%$. Ero ei kuitenkaan kerro, kuinka paljon protonit jäävät valon nopeudesta. Aineiston luvut on pyöristetty kokonaisiksi metreiksi ja kierroksiksi. Jo tämä pyöristys sallii vauhdille välin $2{,}9976 \cdot 10^8\,\text{m/s}$ … $2{,}9980 \cdot 10^8\,\text{m/s}$. Valon nopeus on tällä välillä.

Aineistosta voi siis päätellä, että protonit kulkevat näiden lukujen tarkkuudella valon nopeudella. Todellista eroa valon nopeuteen aineistosta ei voi päätellä. Protonilla on massa, joten sen vauhti jää kuitenkin aina alle valon nopeuden.
**Järkevyys:** Valo kulkee sekunnissa noin $300\,000\,\text{km}$. Kehä on noin $27\,\text{km}$, ja se mahtuu tähän matkaan noin $\tfrac{300\,000\,\text{km}}{27\,\text{km}} \approx 11\,000$ kertaa. Aineiston $11\,245$ kierrosta sekunnissa sopii tähän.

### b)
**Annettu:** yhden protonin energia $E_1 = 6{,}8\,\text{TeV}$ (aineisto, tarkistettu 16.11.2026), $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$
**Kysytty:** energia $E_1$ jouleina
**Periaate:** Elektronivoltti on energian yksikkö. Se on energia, jonka alkeisvarauksen suuruinen varaus saa yhden voltin jännitteessä (luku *Potentiaalienergia ja potentiaali sähkökentässä*). Etuliite tera (T) tarkoittaa kerrointa $10^{12}$.
**Kaava:** $E_1 = 6{,}8\,\text{TeV} = 6{,}8 \cdot 10^{12}\,\text{eV}$, ja yksikön $\text{eV}$ paikalle sijoitetaan $1{,}602 \cdot 10^{-19}\,\text{J}$
**Muunnokset:** $1\,\text{TeV} = 10^{12}\,\text{eV}$ ja $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$
**Sijoitus:** $$
\begin{aligned}
E_1 &= 6{,}8 \cdot 10^{12} \cdot 1{,}602 \cdot 10^{-19}\,\text{J} \\
&= 1{,}0894 \cdot 10^{-6}\,\text{J}
\end{aligned}
$$
**Vastaus:** Yhden protonin energia on $E_1 \approx 1{,}1 \cdot 10^{-6}\,\text{J}$ eli noin $1{,}1\,\mu\text{J}$. Vastauksessa on kaksi merkitsevää numeroa, kuten energiassa $6{,}8\,\text{TeV}$.
**Järkevyys:** Arjen mittakaavassa energia on pieni. Esimerkiksi $2\,\text{mg}$:n hyttysellä on vauhdilla $1\,\text{m/s}$ liike-energia $\tfrac12 \cdot 2 \cdot 10^{-6}\,\text{kg} \cdot (1\,\text{m/s})^2 = 1 \cdot 10^{-6}\,\text{J}$. Yhdelle protonille energia on valtava. Kokeillaan laskea vauhti klassisesta liike-energiasta $\tfrac12 mv^2$ protonin massalla $1{,}673 \cdot 10^{-27}\,\text{kg}$. Silloin saadaan $$
\begin{aligned}
v &= \sqrt{\dfrac{2 \cdot 1{,}0894 \cdot 10^{-6}\,\text{J}}{1{,}673 \cdot 10^{-27}\,\text{kg}}} \\
&\approx 3{,}6 \cdot 10^{10}\,\text{m/s}
\end{aligned}
$$ Tämä on noin $120$ kertaa valon nopeus. Tulos on mahdoton ja ristiriidassa a-kohdan kanssa. Klassinen liike-energian lauseke ei siis päde näin suurilla energioilla. Energia kasvaa, vaikka vauhti pysyy alle valon nopeuden.

### c)
**Annettu:** yhdessä suihkussa noin $2500$ kimppua ja kimpussa $1{,}6 \cdot 10^{11}$ protonia (aineisto, tarkistettu 16.11.2026); yhden protonin energia $E_1 = 1{,}0894 \cdot 10^{-6}\,\text{J}$ (b-kohta)
**Kysytty:** yhteen protonisuihkuun varastoitunut energia $E$
**Periaate:** Suihkun energia on sen protonien energioiden summa. Kaikilla protoneilla on sama energia. Siksi summa on protonien lukumäärä $N$ kertaa yhden protonin energia. Renkaassa on kaksi suihkua. Tässä lasketaan yhden suihkun energia.
**Kaava:** $E = NE_1$, missä $N$ on kimppujen määrä kertaa protonien määrä kimpussa
**Muunnokset:** $1\,\text{MJ} = 10^6\,\text{J}$
**Sijoitus:** $N = 2500 \cdot 1{,}6 \cdot 10^{11}$ eli $N = 4{,}0 \cdot 10^{14}$, joten $$
\begin{aligned}
E &= 4{,}0 \cdot 10^{14} \cdot 1{,}0894 \cdot 10^{-6}\,\text{J} \\
&= 4{,}357 \cdot 10^{8}\,\text{J} \\
&= 435{,}7\,\text{MJ}
\end{aligned}
$$
**Vastaus:** Yhteen protonisuihkuun on varastoitunut energia $E \approx 4{,}4 \cdot 10^8\,\text{J} = 4{,}4 \cdot 10^2\,\text{MJ}$. Vastauksessa on kaksi merkitsevää numeroa, kuten energiassa $6{,}8\,\text{TeV}$ ja protonien määrässä $1{,}6 \cdot 10^{11}$.
**Järkevyys:** Suuruusluokka: protoneja on $4 \cdot 10^{14}$, ja jokaisella on noin $10^{-6}\,\text{J}$. Yhteensä tulee $4 \cdot 10^{8}\,\text{J}$. Protonien yhteinen massa on vain $4{,}0 \cdot 10^{14} \cdot 1{,}673 \cdot 10^{-27}\,\text{kg} \approx 6{,}7 \cdot 10^{-13}\,\text{kg}$ eli alle nanogramman. Suuri energia johtuu siis protonien energiasta eikä aineen määrästä.

### d)
**Annettu:** auton massa $m = 1500\,\text{kg}$ ja nopeus $v = 100\,\text{km/h}$; yhden suihkun energia $E = 4{,}357 \cdot 10^8\,\text{J}$ (c-kohta)
**Kysytty:** auton liike-energia $E_\text{k}$ ja suhde $\tfrac{E}{E_\text{k}}$ eli kuinka monen auton liike-energiaa suihkun energia vastaa
**Periaate:** Etenevän kappaleen liike-energia on $\tfrac12 mv^2$ (luku *Liike-energia, potentiaalienergia ja mekaaninen energia*). Auton vauhti on häviävän pieni valon nopeuteen verrattuna. Siksi klassinen lauseke sopii autolle, toisin kuin protonille b-kohdassa.
**Kaava:** $E_\text{k} = \tfrac12 mv^2$, ja autojen lukumäärä on suhde $\dfrac{E}{E_\text{k}}$
**Muunnokset:** $v = 100\,\text{km/h} = \dfrac{100 \cdot 1000\,\text{m}}{3600\,\text{s}} = 27{,}778\,\text{m/s}$
**Sijoitus:** $$
\begin{aligned}
E_\text{k} &= \tfrac12 \cdot 1500\,\text{kg} \cdot (27{,}778\,\text{m/s})^2 \\
&= 5{,}787 \cdot 10^{5}\,\text{J} \\
&= 0{,}5787\,\text{MJ}
\end{aligned}
$$ ja $\dfrac{E}{E_\text{k}} = \dfrac{4{,}357 \cdot 10^{8}\,\text{J}}{5{,}787 \cdot 10^{5}\,\text{J}} = 753$
**Vastaus:** Auton liike-energia on $E_\text{k} \approx 0{,}579\,\text{MJ}$. Siinä on kolme merkitsevää numeroa, kuten nopeudessa $100\,\text{km/h}$. Yhden protonisuihkun energia vastaa noin $750$ tällaisen auton liike-energiaa. Siinä on kaksi merkitsevää numeroa, kuten suihkun energiassa.
**Järkevyys:** Yksiköt: $\text{kg} \cdot \left(\tfrac{\text{m}}{\text{s}}\right)^2 = \text{N} \cdot \text{m} = \text{J}$. Maantienopeudella kulkevan auton liike-energia on puolen megajoulen luokkaa. Satojen megajoulien suihku vastaa siis satoja autoja. Näin suuri energia on alle nanogrammassa ainetta. Se selittää, miksi suihkua on ohjattava tarkasti. Jos suihku osuisi laitteen rakenteisiin, energia muuttuisi hetkessä niiden sisäenergiaksi.

### e)
**Kysytty:** magneettikenttien ja suprajohtavuuden merkitys LHC:n toiminnassa
**Periaate:** Magneettikentässä liikkuvaan varattuun hiukkaseen kohdistuu magneettinen voima. Voima on kohtisuorassa hiukkasen nopeutta vastaan (luku *Varatun hiukkasen liike sähkö- ja magneettikentässä*). Voima, joka on kohtisuorassa liikesuuntaa vastaan, ei tee työtä. Käämin magneettivuon tiheys on verrannollinen käämin virtaan (luku *Virtajohtimen ja käämin magneettikenttä*). Johtimessa, jonka resistanssi on $R$, sähköenergiaa muuttuu sisäenergiaksi teholla $P = RI^2$ (luku *Sähköteho ja vastuksen lämpeneminen*).
**Mallivastaus:** Aineiston mukaan (tarkistettu 16.11.2026) LHC:n $1232$ dipolimagneettia taivuttavat suihkujen rataa ja $392$ kvadrupolimagneettia kohdistavat suihkuja. Magneetit jäähdytetään supranesteisellä heliumilla lämpötilaan $1{,}9\,\text{K}$. Protonit kiihdytetään kiihdytysonteloissa.

Magneettinen voima on kohtisuorassa protonin nopeutta vastaan. Siksi se muuttaa vain nopeuden suuntaa. Protoni pyrkii kulkemaan suoraan, mutta dipolimagneettien kentässä sen rata kaartuu ympyrän kaareksi. Näin protoni pysyy renkaassa. Kvadrupolimagneettien kenttä ohjaa reunoille ajautuvia protoneja takaisin kohti suihkun keskustaa. Siksi suihku pysyy kapeana.

Magneettinen voima on kohtisuorassa liikesuuntaa vastaan, joten se ei tee työtä. Siksi magneettikenttä ei lisää protonin energiaa. Energia tulee kiihdytysonteloiden sähkökentästä. Sähkökenttä kohdistaa protoniin liikkeen suuntaisen voiman ja tekee työtä jokaisella kierroksella.

Mitä suurempi protonin energia on, sitä vahvempi kenttä tarvitaan pitämään se samalla radalla. Vahva kenttä vaatii käämiin hyvin suuren virran. Tavallisessa johtimessa sähköenergiaa muuttuisi sisäenergiaksi teholla $P = RI^2$. Teho kasvaa virran neliössä. Käämit kuumenisivat, ja sisäenergia olisi siirrettävä jatkuvasti pois jäähdyttämällä.

Lämpötilassa $1{,}9\,\text{K}$ käämien johdin on suprajohtavassa tilassa. Silloin sen resistanssi on nolla. Siksi $RI^2 = 0$, ja suuri virta kulkee käämissä ilman häviötehoa. Suprajohtavuus tekee siis vahvat kentät mahdollisiksi. Sen hinta on jäähdytys lähelle absoluuttista nollapistettä.

Radan sädettä ei voi laskea tällä kurssilla käytetystä lausekkeesta $r = \tfrac{mv}{qB}$ protonin massalla. Protonit kulkevat lähes valon nopeudella, eikä klassinen mekaniikka päde niille (b-kohta).

### Yleisiä virheitä
- a-kohdassa päätellään, että protonit kulkevat täsmälleen valon nopeudella tai sitä nopeammin. Toinen virhe: lasketusta $12\,\text{km/s}$:n erosta tehdään tarkka tulos, vaikka aineiston luvut on pyöristetty.
- b-kohdassa etuliite tera unohdetaan tai korvataan megalla, tai jaetaan luvulla $1{,}602 \cdot 10^{-19}$.
- c-kohdassa lasketaan vain yhden kimpun energia tai molempien suihkujen energia, noin $870\,\text{MJ}$. Kysytään kuitenkin yhden suihkun energiaa.
- d-kohdassa nopeutta ei muunneta yksikköön $\text{m/s}$. Silloin liike-energiaksi tulee $7{,}5\,\text{MJ}$ ja autoja vain $58$.
- e-kohdassa sanotaan, että magneettikenttä kiihdyttää protoneja tai antaa niille energiaa. Toinen virhe: sanotaan, että suprajohde itsessään synnyttää kentän ilman virtaa.

### Hyväksytään myös
- a-kohdassa vertailu arvoon $c = 3{,}00 \cdot 10^8\,\text{m/s}$, kun todetaan, että luvut eivät riitä erottamaan vauhtia valon nopeudesta ja että protoni, jolla on massa, jää sen alle.
- b-kohdassa vastaus $1{,}1\,\mu\text{J}$.
- c-kohdassa lasku b-kohdan pyöristetyllä arvolla $1{,}1 \cdot 10^{-6}\,\text{J}$. Se antaa saman tuloksen $4{,}4 \cdot 10^8\,\text{J}$.
- d-kohdassa lasku pyöristetyillä välituloksilla, $\tfrac{4{,}4 \cdot 10^8\,\text{J}}{5{,}79 \cdot 10^5\,\text{J}} \approx 760$ autoa.

## fy9-magnetismi-valo-s8

### a)
**Annettu:** kuvaaja, jossa pystyakselilla on $\sin\alpha_1$ ja vaaka-akselilla $\sin\alpha_2$, sovitettu suora; ilman taitekerroin $n_1 = 1{,}00$
**Kysytty:** akryylin taitekerroin $n$
**Periaate:** Valo tulee ilmasta akryyliin. Silloin taittumislaki on $n_1 \sin\alpha_1 = n \sin\alpha_2$ (luku *Valon heijastuminen ja taittuminen*). Kun $n_1 = 1{,}00$, saadaan $\sin\alpha_1 = n \sin\alpha_2$. Siis $(\sin\alpha_2, \sin\alpha_1)$-kuvaajan suoran kulmakerroin on $n$. Kulmakerroin luetaan sovitetulta suoralta. Sitä ei lueta yksittäisistä mittauspisteistä (luku *Graafinen esitys ja suoran sovittaminen*).
**Kuvaajan lukeminen:** Suoralta luetaan kaksi pistettä, jotka ovat kaukana toisistaan: $(0{,}30;\ 0{,}44)$ ja $(0{,}60;\ 0{,}89)$.
**Kaava:** $n = \dfrac{\Delta(\sin\alpha_1)}{\Delta(\sin\alpha_2)}$
**Muunnokset:** Muunnoksia ei tarvita. Sinit ovat lukuja, joilla ei ole yksikköä.
**Sijoitus:** $$
\begin{aligned}
n &= \dfrac{0{,}89 - 0{,}44}{0{,}60 - 0{,}30} \\
&= \dfrac{0{,}45}{0{,}30} \\
&= 1{,}5
\end{aligned}
$$
**Vastaus:** $n = 1{,}5$ (ei yksikköä). Tuloksessa on kaksi merkitsevää numeroa, kuten kuvaajalta luetuissa arvoissa.
**Järkevyys:** Akryylin taitekerroin on suurempi kuin $1$. Se pätee kaikille läpinäkyville aineille. Arvo $1{,}5$ sopii akryylille ja lasille. Valo taittuu akryyliin tullessaan kohti pinnan normaalia. Siksi $\sin\alpha_2 < \sin\alpha_1$, ja suoran kulmakertoimen pitää olla suurempi kuin $1$.

### b)
**Annettu:** $n = 1{,}5$ (a-kohta), $c = 3{,}00 \cdot 10^8\,\text{m/s}$, levyn paksuus $d = 15\,\text{cm}$
**Kysytty:** valon nopeus $v$ akryylissä ja kulkuaika $t$ levyn läpi
**Periaate:** Taitekerroin kertoo, kuinka paljon hitaammin valo etenee aineessa kuin tyhjiössä (ilmassa): $n = \dfrac{c}{v}$ (luku *Valon heijastuminen ja taittuminen*). Kohtisuoraan kulkeva valo ei taitu. Se kulkee matkan $d$ tasaisella nopeudella $v$.
**Kaava:** $v = \dfrac{c}{n}$ ja $t = \dfrac{d}{v}$
**Muunnokset:** Paksuus metreinä: $d = 15\,\text{cm} = 0{,}15\,\text{m}$
**Sijoitus:** $$
\begin{aligned}
v &= \dfrac{3{,}00 \cdot 10^8\,\text{m/s}}{1{,}5} \\
&= 2{,}0 \cdot 10^8\,\text{m/s}
\end{aligned}
$$ ja $$
\begin{aligned}
t &= \dfrac{0{,}15\,\text{m}}{2{,}0 \cdot 10^8\,\text{m/s}} \\
&= 7{,}5 \cdot 10^{-10}\,\text{s} \\
&= 0{,}75\,\text{ns}
\end{aligned}
$$
**Vastaus:** Valon nopeus akryylissä on $v = 2{,}0 \cdot 10^8\,\text{m/s}$ ja kulkuaika levyn läpi $t = 0{,}75\,\text{ns}$. Tuloksissa on kaksi merkitsevää numeroa, kuten taitekertoimessa.
**Järkevyys:** Nopeus on kolmasosan pienempi kuin ilmassa. Se sopii siihen, että $n > 1$ tarkoittaa hitaampaa etenemistä aineessa. Ilmassa sama matka vie $\dfrac{0{,}15\,\text{m}}{3{,}00 \cdot 10^8\,\text{m/s}} = 0{,}50\,\text{ns}$, joten aika $0{,}75\,\text{ns}$ on järkevä.

### c)
**Annettu:** $n = 1{,}5$ (akryyli), ilman taitekerroin $1{,}00$
**Kysytty:** kokonaisheijastuksen rajakulma $\alpha_\text{r}$, kun valo tulee akryylistä ilmaan
**Periaate:** Kokonaisheijastus on mahdollinen vain, kun valo tulee tiheämmästä aineesta harvempaan. Tässä valo tulee akryylistä ilmaan. Rajakulmassa taitekulma on $90^\circ$ (luku *Kokonaisheijastuminen ja valokuitu*). Taittumislaki antaa $n \sin\alpha_\text{r} = 1{,}00 \cdot \sin 90^\circ$.
**Kaava:** $\sin\alpha_\text{r} = \dfrac{1{,}00}{n}$, joten $\alpha_\text{r} = \arcsin\dfrac{1{,}00}{n}$
**Muunnokset:** Muunnoksia ei tarvita.
**Sijoitus:** $$
\begin{aligned}
\alpha_\text{r} &= \arcsin\dfrac{1{,}00}{1{,}5} \\
&= \arcsin 0{,}667 \\
&= 41{,}8^\circ
\end{aligned}
$$
**Vastaus:** Rajakulma on $\alpha_\text{r} \approx 42^\circ$. Tuloksessa on kaksi merkitsevää numeroa, kuten taitekertoimessa $1{,}5$. Tätä suuremmilla tulokulmilla valo heijastuu kokonaan.
**Järkevyys:** Rajakulma on pienempi kuin $90^\circ$. Se on sitä pienempi, mitä suurempi taitekerroin on. Lasilla ($n \approx 1{,}5$) rajakulma on myös noin $42^\circ$.

### d)
**Kysytty:** miksi suoran pitäisi kulkea origon kautta ja miksi taitekerroin määritetään kulmakertoimesta
**Periaate:** Malli on $\sin\alpha_1 = n \sin\alpha_2$ (luku *Valon heijastuminen ja taittuminen*), ja mittausaineisto sovitetaan suoralla (luku *Graafinen esitys ja suoran sovittaminen*).
**Mallivastaus:** Kun tulokulma on nolla, valo kulkee suoraan eikä taitu. Silloin taitekulmakin on nolla. Siis $\sin\alpha_1 = 0$ ja $\sin\alpha_2 = 0$, ja malli antaa suoran, joka kulkee pisteen $(0;\ 0)$ kautta. Kuvaajan suora kulkee lähes origon kautta, joten malli sopii mittaukseen.

Kulmien lukemisessa on satunnaista virhettä, ja pisteet ovat suoran molemmin puolin. Koko aineistoon sovitettu suora tasaa virheet. Siksi sen kulmakerroin on luotettavampi kuin yhden pisteen osamäärä $\sin\alpha_1 : \sin\alpha_2$. Taitekerroin on aineen ominaisuus. Se ei riipu tulokulmasta, joten kaikki pisteet ovat samalla suoralla. Kulmakerroin on sama pienillä ja suurilla kulmilla.

### Yleisiä virheitä
- a-kohdassa kulmakerroin lasketaan akseleilta väärin päin ($0{,}30 : 0{,}45$), jolloin tulokseksi tulee $0{,}67$ ja taitekerroin olisi alle $1$.
- a-kohdassa kulmakerroin luetaan mittauspisteistä eikä sovitetulta suoralta, tai käytetään vierekkäisiä pisteitä, jolloin lukuvirhe kasvaa.
- b-kohdassa levyn paksuutta $15\,\text{cm}$ ei muunneta metreiksi, tai nopeudeksi lasketaan $n c = 4{,}5 \cdot 10^8\,\text{m/s}$, mikä on suurempi kuin valon nopeus ilmassa.
- c-kohdassa lasketaan $\arcsin 1{,}5$ tai $\arcsin\dfrac{n}{1{,}00}$, jota ei ole olemassa, koska sinin arvo on enintään $1$.
- d-kohdassa sanotaan, että suoran pitää kulkea origon kautta, "koska kuvaaja on suora", ilman perustelua nollakulmalla.

### Hyväksytään myös
- c-kohdassa tulos $42^\circ$ tai $41{,}8^\circ$, kunhan tulos on laskettu taitekertoimesta; taitekertoimella $1{,}49$ saadaan $42{,}2^\circ$.
- b-kohdassa ajan ilmoittaminen muodossa $0{,}75 \cdot 10^{-9}\,\text{s}$.

## fy9-magnetismi-valo-s9

### a)
**Annettu:** kierrokset $N = 120$; kuvaajan taitepisteet $(0\,\text{s};\ 5{,}0\,\text{mWb})$, $(0{,}40\,\text{s};\ -3{,}0\,\text{mWb})$, $(0{,}60\,\text{s};\ -3{,}0\,\text{mWb})$ ja $(0{,}80\,\text{s};\ 0\,\text{mWb})$
**Kysytty:** induktiojännitteen suuruus aikaväleillä $0$–$0{,}40\,\text{s}$ ja $0{,}60$–$0{,}80\,\text{s}$
**Periaate:** Kun käämin läpi kulkeva vuo muuttuu, käämiin indusoituu jännite $e = -N\,\dfrac{\Delta\Phi}{\Delta t}$ (luku *Sähkömagneettinen induktio*). Kuvaaja on kummallakin aikavälillä suora. Silloin vuo muuttuu tasaisesti ja jännite on vakio. Jännitteen suuruus on vuon muutos jaettuna ajalla ja kerrottuna kierrosluvulla.
**Kuvaajan lukeminen:** Aikavälillä $0$–$0{,}40\,\text{s}$ vuo muuttuu arvosta $5{,}0\,\text{mWb}$ arvoon $-3{,}0\,\text{mWb}$ ja aikavälillä $0{,}60$–$0{,}80\,\text{s}$ arvosta $-3{,}0\,\text{mWb}$ arvoon $0\,\text{mWb}$.
**Kaava:** $\lvert e \rvert = N\,\dfrac{\lvert \Delta\Phi \rvert}{\Delta t}$
**Muunnokset:** Vuon yksikkö muunnetaan: $1\,\text{mWb} = 10^{-3}\,\text{Wb}$, joten $\lvert\Delta\Phi_1\rvert = 8{,}0\,\text{mWb} = 8{,}0 \cdot 10^{-3}\,\text{Wb}$ ja $\lvert\Delta\Phi_3\rvert = 3{,}0 \cdot 10^{-3}\,\text{Wb}$.
**Sijoitus:** $$
\begin{aligned}
\lvert e_1 \rvert &= 120 \cdot \dfrac{8{,}0 \cdot 10^{-3}\,\text{Wb}}{0{,}40\,\text{s}} \\
&= 120 \cdot 0{,}020\,\text{V} \\
&= 2{,}4\,\text{V}
\end{aligned}
$$ ja $$
\begin{aligned}
\lvert e_3 \rvert &= 120 \cdot \dfrac{\lvert\Delta\Phi_3\rvert}{0{,}20\,\text{s}} \\
&= 120 \cdot \dfrac{3{,}0 \cdot 10^{-3}\,\text{Wb}}{0{,}20\,\text{s}} \\
&= 120 \cdot 0{,}015\,\text{V} \\
&= 1{,}8\,\text{V}
\end{aligned}
$$
**Vastaus:** Aikavälillä $0$–$0{,}40\,\text{s}$ jännite on $2{,}4\,\text{V}$ ja aikavälillä $0{,}60$–$0{,}80\,\text{s}$ $1{,}8\,\text{V}$. Tuloksissa on kaksi merkitsevää numeroa, kuten kuvaajalta luetuissa vuon arvoissa.
**Järkevyys:** Ensimmäisellä aikavälillä vuo muuttuu enemmän ($8{,}0\,\text{mWb}$ ja $3{,}0\,\text{mWb}$), mutta aikaväli on myös kaksi kertaa niin pitkä. Kuvaajan suora on ensimmäisellä aikavälillä jyrkempi ($20\,\text{mWb/s}$ ja $15\,\text{mWb/s}$). Siksi jännitteen on oltava suurempi: $2{,}4\,\text{V} > 1{,}8\,\text{V}$.

### b)
**Annettu:** a-kohdan jännitteet $2{,}4\,\text{V}$ ja $1{,}8\,\text{V}$, piirin resistanssi $R = 8{,}0\,\Omega$, aikavälit $0{,}40\,\text{s}$ ja $0{,}20\,\text{s}$ sekä aikaväli $0{,}40$–$0{,}60\,\text{s}$, jolla vuo on vakio
**Kysytty:** sisäenergiaksi muuttuva sähköenergia $W$ koko ajalta $0$–$0{,}80\,\text{s}$
**Periaate:** Aikavälillä $0{,}40$–$0{,}60\,\text{s}$ vuo on vakio. Silloin jännite ja virta ovat nolla, eikä energiaa muutu. Muilla aikaväleillä jännite on vakio. Vastuksen $R$ lämpenemisteho on $P = \dfrac{e^2}{R}$ (luku *Sähköteho ja vastuksen lämpeneminen*). Energia on teho kerrottuna ajalla: $W = P\,\Delta t$.
**Kaava:** $W = \dfrac{e_1^2}{R}\,\Delta t_1 + \dfrac{e_3^2}{R}\,\Delta t_3$
**Muunnokset:** Muunnoksia ei tarvita. Jännite on voltteina, resistanssi ohmeina ja aika sekunteina, joten tulos on joulea.
**Sijoitus:** $$
\begin{aligned}
W &= \dfrac{(2{,}4\,\text{V})^2}{8{,}0\,\Omega} \cdot 0{,}40\,\text{s} \\
&+ \dfrac{(1{,}8\,\text{V})^2}{8{,}0\,\Omega} \cdot 0{,}20\,\text{s} \\
&= 0{,}72\,\text{W} \cdot 0{,}40\,\text{s} \\
&+ 0{,}41\,\text{W} \cdot 0{,}20\,\text{s} \\
&= 0{,}29\,\text{J} + 0{,}082\,\text{J} \\
&\approx 0{,}37\,\text{J}
\end{aligned}
$$
**Vastaus:** Sähköenergiaa muuttuu sisäenergiaksi $W \approx 0{,}37\,\text{J}$. Tuloksessa on kaksi merkitsevää numeroa, kuten resistanssissa $8{,}0\,\Omega$.
**Järkevyys:** Teho on alle watin ($0{,}72\,\text{W}$ ja $0{,}41\,\text{W}$), ja aikaa on alle sekunti. Siksi energia on alle joulen. Yksikkö: $\dfrac{\text{V}^2}{\Omega}\,\text{s} = \text{W}\,\text{s} = \text{J}$.

### c)
**Kysytty:** induktiovirran suunta eri aikaväleillä ja vuon nollakohdan vaikutus
**Periaate:** Jännite indusoituu vain, kun vuo muuttuu. Se riippuu vuon muutosnopeudesta (luku *Sähkömagneettinen induktio*). Lenzin lain mukaan induktiovirran magneettikenttä vastustaa vuon muutosta (luku *Lenzin laki ja pyörrevirrat*).
**Mallivastaus:** Aikavälillä $0{,}40$–$0{,}60\,\text{s}$ vuo on vakio, joten jännite ja virta ovat nolla.

Aikavälillä $0$–$0{,}40\,\text{s}$ vuo pienenee. Induktiovirta vastustaa pienenemistä. Sen oma magneettikenttä osoittaa siis vuon positiiviseen suuntaan, ja induktiojännite on positiivinen.

Aikavälillä $0{,}60$–$0{,}80\,\text{s}$ vuo kasvaa kohti nollaa. Induktiovirta vastustaa kasvua. Sen kenttä osoittaa siis negatiiviseen suuntaan, ja virta kulkee vastakkaiseen suuntaan kuin ensimmäisellä aikavälillä ($e = -1{,}8\,\text{V}$).

Vuo on nolla hetkellä $t = \dfrac{5{,}0\,\text{mWb}}{20\,\text{mWb/s}} = 0{,}25\,\text{s}$. Silloin vuon muutosnopeus on sama $-20\,\text{mWb/s}$ kuin ennen ja jälkeen. Induktiojännite on edelleen $2{,}4\,\text{V}$. Jännite riippuu vuon muutosnopeudesta eikä vuon arvosta. Siksi virran suunta ei muutu, vaikka vuon etumerkki vaihtuu.

### Yleisiä virheitä
- a-kohdassa vuon muutokseksi lasketaan $5{,}0\,\text{mWb} - 3{,}0\,\text{mWb}$. Vuo vaihtaa kuitenkin etumerkkiä. Oikea muutos on $8{,}0\,\text{mWb}$.
- a-kohdassa $\text{mWb}$ jää muuntamatta yksiköksi $\text{Wb}$, jolloin jännite on tuhatkertainen ($2400\,\text{V}$ oikean $2{,}4\,\text{V}$:n sijaan).
- b-kohdassa energia lasketaan koko ajalle yhdellä jännitteellä. Tai väli $0{,}40$–$0{,}60\,\text{s}$ otetaan mukaan, vaikka jännite on silloin nolla.
- c-kohdassa sanotaan, että virran suunta vaihtuu tai virta on nolla, kun vuo on nolla. Virta riippuu vuon muutosnopeudesta eikä vuon arvosta.

### Hyväksytään myös
- b-kohdassa teho muodossa $P = e I$ virran $I = \dfrac{e}{R}$ kautta: $I_1 = 0{,}30\,\text{A}$ ja $I_3 = 0{,}225\,\text{A}$ antavat saman tuloksen $0{,}37\,\text{J}$.

## fy9-magnetismi-valo-s10

### a)
**Annettu:** kiskojen väli (tangon pituus kentässä) $l = 0{,}40\,\text{m}$, magneettivuon tiheys $B = 0{,}25\,\text{T}$, nopeus $v = 1{,}6\,\text{m/s}$
**Kysytty:** tankoon indusoituva jännite $e$
**Periaate:** Kun tanko liikkuu, tangon, kiskojen ja vastuksen rajaama pinta-ala kasvaa. Silloin piirin läpi kulkeva vuo muuttuu, ja piiriin indusoituu jännite (luku *Sähkömagneettinen induktio*). Kenttä on kohtisuorassa piirin tasoa vastaan. Tanko liikkuu kohtisuoraan kenttää vastaan. Siksi vuon muutosnopeus on $B\,l\,v$.
**Kaava:** $\Delta\Phi = B\,l\,\Delta x$, josta $e = \dfrac{\Delta\Phi}{\Delta t} = B\,l\,\dfrac{\Delta x}{\Delta t} = B\,l\,v$
**Muunnokset:** Ei tarvita. Kaikki suureet ovat SI-yksiköissä.
**Sijoitus:** $$
\begin{aligned}
e &= 0{,}25\,\text{T} \cdot 0{,}40\,\text{m} \cdot 1{,}6\,\text{m/s} \\
&= 0{,}16\,\text{V}
\end{aligned}
$$
**Vastaus:** Tankoon indusoituu jännite $e = 0{,}16\,\text{V}$. Tuloksessa on kaksi merkitsevää numeroa, kuten lähtötiedoissa.
**Järkevyys:** Yksikkö: $\text{T}\,\text{m}\,\text{m/s} = \dfrac{\text{V}\,\text{s}}{\text{m}^2}\,\text{m}\,\dfrac{\text{m}}{\text{s}} = \text{V}$. Jännite on pieni, koska nopeus ja kenttä ovat pieniä.

### b)
**Annettu:** a-kohdan jännite $e = 0{,}16\,\text{V}$, resistanssi $R = 0{,}50\,\Omega$, $l = 0{,}40\,\text{m}$, $B = 0{,}25\,\text{T}$, nopeus on vakio
**Kysytty:** tangon läpi kulkeva virta $I$ ja tankoa vetävä voima $F$
**Periaate:** Virtapiirin ainoa resistanssi on vastus. Siksi virta saadaan Ohmin laista. Magneettikenttä kohdistaa virtaa kuljettavaan tankoon voiman (luku *Voima virtajohtimeen: sähkömoottori ja kaiutin*). Nopeus on vakio, joten tankoon kohdistuvien voimien summa on nolla. Vetävä voima on siis yhtä suuri kuin magneettinen voima ja vastakkaissuuntainen.
**Kaava:** $I = \dfrac{e}{R}$ ja $F = I\,l\,B$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
I &= \dfrac{0{,}16\,\text{V}}{0{,}50\,\Omega} \\
&= 0{,}32\,\text{A}
\end{aligned}
$$ ja $$
\begin{aligned}
F &= 0{,}32\,\text{A} \cdot 0{,}40\,\text{m} \cdot 0{,}25\,\text{T} \\
&= 0{,}032\,\text{N}
\end{aligned}
$$
**Vastaus:** Virta on $I = 0{,}32\,\text{A}$ ja vetävä voima on $F = 0{,}032\,\text{N} = 32\,\text{mN}$. Tuloksissa on kaksi merkitsevää numeroa.
**Järkevyys:** Voima on pieni, noin kolmen gramman painon verran, koska kenttä ja virta ovat pieniä. Yksikkö: $\text{A}\,\text{m}\,\text{T} = \text{N}$.

### c)
**Annettu:** $F = 0{,}032\,\text{N}$, $v = 1{,}6\,\text{m/s}$, $e = 0{,}16\,\text{V}$, $R = 0{,}50\,\Omega$
**Kysytty:** vetävän voiman teho $P_\text{mek}$, vastuksen sähköteho $P_\text{sähkö}$ ja niiden vertailu
**Periaate:** Voiman teho on voima kertaa nopeus. Vastuksessa sähköenergia muuttuu sisäenergiaksi. Sen teho on $\dfrac{e^2}{R}$ (luku *Sähköteho ja vastuksen lämpeneminen*). Jos energia säilyy, tehojen on oltava yhtä suuret.
**Kaava:** $P_\text{mek} = F\,v$ ja $P_\text{sähkö} = \dfrac{e^2}{R}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
P_\text{mek} &= 0{,}032\,\text{N} \cdot 1{,}6\,\text{m/s} \\
&= 0{,}051\,\text{W}
\end{aligned}
$$ ja $$
\begin{aligned}
P_\text{sähkö} &= \dfrac{(0{,}16\,\text{V})^2}{0{,}50\,\Omega} \\
&= 0{,}051\,\text{W}
\end{aligned}
$$
**Vastaus:** Molemmat tehot ovat $0{,}051\,\text{W}$ (kaksi merkitsevää numeroa). Vetäjän tekemä työ muuttuu kokonaan vastuksessa sisäenergiaksi, joka siirtyy lämpönä ympäristöön. Energia siis säilyy.
**Järkevyys:** Tehot ovat yhtä suuret, kuten energian säilymisen perusteella pitääkin olla. Jos vetävä voima olisi pienempi kuin magneettinen voima, tanko hidastuisi.

### d)
**Kysytty:** induktiovirran suunta ylhäältä katsottuna ja magneettisen voiman suunta suhteessa liikkeeseen
**Periaate:** Lenzin laki: induktiovirran oma magneettikenttä vastustaa vuon muutosta (luku *Lenzin laki ja pyörrevirrat*). Virran suunta saadaan oikean käden säännöllä.
**Mallivastaus:** Kun tanko liikkuu pois vastuksesta, tangon, kiskojen ja vastuksen rajaama pinta-ala kasvaa. Silloin ylöspäin osoittava vuo kasvaa.

Lenzin lain mukaan induktiovirran oma kenttä vastustaa kasvua. Siksi sen on osoitettava piirin sisällä alaspäin. Oikean käden säännön mukaan tällaisen kentän synnyttää virta, joka kiertää ylhäältä katsottuna myötäpäivään.

Tangossa kulkeva virta on magneettikentässä, ja siihen kohdistuu magneettinen voima. Sen täytyy vastustaa liikettä. Jos voima työntäisi tankoa liikkeen suuntaan, tanko kiihtyisi. Silloin vuo muuttuisi yhä nopeammin ja virta kasvaisi. Energiaa syntyisi tyhjästä. Koska voima vastustaa liikettä, tankoa vetävän henkilön työ on se energia, joka muuttuu vastuksessa sisäenergiaksi (c-kohta).

### Yleisiä virheitä
- a-kohdassa kerrotaan nopeus ja kenttä, mutta tangon pituus $l$ unohtuu. Silloin yksikkö ei ole voltti.
- b-kohdassa magneettiseksi voimaksi lasketaan $F = e\,B\,l$. Tai virran paikalla käytetään jännitettä. Virta saadaan jakamalla jännite resistanssilla.
- c-kohdassa verrataan voimaa ja tehoa keskenään. Tai johtopäätös jää tekemättä. Tehojen yhtäsuuruus johtuu energian säilymisestä.
- d-kohdassa virran suunnaksi sanotaan vastapäivään, koska vuon muutos sekoitetaan vuon suuntaan. Vuo osoittaa ylös ja kasvaa, joten induktiovirran kenttä osoittaa alas.

### Hyväksytään myös
- c-kohdassa sähköteho muodossa $$
\begin{aligned}
P &= e\,I \\
&= 0{,}16\,\text{V} \cdot 0{,}32\,\text{A} \\
&= 0{,}051\,\text{W}
\end{aligned}
$$ tai muodossa $P = R\,I^2$.

## fy9-magnetismi-valo-s11

### a)
**Annettu:** pudotuskorkeudet $h = 0{,}050\,\text{m}$ ja $h = 0{,}400\,\text{m}$, putoamiskiihtyvyys $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** magneetin nopeus $v$ käämin yläreunan kohdalla pienimmältä ja suurimmalta korkeudelta
**Periaate:** Ilmanvastus jätetään huomiotta, joten mekaaninen energia säilyy. Magneetin potentiaalienergian vähennys muuttuu liike-energiaksi (luku *Liike-energia, potentiaalienergia ja mekaaninen energia*). Oletus: ilmanvastus on mitätön, joten pudotus on vapaata putoamista.
**Kaava:** $m g h = \tfrac12 m v^2$, josta $v = \sqrt{2gh}$
**Muunnokset:** Ei tarvita. Korkeudet ovat metreinä.
**Sijoitus:** $$
\begin{aligned}
v_1 &= \sqrt{2 \cdot 9{,}81\,\text{m/s}^2 \cdot 0{,}050\,\text{m}} \\
&= 0{,}99\,\text{m/s}
\end{aligned}
$$ ja $$
\begin{aligned}
v_6 &= \sqrt{2 \cdot 9{,}81\,\text{m/s}^2 \cdot 0{,}400\,\text{m}} \\
&= 2{,}8\,\text{m/s}
\end{aligned}
$$
**Vastaus:** Nopeus on pienimmällä korkeudella $0{,}99\,\text{m/s}$ ja suurimmalla $2{,}8\,\text{m/s}$. Tuloksissa on kaksi merkitsevää numeroa, kuten korkeudessa $0{,}050\,\text{m}$. Oletus: ilmanvastus on mitätön.
**Järkevyys:** Korkeus kahdeksankertaistuu, joten nopeus kasvaa kertoimella $\sqrt{8} \approx 2{,}8$: $0{,}99 \cdot 2{,}8 \approx 2{,}8\,\text{m/s}$. Yksikkö: $\sqrt{\text{m/s}^2 \cdot \text{m}} = \text{m/s}$.

### b)
**Annettu:** kuusi paria $(h_i,\ U_i)$ taulukossa, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** vakio $k$ mallissa $U_\text{max} = k\,v$
**Periaate:** Induktiojännite syntyy, kun vuo muuttuu. Kun magneetti ei liiku ($v = 0$), vuo ei muutu eikä jännitettä ole. Siksi suoran täytyy kulkea origon kautta. Laske nopeudet energian säilymisestä. Sovita sitten origon kautta kulkeva suora pienimmän neliösumman menetelmällä. Vakio on suoran kulmakerroin (luku *Sähkömagneettinen induktio*).
**Kaava:** $v_i = \sqrt{2 g h_i}$ ja $k = \dfrac{\sum v_i U_i}{\sum v_i^2}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** Nopeudet ovat $0{,}99$, $1{,}40$, $1{,}72$, $1{,}98$, $2{,}43$ ja $2{,}80$ (yksikkönä $\text{m/s}$). Summat: $$
\begin{aligned}
\sum v_i U_i &= 0{,}99 \cdot 0{,}42 \\
&\; + 1{,}40 \cdot 0{,}58 \\
&\; + 1{,}72 \cdot 0{,}72 \\
&\; + 1{,}98 \cdot 0{,}82 \\
&\; + 2{,}43 \cdot 0{,}98 \\
&\; + 2{,}80 \cdot 1{,}08 \\
&= 9{,}5\,\text{V}\,\text{m/s}
\end{aligned}
$$ ja $$
\begin{aligned}
\sum v_i^2 &= 2g\,\sum h_i \\
&= 2 \cdot 9{,}81\,\text{m/s}^2 \cdot 1{,}20\,\text{m} \\
&= 23{,}5\,\text{m}^2/\text{s}^2
\end{aligned}
$$ joten $$
\begin{aligned}
k &= \dfrac{9{,}5\,\text{V}\,\text{m/s}}{23{,}5\,\text{m}^2/\text{s}^2} \\
&\approx 0{,}40\,\text{V}\,\text{s/m}
\end{aligned}
$$
**Vastaus:** Vakio on $k \approx 0{,}40\,\text{V}\,\text{s/m}$. Tuloksessa on kaksi merkitsevää numeroa, kuten jännitteissä.
**Järkevyys:** Yksittäiset suhteet $\dfrac{U_i}{v_i}$ ovat $0{,}39$–$0{,}42\,\text{V}\,\text{s/m}$, joten $k$ on niiden välissä. Yksikkö: $\text{V}/(\text{m/s}) = \text{V}\,\text{s/m}$.

### c)
**Annettu:** $N = 500$, $k \approx 0{,}403\,\text{V}\,\text{s/m}$, siirtymä $\Delta x = 1{,}0\,\text{cm}$
**Kysytty:** yhden kierroksen läpi kulkevan vuon muutos $\Delta\Phi$ siirtymällä $\Delta x$
**Periaate:** Käämissä on $N$ kierrosta, joten $U = N\,\dfrac{\Delta\Phi}{\Delta t}$. Pienellä siirtymällä vuon muutos ajassa on $\dfrac{\Delta\Phi}{\Delta t} = \dfrac{\Delta\Phi}{\Delta x}\,v$. Siksi $U_\text{max} = N\,\dfrac{\Delta\Phi}{\Delta x}\,v$. Kun tätä verrataan malliin $U_\text{max} = k\,v$, saadaan $k = N\,\dfrac{\Delta\Phi}{\Delta x}$. Oletus: vuon muutos siirtymää kohti on likimain vakio tällä lyhyellä matkalla.
**Kaava:** $\Delta\Phi = \dfrac{k\,\Delta x}{N}$
**Muunnokset:** $\Delta x = 1{,}0\,\text{cm} = 0{,}010\,\text{m}$.
**Sijoitus:** $$
\begin{aligned}
\Delta\Phi &= \dfrac{0{,}403\,\text{V}\,\text{s/m} \cdot 0{,}010\,\text{m}}{500} \\
&= 8{,}1 \cdot 10^{-6}\,\text{V}\,\text{s} \\
&= 8{,}1 \cdot 10^{-6}\,\text{Wb}
\end{aligned}
$$
**Vastaus:** Vuon muutos on $\Delta\Phi \approx 8{,}1\,\mu\text{Wb}$. Tuloksessa on kaksi merkitsevää numeroa.
**Järkevyys:** Pieni lieriömagneetti antaa yhden kierroksen läpi vuon, jonka suuruusluokka on mikroweberejä. Suuruusluokka kertoo luvun koon suunnilleen. Magneetin kentän ($\sim 0{,}1\,\text{T}$) ja kierroksen pinta-alan ($\sim 10^{-4}\,\text{m}^2$) tulo on $\sim 10\,\mu\text{Wb}$. Yksikkö: $\text{V}\,\text{s} = \text{Wb}$.

### d)
**Kysytty:** suhteen $U_\text{max}/v$ pieneneminen, sen syy, mittauksen parannus ja mallin kelpoisuus
**Periaate:** Mittauksen virheet ovat joko satunnaisia tai systemaattisia. Satunnainen virhe on hajontaa oikean arvon ympärillä. Systemaattinen virhe on poikkeama aina samaan suuntaan. Mallin kelpoisuus arvioidaan sen mukaan, millä alueella malli sopii aineistoon.
**Mallivastaus:** Suhteet $\dfrac{U_i}{v_i}$ ovat $0{,}42$, $0{,}41$, $0{,}42$, $0{,}41$, $0{,}40$ ja $0{,}39\,\text{V}\,\text{s/m}$. Ne eivät vaihtele satunnaisesti vaan pienenevät suurilla nopeuksilla. Kyse on siis systemaattisesta poikkeamasta.

Mahdollinen syy on mittausyksikön liian harva näytteenotto. Kun magneetti kulkee käämin läpi nopeasti, jännitehuippu on kapea. Yksi näyte voi osua huipun viereen, ja silloin mitattu huippuarvo jää liian pieneksi. Muita mahdollisia syitä ovat ilmanvastus ja pyörrevirrat käämin kehyksessä. Ilmanvastuksen takia todellinen nopeus on pienempi kuin $\sqrt{2gh}$.

Mittausta voisi parantaa. Näytteitä voisi ottaa tiheämmin. Jokaisen pudotuksen voisi toistaa useita kertoja. Lisäksi voisi käyttää useampia korkeuksia.

Malli $U_\text{max} = k\,v$ on pienillä nopeuksilla hyvä, ja hajonta on pientä. Suurilla nopeuksilla malli on vain likimääräinen. Vakiota $k$ ei kannata käyttää kaukana mitatun alueen ulkopuolella.

### e)
**Annettu:** $h = 1{,}00\,\text{m}$, $k \approx 0{,}403\,\text{V}\,\text{s/m}$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** jännite $U_\text{max}$ korkeudelta $1{,}00\,\text{m}$ ja arvion luotettavuus
**Periaate:** Käytetään sovitettua mallia $U_\text{max} = k\,v$ ja nopeutta $v = \sqrt{2gh}$. Korkeus on yli kaksinkertainen verrattuna suurimpaan mitattuun korkeuteen $0{,}400\,\text{m}$. Siksi arvio on ekstrapolaatio eli arvio mitatun alueen ulkopuolelle.
**Kaava:** $U_\text{max} = k\sqrt{2gh}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
U_\text{max} &= 0{,}403\,\text{V}\,\text{s/m} \\
&\; \cdot \sqrt{2 \cdot 9{,}81\,\text{m/s}^2 \cdot 1{,}00\,\text{m}} \\
&= 0{,}403\,\text{V}\,\text{s/m} \cdot 4{,}43\,\text{m/s} \\
&= 1{,}8\,\text{V}
\end{aligned}
$$
**Vastaus:** Jännitteeksi arvioidaan $1{,}8\,\text{V}$. Tuloksessa on kaksi merkitsevää numeroa. Arvio ei ole luotettava. Korkeus on kaukana mitatusta alueesta, ja suuri nopeus pienensi mitattua suhdetta. Siksi todellinen jännite on todennäköisesti arviota pienempi.
**Järkevyys:** Arvo jatkaa aineiston kasvavaa suuntaa ($1{,}08\,\text{V}$ korkeudella $0{,}400\,\text{m}$), ja sen suuruusluokka on järkevä.

### Yleisiä virheitä
- a-kohdassa käytetään kaavaa $v = gt$ tai $v = \sqrt{gh}$. Oikea kaava seuraa energian säilymisestä, ja massa supistuu.
- b-kohdassa sovitetaan suora, jolla on vapaa vakiotermi. Tai kulmakerroin lasketaan vain kahdesta pisteestä. Kun $v = 0$, jännite on nolla, joten suoran tulee kulkea origon kautta.
- c-kohdassa vuon muutokseksi lasketaan $\Delta\Phi = k\,\Delta x$ ilman kierroslukua $N$. Silloin tulos on $500$-kertainen.
- d-kohdassa poikkeama selitetään pelkällä "mittausvirheellä" tai "epätarkkuudella". Ei todeta, että poikkeama on systemaattinen, eikä nimetä syytä.
- e-kohdassa tulosta pidetään yhtä luotettavana kuin aineiston sisällä olevaa arvoa.

### Hyväksytään myös
- b-kohdassa kulmakerroin suhteiden $\dfrac{U_i}{v_i}$ keskiarvona $0{,}41\,\text{V}\,\text{s/m}$. Pienimmän neliösumman suora origon kautta antaa $0{,}40\,\text{V}\,\text{s/m}$.
- d-kohdassa jokin muu uskottava virhelähde (esimerkiksi magneetin kallistuminen käämissä), kun sen vaikutus mitattuun huippuarvoon perustellaan.

## fy9-magnetismi-valo-s12

### a)
**Annettu:** levyjen jännite $U = 900\,\text{V}$, väli $d = 2{,}0\,\text{cm}$, magneettivuon tiheys $B_1 = 0{,}30\,\text{T}$
**Kysytty:** sähkökentän voimakkuus $E$ ja nopeus $v$, jolla ioni pääsee valitsimen läpi
**Periaate:** Levyjen välinen kenttä on tasainen, joten $E = U/d$ (luku *Homogeeninen sähkökenttä*). Ioniin vaikuttavat sähköinen voima $qE$ ja magneettinen voima $qvB_1$. Ne osoittavat vastakkaisiin suuntiin (luku *Varatun hiukkasen liike sähkö- ja magneettikentässä*). Ioni kulkee suoraan, kun voimat ovat yhtä suuret.
**Kaava:** $E = \dfrac{U}{d}$ ja $q E = q v B_1$, josta $v = \dfrac{E}{B_1}$
**Muunnokset:** $d = 2{,}0\,\text{cm} = 0{,}020\,\text{m}$.
**Sijoitus:** $$
\begin{aligned}
E &= \dfrac{900\,\text{V}}{0{,}020\,\text{m}} \\
&= 4{,}5 \cdot 10^{4}\,\text{V/m} \\
&= 45\,\text{kV/m}
\end{aligned}
$$ ja $$
\begin{aligned}
v &= \dfrac{4{,}5 \cdot 10^{4}\,\text{V/m}}{0{,}30\,\text{T}} \\
&= 1{,}5 \cdot 10^{5}\,\text{m/s}
\end{aligned}
$$
**Vastaus:** Sähkökentän voimakkuus on $45\,\text{kV/m}$ ja valitsimen läpäisevä nopeus on $1{,}5 \cdot 10^{5}\,\text{m/s}$ ($150\,\text{km/s}$). Tuloksissa on kaksi merkitsevää numeroa, kuten lähtötiedoissa. Nopeus ei riipu ionin massasta eikä varauksesta.
**Järkevyys:** Nopeus on noin $0{,}05\,\%$ valonnopeudesta, joten tavallinen eli klassinen laskenta kelpaa. Yksikkö: $\dfrac{\text{V/m}}{\text{T}} = \dfrac{\text{V}}{\text{m}} \cdot \dfrac{\text{m}^2}{\text{V}\,\text{s}} = \dfrac{\text{m}}{\text{s}}$.

### b)
**Annettu:** $v = 1{,}5 \cdot 10^{5}\,\text{m/s}$, $B_2 = 0{,}50\,\text{T}$, $m = 20\,\text{u}$, $q = e$
**Kysytty:** radan säde $r$
**Periaate:** Ioni kulkee magneettikentässä ympyrärataa. Magneettinen voima on kohtisuorassa nopeutta vastaan, ja se toimii keskeisvoimana eli voimana, joka osoittaa ympyrän keskipisteeseen (luku *Varatun hiukkasen liike sähkö- ja magneettikentässä*). Newtonin II laki antaa $e v B_2 = \dfrac{m v^2}{r}$.
**Kaava:** $r = \dfrac{m v}{e B_2}$
**Muunnokset:** $$
\begin{aligned}
m &= 20\,\text{u} \\
&= 20 \cdot 1{,}6605 \cdot 10^{-27}\,\text{kg} \\
&= 3{,}32 \cdot 10^{-26}\,\text{kg}
\end{aligned}
$$.
**Sijoitus:** $$
\begin{aligned}
r &= \dfrac{m v}{e B_2} \\
&= \dfrac{4{,}98 \cdot 10^{-21}\,\text{kg}\,\text{m/s}}{8{,}01 \cdot 10^{-20}\,\text{C}\,\text{T}} \\
&= 0{,}062\,\text{m} \\
&= 62\,\text{mm}
\end{aligned}
$$
**Vastaus:** Radan säde on $r \approx 62\,\text{mm}$. Tuloksessa on kaksi merkitsevää numeroa.
**Järkevyys:** Säde on laboratoriolaitteen kokoluokkaa (kuusi senttimetriä). Yksikkö: $\dfrac{\text{kg} \cdot \text{m/s}}{\text{C}\,\text{T}} = \dfrac{\text{N}\,\text{s}}{\text{A}\,\text{s}\,\text{T}} = \text{m}$.

### c)
**Annettu:** $r_{20} = 62{,}2\,\text{mm}$, $$
\begin{aligned}
m_{22} - m_{20} &= 2\,\text{u} \\
&= 3{,}32 \cdot 10^{-27}\,\text{kg}
\end{aligned}
$$, $v$, $B_2$ ja $e$ kuten edellä
**Kysytty:** isotooppien osumakohtien etäisyys $\Delta x$
**Periaate:** Ioni osuu ilmaisimeen puoliympyrän jälkeen. Osumakohdan etäisyys tulokohdasta on siis läpimitta $2r$. Säde on suoraan verrannollinen massaan, kun nopeus, varaus ja kenttä ovat samat. Verrannollisuus tarkoittaa, että kun massa kasvaa tietyn osuuden, säde kasvaa saman osuuden.
**Kaava:** $\Delta x = 2 r_{22} - 2 r_{20} = \dfrac{2\,\Delta m\,v}{e B_2}$
**Muunnokset:** $2\,\text{u} = 2 \cdot 1{,}6605 \cdot 10^{-27}\,\text{kg} = 3{,}32 \cdot 10^{-27}\,\text{kg}$.
**Sijoitus:** $$
\begin{aligned}
\Delta x &= \dfrac{2\,\Delta m\,v}{e B_2} \\
&= \dfrac{9{,}96 \cdot 10^{-22}\,\text{kg}\,\text{m/s}}{8{,}01 \cdot 10^{-20}\,\text{C}\,\text{T}} \\
&= 0{,}012\,\text{m} \\
&= 12\,\text{mm}
\end{aligned}
$$
**Vastaus:** Osumakohdat ovat $\Delta x \approx 12\,\text{mm}$:n päässä toisistaan. Tuloksessa on kaksi merkitsevää numeroa.
**Järkevyys:** $^{22}\text{Ne}^+$:n massa on $10\,\%$ suurempi kuin $^{20}\text{Ne}^+$:n. Siksi läpimitta $124\,\text{mm}$ kasvaa $10\,\%$ eli noin $12\,\text{mm}$.

### d)
**Kysytty:** nopeudenvalitsimen tarkoitus ja sen puuttumisen vaikutus
**Periaate:** Radan säde on $r = \dfrac{m v}{e B_2}$, joten se riippuu sekä massasta että nopeudesta (luku *Varatun hiukkasen liike sähkö- ja magneettikentässä*). Nopeudenvalitsimessa sähköinen ja magneettinen voima ovat vastakkaissuuntaiset.
**Mallivastaus:** Radan säde riippuu massan lisäksi nopeudesta. Jos ionit lähtisivät eri nopeuksilla, samankin isotoopin ionit osuisivat eri kohtiin. Ilmaisimeen syntyisi leveä jakauma, jossa $^{20}\text{Ne}^+$:n ja $^{22}\text{Ne}^+$:n piikit menisivät päällekkäin.

Valitsimessa sähköinen voima $qE$ ja magneettinen voima $qvB_1$ ovat vastakkaissuuntaiset. Vain nopeudella $v = E/B_1$ voimien summa on nolla, ja ioni jatkaa suoraan aukkoon. Nopeampi ioni taipuu magneettisen voiman suuntaan ja hitaampi sähköisen voiman suuntaan. Kumpikaan ei pääse aukosta. Kaikilla läpi päässeillä ioneilla on siis sama nopeus, ja säde riippuu vain massasta.

### Yleisiä virheitä
- a-kohdassa etäisyys jää muuntamatta senttimetreistä metreiksi. Silloin sähkökenttä on sata kertaa liian pieni.
- b-kohdassa massana käytetään kilogrammoina lukua $20$. Tai atomimassayksikköä ei muunneta kilogrammoiksi.
- c-kohdassa lasketaan erotus $r_{22} - r_{20}$ eikä läpimittojen erotusta. Osumakohdat ovat läpimitan päässä tulokohdasta.
- d-kohdassa sanotaan, että valitsin "hidastaa" ioneja. Valitsin ei muuta läpi pääsevien ionien nopeutta. Se päästää läpi vain yhden nopeuden.

### Hyväksytään myös
- c-kohdassa laskenta erikseen: $r_{22} = 68{,}4\,\text{mm}$ ja $2(r_{22} - r_{20}) = 12{,}4\,\text{mm}$. Tulos on sama.

## fy9-magnetismi-valo-s13

### a)
**Annettu:** kuusi paria $(I_i,\ \Delta m_i)$ taulukossa
**Kysytty:** suoran $\Delta m = k\,I$ kulmakerroin $k$
**Periaate:** Johtimeen kohdistuva voima on suoraan verrannollinen virtaan (luku *Voima virtajohtimeen: sähkömoottori ja kaiutin*). Siksi myös lukeman pieneneminen on verrannollinen virtaan. Kun $I = 0$, voimaa ei ole ja vaaka on nollattu. Suoran täytyy siis kulkea origon kautta. Sovita origon kautta kulkeva suora pienimmän neliösumman menetelmällä.
**Kaava:** $k = \dfrac{\sum I_i\,\Delta m_i}{\sum I_i^2}$
**Muunnokset:** Ei tarvita. Lasketaan aluksi yksiköillä $\text{A}$ ja $\text{g}$.
**Sijoitus:** $$
\begin{aligned}
\sum I_i\,\Delta m_i &= 0{,}50 \cdot 0{,}45 \\
&\; + 1{,}00 \cdot 0{,}92 \\
&\; + 1{,}50 \cdot 1{,}37 \\
&\; + 2{,}00 \cdot 1{,}84 \\
&\; + 2{,}50 \cdot 2{,}30 \\
&\; + 3{,}00 \cdot 2{,}72 \\
&= 20{,}8\,\text{A}\,\text{g}
\end{aligned}
$$ ja $$
\begin{aligned}
\sum I_i^2 &= 0{,}25 + 1{,}00 + 2{,}25 \\
&\quad + 4{,}00 + 6{,}25 + 9{,}00 \\
&= 22{,}75\,\text{A}^2
\end{aligned}
$$ joten $$
\begin{aligned}
k &= \dfrac{20{,}8\,\text{A}\,\text{g}}{22{,}75\,\text{A}^2} \\
&\approx 0{,}91\,\text{g/A}
\end{aligned}
$$
**Vastaus:** Kulmakerroin on $k \approx 0{,}91\,\text{g/A}$. Tuloksessa on kaksi merkitsevää numeroa, kuten lukemissa. Pisteet ovat lähellä suoraa, eikä systemaattista poikkeamaa näy. Hajonta on siis pientä.
**Järkevyys:** Yksittäiset suhteet $\dfrac{\Delta m_i}{I_i}$ ovat $0{,}90$–$0{,}92\,\text{g/A}$, joten $k$ on niiden välissä. Yksikkö: massa jaettuna virralla on $\text{g/A}$.

### b)
**Annettu:** $k \approx 0{,}914\,\text{g/A}$, johtimen pituus $l = 5{,}0\,\text{cm}$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** magneettivuon tiheys $B$
**Periaate:** Magneetti kohdistaa virtaa kuljettavaan johtimeen voiman $F = I\,l\,B$. Kenttä on kohtisuorassa johtimeen nähden. Newtonin III lain mukaan johdin kohdistaa magneettiin yhtä suuren vastakkaissuuntaisen voiman. Vaaka näyttää tämän voiman lukeman muutoksena: $F = \Delta m\,g$.
**Kaava:** $I\,l\,B = \Delta m\,g$, josta $B = \dfrac{\Delta m}{I}\cdot\dfrac{g}{l} = \dfrac{k\,g}{l}$
**Muunnokset:** $k = 0{,}914\,\text{g/A} = 0{,}914 \cdot 10^{-3}\,\text{kg/A}$ ja $l = 5{,}0\,\text{cm} = 0{,}050\,\text{m}$.
**Sijoitus:** $$
\begin{aligned}
B &= \dfrac{k\,g}{l} \\
&= \dfrac{8{,}97 \cdot 10^{-3}\,\text{kg}\,\text{m/(A}\,\text{s}^2\text{)}}{0{,}050\,\text{m}} \\
&= 0{,}179\,\text{T}
\end{aligned}
$$
**Vastaus:** Magneettivuon tiheys on $B \approx 0{,}18\,\text{T}$. Tuloksessa on kaksi merkitsevää numeroa.
**Järkevyys:** Tulos on pienen kestomagneetin napojen välisen kentän suuruusluokkaa ($0{,}1$–$0{,}5\,\text{T}$). Yksikkö: $\dfrac{\text{kg}}{\text{A}} \cdot \dfrac{\text{m/s}^2}{\text{m}} = \dfrac{\text{N}}{\text{A}\,\text{m}} = \text{T}$.

### c)
**Kysytty:** virran suunta johtimessa
**Periaate:** Voiman suunta saadaan oikean käden säännöllä (luku *Voima virtajohtimeen: sähkömoottori ja kaiutin*). Peukalo osoittaa virran suuntaan, etusormi kentän suuntaan ja keskisormi voiman suuntaan. Newtonin III laki yhdistää vaa'an lukeman ja johtimeen kohdistuvan voiman.
**Mallivastaus:** Vaa'an lukema pienenee. Siksi magneettiin kohdistuu virran takia ylöspäin osoittava voima. Newtonin III lain mukaan johtimeen kohdistuu yhtä suuri alaspäin osoittava voima.

Kenttä osoittaa oikealle ja voima alaspäin. Oikean käden säännön mukaan tämä vaatii virran suunnaksi katsojasta poispäin. Tarkistus: jos virta olisi katsojaa kohti, voima osoittaisi ylöspäin. Silloin magneettiin kohdistuisi alaspäin osoittava vastavoima ja lukema kasvaisi.

### d)
**Annettu:** $k \approx 0{,}914\,\text{g/A}$, kentän ulottuvuus johtimessa $l = 4{,}6\,\text{cm}$
**Kysytty:** magneettivuon tiheys uudelleen ja muutos b-kohtaan verrattuna
**Periaate:** Magneettinen voima kohdistuu vain siihen johtimen osaan, joka on kentässä. Laskennassa käytetään siis kentässä olevaa pituutta.
**Kaava:** $B = \dfrac{k\,g}{l}$
**Muunnokset:** $l = 4{,}6\,\text{cm} = 0{,}046\,\text{m}$, $k = 0{,}914 \cdot 10^{-3}\,\text{kg/A}$.
**Sijoitus:** $$
\begin{aligned}
B &= \dfrac{k\,g}{l} \\
&= \dfrac{8{,}97 \cdot 10^{-3}\,\text{kg}\,\text{m/(A}\,\text{s}^2\text{)}}{0{,}046\,\text{m}} \\
&= 0{,}195\,\text{T}
\end{aligned}
$$
**Vastaus:** Magneettivuon tiheys on $B \approx 0{,}19\,\text{T}$ (tarkemmin $0{,}195\,\text{T}$). Tulos on noin $9\,\%$ suurempi kuin b-kohdassa, koska voimaan vaikuttaa vain kentässä oleva pituus.
**Järkevyys:** Pituus pienenee $\dfrac{4{,}6}{5{,}0} = 0{,}92$-kertaiseksi, joten $B$ kasvaa kertoimella $\dfrac{1}{0{,}92} \approx 1{,}09$: $$
\begin{aligned}
&0{,}179\,\text{T} \cdot 1{,}09 \\
&\approx 0{,}195\,\text{T}
\end{aligned}
$$.

### Yleisiä virheitä
- a-kohdassa kulmakerroin lasketaan kahdesta mittauspisteestä. Tai sovitetaan suora, jolla on vapaa vakiotermi, vaikka $I = 0$ antaa muutokseksi nollan.
- b-kohdassa grammat jäävät muuntamatta kilogrammoiksi tai senttimetrit metreiksi. Silloin $B$ on tuhat tai sata kertaa väärin.
- c-kohdassa unohdetaan Newtonin III laki, ja suunta päätellään suoraan vaa'an lukeman pienenemisestä. Vaa'an lukema kertoo magneettiin kohdistuvan voiman. Johtimeen kohdistuva voima on sen vastakkaissuuntainen vastavoima.
- d-kohdassa pituutta ei muuteta, vaikka voima kohdistuu vain kentässä olevaan osaan.

### Hyväksytään myös
- a-kohdassa kulmakerroin suhteiden $\dfrac{\Delta m_i}{I_i}$ keskiarvona: $0{,}91\,\text{g/A}$.
- d-kohdassa tulos $0{,}19\,\text{T}$, kun $k = 0{,}91\,\text{g/A}$ pyöristetään ensin ($0{,}194\,\text{T}$).

## fy9-magnetismi-valo-s14

### a)
**Annettu:** huipusta huippuun -arvo $u_\text{pp} = 34{,}0\,\text{V}$, jakso $T = 8{,}00\,\text{ms}$
**Kysytty:** taajuus $f$, huippuarvo $u_0$ ja tehollinen arvo $U$
**Periaate:** Taajuus on jaksonajan käänteisluku. Siniaalto on symmetrinen nollan suhteen, joten huippuarvo on puolet huipusta huippuun -arvosta. Sinimuotoisen jännitteen tehollinen arvo on huippuarvo jaettuna luvulla $\sqrt{2}$ (luku *Generaattori ja vaihtovirta*).
**Kaava:** $f = \dfrac{1}{T}$, $u_0 = \dfrac{u_\text{pp}}{2}$ ja $U = \dfrac{u_0}{\sqrt{2}}$
**Muunnokset:** $T = 8{,}00\,\text{ms} = 8{,}00 \cdot 10^{-3}\,\text{s}$.
**Sijoitus:** $$
\begin{aligned}
f &= \dfrac{1}{8{,}00 \cdot 10^{-3}\,\text{s}} \\
&= 125\,\text{Hz}
\end{aligned}
$$ sekä $$
\begin{aligned}
u_0 &= \dfrac{34{,}0\,\text{V}}{2} = 17{,}0\,\text{V}
\end{aligned}
$$ ja $$
\begin{aligned}
U &= \dfrac{17{,}0\,\text{V}}{\sqrt{2}} \\
&= 12{,}0\,\text{V}
\end{aligned}
$$
**Vastaus:** Taajuus on $125\,\text{Hz}$, huippuarvo $17{,}0\,\text{V}$ ja tehollinen arvo $12{,}0\,\text{V}$. Kaikissa tuloksissa on kolme merkitsevää numeroa, kuten luetuissa arvoissa $34{,}0\,\text{V}$ ja $8{,}00\,\text{ms}$.
**Järkevyys:** Taajuus on suurempi kuin verkon $50\,\text{Hz}$, koska jakso on lyhyempi kuin $20\,\text{ms}$. Taajuus on äänialueella. Tehollinen arvo on huippuarvoa pienempi, kuten pitääkin ($12{,}0 < 17{,}0$).

### b)
**Annettu:** $R = 12\,\Omega$, $U = 12{,}0\,\text{V}$, $u_0 = 17{,}0\,\text{V}$
**Kysytty:** keskiteho $P$ ja suurin hetkellinen teho $P_\text{max}$
**Periaate:** Vastuksessa teho on $\dfrac{u^2}{R}$. Keskiteho lasketaan tehollisella arvolla, koska se vastaa samaa lämmitystä kuin tasajännite $U$. Hetkellinen teho on suurimmillaan, kun jännite on huippuarvossaan.
**Kaava:** $P = \dfrac{U^2}{R}$ ja $P_\text{max} = \dfrac{u_0^2}{R}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
P &= \dfrac{(12{,}0\,\text{V})^2}{12\,\Omega} \\
&= 12\,\text{W}
\end{aligned}
$$ ja $$
\begin{aligned}
P_\text{max} &= \dfrac{(17{,}0\,\text{V})^2}{12\,\Omega} \\
&= 24\,\text{W}
\end{aligned}
$$
**Vastaus:** Keskiteho on $12\,\text{W}$ ja suurin hetkellinen teho on $24\,\text{W}$. Tuloksissa on kaksi merkitsevää numeroa, kuten resistanssissa.
**Järkevyys:** Suurin teho on kaksinkertainen keskitehoon verrattuna: $P_\text{max} = \dfrac{(\sqrt{2}\,U)^2}{R} = 2P$. Teho on verrannollinen jännitteen neliöön. Funktio $\sin^2$ vaihtelee nollan ja yhden välillä, joten sen keskiarvo on $\tfrac12$.

### c)
**Kysytty:** miksi tehollista arvoa ei lasketa keskiarvona, ja mitä se tarkoittaa
**Periaate:** Vastuksen teho riippuu jännitteen neliöstä (luku *Sähköteho ja vastuksen lämpeneminen*). Vaihtojännite on välillä positiivinen ja välillä negatiivinen (luku *Generaattori ja vaihtovirta*).
**Mallivastaus:** Sinimuotoisen jännitteen keskiarvo yhden jakson yli on nolla, koska positiivinen ja negatiivinen puoli kumoavat toisensa. Keskiarvo ei siis kerro mitään vastuksen lämpenemisestä. Vastus lämpenee silti koko ajan.

Teho riippuu jännitteen neliöstä, ja neliö on aina positiivinen riippumatta jännitteen suunnasta. Tehollinen arvo saadaan ottamalla jännitteen neliön keskiarvo ja siitä neliöjuuri. Siksi sinimuotoiselle jännitteelle $U = \dfrac{u_0}{\sqrt{2}}$.

Tehollinen arvo on sen tasajännitteen suuruus, joka antaisi samalle vastukselle saman keskitehon kuin vaihtojännite.

### d)
**Annettu:** tehollinen jännite $U = 230\,\text{V}$, taajuus $f = 50\,\text{Hz}$, aika $t = 2{,}0\,\text{ms}$ nollakohdasta (jännite nousussa)
**Kysytty:** huippuarvo $u_0$ ja hetkellinen jännite $u$ hetkellä $t$
**Periaate:** Sinimuotoisen jännitteen huippuarvo on $\sqrt{2}$-kertainen teholliseen arvoon verrattuna. Jännite on nousussa nollan kohdalla ajanhetkellä $t = 0$. Silloin hetkellinen arvo on $u = u_0 \sin(2\pi f t)$ (luku *Generaattori ja vaihtovirta*).
**Kaava:** $u_0 = \sqrt{2}\,U$ ja $u = u_0 \sin(2\pi f t)$
**Muunnokset:** $t = 2{,}0\,\text{ms} = 2{,}0 \cdot 10^{-3}\,\text{s}$. Kulma on $2\pi f t = 2\pi \cdot 50\,\text{Hz} \cdot 2{,}0 \cdot 10^{-3}\,\text{s} = 0{,}63\,\text{rad}$ eli $36^\circ$. Laskin asetetaan radiaaneille tai kulma muunnetaan asteiksi.
**Sijoitus:** $$
\begin{aligned}
u_0 &= \sqrt{2} \cdot 230\,\text{V} \\
&= 325\,\text{V}
\end{aligned}
$$ ja $$
\begin{aligned}
u &= 325\,\text{V} \cdot \sin(0{,}63\,\text{rad}) \\
&= 325\,\text{V} \cdot 0{,}59 \\
&= 191\,\text{V}
\end{aligned}
$$
**Vastaus:** Huippuarvo on $325\,\text{V}$ ja hetkellinen jännite on $191\,\text{V}$. Tuloksissa on kolme merkitsevää numeroa, kuten tehollisessa arvossa $230\,\text{V}$.
**Järkevyys:** Aika $2{,}0\,\text{ms}$ on kymmenesosa jaksosta ($20\,\text{ms}$). Siksi kulma on $36^\circ$ ja jännite on huippuarvon osassa $\sin 36^\circ = 0{,}59$. Jännite on huippuarvoa pienempi ($191\,\text{V} < 325\,\text{V}$). Se on vielä nousussa, koska kulma $36^\circ$ on pienempi kuin $90^\circ$.

### Yleisiä virheitä
- a-kohdassa huipusta huippuun -arvoa pidetään huippuarvona. Silloin tehollinen arvo on kaksi kertaa liian suuri ($24{,}0\,\text{V}$).
- b-kohdassa keskiteho lasketaan huippuarvolla tai suurin teho tehollisella arvolla. Keskiteho kuuluu laskea tehollisen arvon neliöllä.
- c-kohdassa sanotaan, että keskiarvo on nolla, ja päätellään tästä, ettei vastus lämpene. Teho riippuu kuitenkin jännitteen neliöstä.
- d-kohdassa laskin on asteissa, vaikka kulma on annettu radiaaneina, tai päinvastoin. Silloin saadaan $$
\begin{aligned}
u &= 325\,\text{V} \sin(0{,}63) \\
&= 3{,}6\,\text{V}
\end{aligned}
$$ tai muu väärä arvo.

### Hyväksytään myös
- d-kohdassa kulma asteina: $$
\begin{aligned}
&360^\circ \cdot 50\,\text{Hz} \cdot 0{,}0020\,\text{s} \\
&= 36^\circ
\end{aligned}
$$.

## fy9-magnetismi-valo-s15

### a)
**Annettu:** ensiökäämin kierrosluku $N_1 = 4600$, ensiöjännite $U_1 = 230\,\text{V}$, toisiojännite $U_2 = 5{,}0\,\text{V}$
**Kysytty:** toisiokäämin kierrosluku $N_2$
**Periaate:** Muuntajan molempien käämien läpi kulkee sama muuttuva vuo. Siksi jännitteet ovat suoraan verrannollisia kierroslukuihin (luku *Muuntaja ja sähköenergian siirto*).
**Kaava:** $\dfrac{U_2}{U_1} = \dfrac{N_2}{N_1}$, josta $N_2 = N_1\,\dfrac{U_2}{U_1}$
**Muunnokset:** Ei tarvita. Jännitteet ovat samassa yksikössä, ja yksikkö supistuu.
**Sijoitus:** $$
\begin{aligned}
N_2 &= 4600 \cdot \dfrac{5{,}0\,\text{V}}{230\,\text{V}} \\
&= 100
\end{aligned}
$$
**Vastaus:** Toisiokäämissä on noin $100$ kierrosta. Kierrosluku on kokonaisluku. Tulos on laskettu jännitteestä, jossa on kaksi merkitsevää numeroa.
**Järkevyys:** Ensiöjännite on $46$-kertainen toisiojännitteeseen verrattuna ($230/5{,}0 = 46$), joten ensiökäämissä on $46$ kertaa niin paljon kierroksia kuin toisiokäämissä: $4600/46 = 100$.

### b)
**Annettu:** $U_2 = 5{,}0\,\text{V}$, $I_2 = 2{,}0\,\text{A}$, $U_1 = 230\,\text{V}$, $I_1 = 0{,}052\,\text{A}$; jännite ja virta ovat samassa vaiheessa
**Kysytty:** muuntajan antoteho $P_\text{anto}$ ja hyötysuhde $\eta$
**Periaate:** Kun jännite ja virta ovat samassa vaiheessa, vaihtovirran keskiteho on tehollisten arvojen tulo (luku *Generaattori ja vaihtovirta*). Hyötysuhde on antotehon ja ottotehon osamäärä.
**Kaava:** $P = U I$ ja $\eta = \dfrac{P_\text{anto}}{P_\text{otto}}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
P_\text{anto} &= 5{,}0\,\text{V} \cdot 2{,}0\,\text{A} \\
&= 10\,\text{W}
\end{aligned}
$$ ja $$
\begin{aligned}
P_\text{otto} &= 230\,\text{V} \cdot 0{,}052\,\text{A} \\
&= 11{,}96\,\text{W}
\end{aligned}
$$ joten $$
\begin{aligned}
\eta &= \dfrac{10\,\text{W}}{11{,}96\,\text{W}} \\
&= 0{,}84
\end{aligned}
$$
**Vastaus:** Antoteho on $10\,\text{W}$ ja hyötysuhde on $\eta \approx 84\,\%$. Tuloksissa on kaksi merkitsevää numeroa, kuten virrassa $0{,}052\,\text{A}$.
**Järkevyys:** Hyötysuhde on alle $100\,\%$, kuten pitääkin. Noin $2{,}0\,\text{W}$ ottotehosta muuttuu laturin sisäenergiaksi, joka siirtyy lämpönä ympäristöön. Laturi on käytössä hieman lämmin, joten tulos sopii.

### c)
**Kysytty:** miksi muuntaja toimii vain vaihtovirralla ja mitä tasajännitteellä tapahtuisi
**Periaate:** Induktiojännite syntyy vain, kun vuo muuttuu (luku *Sähkömagneettinen induktio*). Muuntajan toiminta perustuu siihen, että ensiökäämin virran muutos synnyttää muuttuvan vuon (luku *Muuntaja ja sähköenergian siirto*).
**Mallivastaus:** Kun ensiökäämissä kulkee vaihtovirta, ytimessä oleva magneettivuo muuttuu jatkuvasti. Muuttuva vuo indusoi toisiokäämiin jännitteen. Tasavirralla vuo on vakio, joten toisiokäämiin ei indusoidu jännitettä.

Vaihtovirralla ensiökäämiin indusoituu myös oma vastajännite, joka rajoittaa virtaa. Tasajännitteellä vuo ei muutu eikä vastajännitettä ole. Virtaa rajoittaa silloin vain käämilangan pieni resistanssi. Virta kasvaisi suureksi, käämi kuumenisi ja sulake palaisi tai laite vaurioituisi.

Ydin tehdään ohuista, toisistaan eristetyistä rautalevyistä. Silloin ytimeen syntyvät pyörrevirrat ja niistä aiheutuvat häviöt pienenevät (luku *Lenzin laki ja pyörrevirrat*).

### d)
**Annettu:** $U_1 = 230\,\text{V}$, $I_1 = 0{,}052\,\text{A}$ (tehollisia arvoja), jännite ja virta samassa vaiheessa
**Kysytty:** huippuarvot $u_0$ ja $i_0$; keskitehon tarkistus
**Periaate:** Sinimuotoisen suureen huippuarvo on $\sqrt{2}$-kertainen tehollisen arvon verrattuna. Samassa vaiheessa hetkellinen teho on $p = u_0 i_0 \sin^2(\omega t)$. Funktion $\sin^2$ keskiarvo on $\tfrac12$, joten keskiteho on $\tfrac12 u_0 i_0$.
**Kaava:** $u_0 = \sqrt{2}\,U_1$, $i_0 = \sqrt{2}\,I_1$ ja $P = \tfrac12 u_0 i_0$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
u_0 &= \sqrt{2} \cdot 230\,\text{V} \\
&= 325\,\text{V}
\end{aligned}
$$ ja $$
\begin{aligned}
i_0 &= \sqrt{2} \cdot 0{,}052\,\text{A} \\
&= 0{,}074\,\text{A}
\end{aligned}
$$ ja $$
\begin{aligned}
P &= \tfrac12 \cdot 325\,\text{V} \cdot 0{,}074\,\text{A} \\
&= 12\,\text{W}
\end{aligned}
$$
**Vastaus:** Ensiöjännitteen huippuarvo on $325\,\text{V}$ ja virran huippuarvo on $0{,}074\,\text{A}$ ($74\,\text{mA}$). Huippuarvoista laskettu keskiteho on $12\,\text{W}$. Se on sama kuin ottoteho b-kohdassa. Tulos on laskettu virrasta, jossa on kaksi merkitsevää numeroa.
**Järkevyys:** $\tfrac12 u_0 i_0 = \tfrac12 \sqrt{2}\,U\,\sqrt{2}\,I = U I$, joten sama tulos on pakko saada. Yksikkö: $\text{V}\,\text{A} = \text{W}$.

### Yleisiä virheitä
- a-kohdassa kierrosluku lasketaan käänteisesti $N_2 = N_1 \cdot \dfrac{U_1}{U_2}$. Silloin tulos on $211\,600$.
- b-kohdassa hyötysuhteeksi lasketaan $\dfrac{I_1}{I_2}$ tai jännitteiden suhde. Hyötysuhde on kuitenkin tehojen suhde.
- c-kohdassa sanotaan vain, että muuntaja "tarvitsee vaihtovirtaa". Pitää kertoa, että tarvitaan vuon muutos ja sen aiheuttama induktio.
- d-kohdassa keskitehoksi lasketaan huippuarvojen tulo $u_0 i_0 = 24\,\text{W}$ ilman tekijää $\tfrac12$.

### Hyväksytään myös
- d-kohdassa huippuarvot kolmella merkitsevällä numerolla, jos tulos perustellaan ($i_0 = 0{,}0735\,\text{A}$).
- c-kohdassa muuntajan toiminnan selitys pelkästään Faradayn lain kautta, kun vuon muutos mainitaan.

## fy9-magnetismi-valo-s16

### a)
**Annettu:** matka $s = 1{,}00\,\text{m}$, $g = 9{,}81\,\text{m/s}^2$, muoviputken mitattu aika $0{,}45\,\text{s}$
**Kysytty:** vapaan pudotuksen aika $t$ ja vertailu muoviputkeen
**Periaate:** Jos magneettiin vaikuttaa vain painovoima, se putoaa vapaasti. Liike on tasaisesti kiihtyvää liikettä, ja lähtönopeus on nolla (luku *Kiihtyvyys ja tasaisesti kiihtyvä liike*).
**Kaava:** $s = \tfrac12 g t^2$, josta $t = \sqrt{\dfrac{2s}{g}}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
t &= \sqrt{\dfrac{2 \cdot 1{,}00\,\text{m}}{9{,}81\,\text{m/s}^2}} \\
&= 0{,}45\,\text{s}
\end{aligned}
$$
**Vastaus:** Vapaan pudotuksen aika on $0{,}45\,\text{s}$. Tuloksessa on kaksi merkitsevää numeroa, kuten mitatussa ajassa. Aika on sama kuin muoviputken mitattu aika, joten muoviputki ei vaikuta magneetin liikkeeseen. Kuparisessa putkessa aika $6{,}8\,\text{s}$ on yli viisitoistakertainen. Hidastus johtuu siis kuparista, joka johtaa sähköä.
**Järkevyys:** Yksikkö: $\sqrt{\text{m}/(\text{m/s}^2)} = \text{s}$. Metrin pudotus kestää alle sekunnin, kuten arkikokemuskin sanoo.

### b)
**Annettu:** $m = 12\,\text{g}$, $s = 1{,}00\,\text{m}$, $t = 6{,}8\,\text{s}$, nopeus lähes vakio
**Kysytty:** nopeus $v$ ja potentiaalienergian muuttumisteho $P$
**Periaate:** Vakionopeudella magneettiin kohdistuvien voimien summa on nolla (Newtonin I laki). Magneettinen vastusvoima on siis yhtä suuri kuin paino $m g$. Painovoiman teho on voima kertaa nopeus. Samalla teholla potentiaalienergia muuttuu putkessa sisäenergiaksi.
**Kaava:** $v = \dfrac{s}{t}$ ja $P = m g v$
**Muunnokset:** $m = 12\,\text{g} = 0{,}012\,\text{kg}$ ja $v$ pyöristetään vasta lopuksi.
**Sijoitus:** $$
\begin{aligned}
v &= \dfrac{1{,}00\,\text{m}}{6{,}8\,\text{s}} \\
&= 0{,}147\,\text{m/s}
\end{aligned}
$$ ja $$
\begin{aligned}
P &= 0{,}012\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\
&\;\cdot 0{,}147\,\text{m/s} \\
&= 0{,}0173\,\text{W} \\
&= 17\,\text{mW}
\end{aligned}
$$
**Vastaus:** Nopeus on $v \approx 0{,}15\,\text{m/s}$ ja teho on $P \approx 17\,\text{mW}$. Tuloksissa on kaksi merkitsevää numeroa, kuten massassa ja ajassa.
**Järkevyys:** Nopeus on noin $7\,\%$ vapaan pudotuksen keskinopeudesta ($2{,}2\,\text{m/s}$). Tämä vastaa aikojen suhdetta $0{,}45/6{,}8$. Teho on pieni, koska magneetti on kevyt ja liike on hidasta. Yksikkö: $\text{kg} \cdot \text{m/s}^2 \cdot \text{m/s} = \text{W}$.

### c)
**Kysytty:** miksi magneetti putoaa hitaasti kuparisessa putkessa ja mihin sen potentiaalienergia muuttuu
**Periaate:** Muuttuva magneettivuo indusoi johtavaan aineeseen jännitteen ja pyörrevirtoja (luku *Lenzin laki ja pyörrevirrat*). Pyörrevirta on virta, joka kiertää renkaana johtavassa kappaleessa. Lenzin lain mukaan induktiovirta vastustaa vuon muutosta.
**Mallivastaus:** Kun magneetti putoaa, putken kuparirenkaiden läpi kulkeva magneettivuo muuttuu. Magneetin alapuolella vuo kasvaa ja yläpuolella se pienenee. Vuon muutos indusoi kupariin jännitteen. Kupari on hyvä johde, joten renkaissa kulkee pyörrevirtoja.

Lenzin lain mukaan pyörrevirtojen oma magneettikenttä vastustaa vuon muutosta. Magneetin alapuolella kenttä työntää magneettia ylöspäin, ja yläpuolella se vetää magneettia ylöspäin. Voima vastustaa putoamista ja hidastaa magneettia. Mitä nopeammin magneetti liikkuu, sitä nopeammin vuo muuttuu. Silloin virta on suurempi ja vastusvoima on suurempi. Siksi magneetti saavuttaa vakionopeuden, jolla vastusvoima on yhtä suuri kuin paino.

Potentiaalienergia ei katoa. Kuparilla on resistanssia, joten pyörrevirtojen sähköenergia muuttuu sisäenergiaksi. Kupariputki lämpenee, ja sisäenergia siirtyy lämpönä ympäristöön.

### d)
**Kysytty:** putoamisaika rakoputkessa ja magneetin kääntämisen vaikutus
**Periaate:** Pyörrevirta tarvitsee suljetun reitin (luku *Lenzin laki ja pyörrevirrat*). Lenzin lain mukaan induktiovirta vastustaa vuon muutosta riippumatta kentän suunnasta.
**Mallivastaus:** Pitkittäinen rako estää virtaa kiertämästä koko putken ympäri. Pyörrevirrat eivät silti häviä. Magneetin yläpuolella virta kiertää yhteen suuntaan ja alapuolella toiseen suuntaan. Siksi virta pääsee sulkeutumaan raon reunoja pitkin. Vastusvoima pienenee vähän. Magneetti putoaa nopeammin kuin ehjässä putkessa, mutta selvästi hitaammin kuin vapaassa pudotuksessa.

Jos magneetti käännetään toisin päin, vuo muuttuu samalla nopeudella. Vain kentän suunta on toinen. Induktiovirran kiertosuunta vaihtuu. Lenzin lain mukaan virran kenttä vastustaa silti vuon muutosta, joten vastusvoima ja putoamisaika pysyvät samoina.

Ennusteen voi testata mittaamalla putoamisajan rakoputkessa ja vertaamalla sitä ehjän putken ja muoviputken aikoihin.

### Yleisiä virheitä
- a-kohdassa putoamisaika lasketaan kaavalla $t = \sqrt{s/g}$ tai $t = s/g$.
- b-kohdassa massa jää muuntamatta kilogrammoiksi. Silloin teho on tuhat kertaa liian suuri. Tai teho lasketaan potentiaalienergian muutoksena $mgh$ ilman ajalla jakamista.
- c-kohdassa sanotaan, että magneetti "vetäytyy kupariin" tai että kupari on magneettinen. Kupari ei ole magneettinen. Jännite indusoituu, kun vuo muuttuu.
- c-kohdassa energian sanotaan "katoavan" tai muuttuvan "lämmöksi". Oikein: energia muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
- d-kohdassa väitetään, että magneetin kääntäminen toisin päin kiihdyttäisi putoamista. Lenzin laki vastustaa muutosta kummassakin tapauksessa.

### Hyväksytään myös
- b-kohdassa teho energian kautta: $P = \dfrac{m g s}{t}$ antaa saman tuloksen $0{,}017\,\text{W}$.
