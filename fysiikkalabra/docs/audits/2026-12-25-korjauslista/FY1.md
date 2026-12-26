# FY1: korjauslista (FY1-01…12), ulkoisen arvion FY1-osa, LOPS-01, YO, KOE, QA-03…05

Haara `claude/korjauslista-fy1`, PR #2121 (luonnos). Työ 25.12.2026. Kielet: fi, en, selkosuomi.
**Katselmointien tila: ks. kohta Tarkistukset lopussa.** Opettaja ei ole vielä lukenut tekstimuutoksia.

## Korjauslistan kohdat

| Kohta | Tila | Mitä tehtiin |
|---|---|---|
| FY1-01 | korjattu | fy1-2 teoria ja kalvo B 1027:n sanamuodolla (se menee kohdan sanamuodon edelle) |
| FY1-02 | korjattu | fy1-3 teoria ja kalvo: systemaattinen virhe ei ole aina yhtä suuri |
| FY1-03 | jo kunnossa | teoria sanoo jo, että vaihteluvälin puolikas on yksinkertainen arvio eikä yleispätevä menetelmä |
| FY1-04 | korjattu | fy1-3: päällekkäisyystarkistus on karkea, ei tilastollinen testi |
| FY1-05 | korjattu | fy1-4 teoria, tiivistelmä ja kalvo: poikkeamien suuruus, pienin neliösumma |
| FY1-06 | korjattu | fy1-4: murtoviiva sallittu pelkkien havaintojen näyttämiseen |
| FY1-07 | jo kunnossa | FY4:n luku fy4-1 selittää jo merkintöjen s ja x eron; FY1:tä ei muutettu |
| FY1-08 | korjattu | fy1-5 teoria ja kalvo: ”ennustaa vuosiksi eteenpäin” |
| FY1-09 | korjattu | fy1-6 teoria ja kalvo: sama muoto, koko, ilma ja nopeus |
| FY1-10 | korjattu | fy1-1: yksi lause merkitsee ydinasian ja lisätiedon (työsuunnitelma vaatii heliosfäärin ja kohdetyypit, joten niitä ei poistettu) |
| FY1-11 | jo kunnossa | teoria ja tehtävä 7-18 käsittelevät aineen tunnistamisen epävarmuutta |
| FY1-12 | korjattu (pieni lisäys) | tehtävä ja arviointikriteerit olivat jo (fy1-8, Haastetehtävät fy1-s3); lisätty viittaus niiden välille |

## Muutokset

### suomi (94 muutosta)

| tiedosto | NYT | UUSI |
|---|---|---|
| fy1-1/exercises/exercises.json | "text": "Taulukossa on planeettojen keskimääräinen etäisyys $r$ Auringosta tähtitieteellisinä yksikköinä; yksi tähtitieteellinen yksikkö on $1\,\text{AU}$. | "text": "Taulukossa on planeettojen keskimääräinen etäisyys $r$ Auringosta astronomisina yksikköinä; yksi astronominen yksikkö on $1\,\text{AU}$. |
| fy1-1/exercises/exercises.json | Etsi oppilaan virhe ja laske mallin oikea ennuste etäisyydelle $d$ tähtitieteellisinä yksikköinä. | Etsi oppilaan virhe ja laske mallin oikea ennuste etäisyydelle $d$ astronomisina yksikköinä. |
| fy1-1/exercises/solutions.md | Tähtitieteelliset yksiköt supistuvat suhteesta pois. | Astronomiset yksiköt supistuvat suhteesta pois. |
| fy1-1/exercises/solutions.md | Oppilas kertoi nopeuden $\text{km/s}$ vuosilla eikä sekunneilla, joten tulos ei ollut matka, ja lisäksi hän laski yhteen kilometrejä ja tähtitieteellisiä yksiköitä. | Oppilas kertoi nopeuden $\text{km/s}$ vuosilla eikä sekunneilla, joten tulos ei ollut matka, ja lisäksi hän laski yhteen kilometrejä ja astronomisia yksiköitä. |
| fy1-1/inquiry.json | "L": "näkymän leveyden suuruusluokka", | "L": "näkymän leveyden eksponentti", |
| fy1-1/inquiry.json | …,}27\cdot10^{4}\,\text{km} \end{aligned}$$, ja tulos täsmää. Ympärysmitta $4{,}0\cdot10^{4}\,\text{km}$ on suuruusluokkaa $10^{4}\,\text{km}$, mikä vastaa maapallon kokoa.", | …,}27\cdot10^{4}\,\text{km} \end{aligned}$$, ja tulos täsmää.", |
| fy1-1/lesson.md | — | Ydinasia tässä osassa on kokoluokkien ja rakenteiden järjestys; heliosfäärin, Oortin pilven ja eri kohdetyyppien yksityiskohdat ovat lisätietoa. |
| fy1-2/exercises/exercises.json | …logram\" target=\"_blank\" rel=\"noopener\">BIPM – Kilogrammen historia (History of the SI: kilogram) | …logram\" target=\"_blank\" rel=\"noopener\">BIPM – Kilogramman historia (History of the SI: kilogram) |
| fy1-2/exercises/solutions.md | **Sijoitus:** $N = \dfrac{1{,}295\cdot10^{6}\,\text{px}}{1920\,\text{px}} = 674{,}4$ | **Sijoitus:** $N = \dfrac{1{,}2949\cdot10^{6}\,\text{px}}{1920\,\text{px}} = 674{,}4$ |
| fy1-2/exercises/solutions.md | **Tarkempi lasku.** $t = \tfrac{1}{f} = 3{,}125\cdot10^{-10} | **Tarkempi lasku.** Suuruusluokan raja on noin 3 (luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). $t = \tfrac{1}{f} = 3{,}125\cdot10^{-10} |
| fy1-2/inquiry.json | "$s = 15{,}341\,\text{km/s}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}842\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}842\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdot10^{8}\,\text{km} \end{aligned}$$." | "$s = 15{,}341\,\text{km/s}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}8416\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}8416\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdot10^{8}\,\text{km} \end{aligned}$$." |
| fy1-2/inquiry.json | …ext{km}}{\text{s}}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}842\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}842\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdo | …ext{km}}{\text{s}}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}8416\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}8416\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdo |
| fy1-2/inquiry.json | "$s = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}790\cdot10^{7}\,\text{km}$ ja $t = \dfrac{5{,}790\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}}$; muuta lopuksi minuuteiksi." | "$s = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}7895\cdot10^{7}\,\text{km}$ ja $t = \dfrac{5{,}7895\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}}$; muuta lopuksi minuuteiksi." |
| fy1-2/inquiry.json | **Muunnokset:** $s = 0{,}387\,\text{AU} = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}790\cdot10^{7}\,\text{km}$. | **Muunnokset:** $s = 0{,}387\,\text{AU} = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}7895\cdot10^{7}\,\text{km}$. |
| fy1-2/inquiry.json | **Sijoitus:** $t = \dfrac{5{,}790\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}} = 193{,}1\,\text{s}$. Minuutteja on $193{,}1\,\text{s} : 60\,\text{s} = 3{,}219$, joten $t = 3{,}219\,\text{min}$ | **Sijoitus:** $t = \dfrac{5{,}7895\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}} = 193{,}11\,\text{s}$. Minuutteja on $193{,}11\,\text{s} : 60\,\text{s} = 3{,}219$, joten $t = 3{,}219\,\text{min}$ |
| fy1-2/kalvot.json | …a monta merkitsevää numeroa siinä on?", "f": false}, {"p": "Sitä ei näe: loppunollat voivat olla merkitseviä tai pelkkiä **paikanvaraajia**."}, {"p": "Kirjoita tarkkuus näkyviin k | …a monta merkitsevää numeroa siinä on?", "f": false}, {"p": "Yleensä kokonaisluvun loppunollat eivät ole merkitseviä, mutta asiayhteys voi tehdä niistä merkitseviä."}, {"p": "Kirjoita tarkkuus näkyviin k |
| fy1-2/lesson.md | Kaikki muut suureet johdetaan niistä: nopeus on pituus jaettuna ajalla, joten sen yksikkö on $\text{m/s}$, ja pinta-alan yksikkö on $\text{m}^2$. | Kaikki muut suureet, **johdannaissuureet**, johdetaan niistä, ja niiden yksikkö on **johdannaisyksikkö**: nopeus on pituus jaettuna ajalla, joten sen yksikkö on $\text{m/s}$, ja pinta-alan yksikkö on $\text{m}^2$. |
| fy1-2/lesson.md | Siksi yksikön eteen liitetään **etuliite**, joka on kymmenpotenssin lyhenne: $1\,\text{km} = 10^{3}\,\text{m}$ ja $1\,\text{mm} = 10^{-3}\,\text{m}$. | Siksi yksikön eteen liitetään **etuliite**, joka on kymmenpotenssin lyhenne. Näin syntyy **kerrannaisyksikkö**: $1\,\text{km} = 10^{3}\,\text{m}$ ja $1\,\text{mm} = 10^{-3}\,\text{m}$. |
| fy1-2/lesson.md | Pelkässä kokonaisluvussa loppunollat voivat olla merkitseviä tai pelkkiä paikanvaraajia: luvusta $384\,400\,\text{km}$ ei näe, onko tarkkuus sata, kymmenen vai yksi kilometri. Kirjoita siksi tarkkuus näkyviin kymmenpotenssimuodossa, esimerkiksi $3{,}844\cdot10^{5}\,\text{km}$ (neljä merkitsevää numeroa). Tämän kirjan tehtävissä mitatun tai nimellisarvon loppunollat luetaan merkitseviksi, ellei tehtävä toisin sano: luvussa $230\,\text{V}$ on kolme merkitsevää numeroa. Tehtävän asettama aikaväli tai lukumäärä, kuten $10\,\text{min}$, on sen sijaan tarkka eikä rajoita tuloksen merkitseviä numeroita. | Kokonaisluvun loppunollat eivät yleensä ole merkitseviä: teho $1500\,\text{W}$ luetaan tavallisesti kahden merkitsevän numeron arvoksi. Asiayhteys voi kuitenkin tehdä niistä merkitseviä: mittarin lukemassa $230\,\text{V}$ on kolme merkitsevää numeroa. Sen voi päätellä tilanteesta. Tehtävän asettama aikaväli tai lukumäärä, kuten $10\,\text{min}$, on tarkka eikä rajoita tuloksen merkitseviä numeroita. Jos tarkkuuden pitää näkyä itse luvusta, kirjoita se kymmenpotenssimuodossa, esimerkiksi $3{,}844\cdot10^{5}\,\text{km}$ (neljä merkitsevää numeroa). |
| fy1-3/exercises/exercises.json | Kirjoita vastauskenttään vain keskiarvo sekunteina.", | Kirjoita vastauskenttään vain yhden kierroksen ajan keskiarvo sekunteina.", |
| fy1-3/exercises/solutions.md | Lisäksi $\Delta V_\text{A} = \dfrac{51{,}1\,\text{ml} - 50{,}8\,\text{ml}}{2} = 0{,}15\,\text{ml}$ ja $\Delta V_\text{B} = \dfrac{50{,}5\,\text{ml} - 49{,}4\,\text{ml}}{2} = 0{,}55\,\text{ml}$; $\bar{V}_\text{B} = 50{,}02\,\text{ml}$. | Lisäksi $\Delta V_\text{A} = \dfrac{51{,}1\,\text{ml} - 50{,}8\,\text{ml}}{2} = 0{,}15\,\text{ml}$ ja $\Delta V_\text{B} = \dfrac{50{,}5\,\text{ml} - 49{,}4\,\text{ml}}{2} = 0{,}55\,\text{ml} \approx 0{,}6\,\text{ml}$; $\bar{V}_\text{B} = 50{,}02\,\text{ml}$. |
| fy1-3/exercises/solutions.md | Taulukon arvo on MAFY-taulukosta (veden tiheys eri lämpötiloissa); vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | Taulukon arvo on MAFY-taulukosta (veden tiheys eri lämpötiloissa). |
| fy1-3/inquiry.json | Systemaattinen virhe huomattiin siis vertaamalla tunnettuun vertailuarvoon, ja se korjataan vähentämällä virhe lukemista." | Systemaattinen virhe huomattiin siis vertaamalla tunnettuun vertailuarvoon, ja se korjataan vähentämällä virhe lukemista, kun virhe on kaikilla lukemilla sama." |
| fy1-3/kalvot.json | Keskiarvossa sen vaikutus vaimenee.", "f": false}, {"p": "**Systemaattinen virhe** on joka kerta suunnaltaan ja suuruudeltaan lähes sama. | Keskiarvossa sen vaikutus vaimenee.", "f": false}, {"p": "**Systemaattinen virhe** vääristää jokaista mittausta samaan suuntaan. |
| fy1-3/lesson.md | **Systemaattinen virhe** on joka mittauksessa suunnaltaan ja suuruudeltaan lähes sama. Se syntyy esimerkiksi väärästä nollakohda | **Systemaattinen virhe** vääristää jokaista mittausta samaan suuntaan. Usein se on kaikilla lukemilla yhtä suuri, mutta ei aina: venynyt mittanauha näyttää jokaisen pituuden samassa suhteessa liian lyhyeksi, joten virhe kasvaa pituuden mukana. Systemaattinen virhe syntyy esimerkiksi väärästä nollakohda |
| fy1-3/lesson.md | Virhearvio on karkea arvio, ei ehdoton raja: yksittäinen tulos voi joskus jäädä sen ulkopuolelle. | Virhearvio on karkea arvio, ei ehdoton raja: yksittäinen tulos jää usein juuri sen ulkopuolelle. |
| fy1-3/lesson.md | Keskiarvon epävarmuus on yleensä sitä pienempi, ja sitä pienempi, mitä enemmän mittauksia on, joten keskiarvolle $\Delta x$ on varovainen arvio. | Keskiarvon epävarmuus on yleensä tätä hajontaa pienempi, ja se pienenee, kun mittauksia on enemmän. Siksi $\Delta x$ on keskiarvolle varovainen arvio. |
| fy1-3/lesson.md | Jos välit eivät mene päällekkäin, ero on suurempi kuin epävarmuusarviot selittävät. | Jos välit eivät mene päällekkäin, ero näyttää suuremmalta kuin epävarmuusarviot selittävät. Tämä on yksinkertainen tarkistus eikä tilastollinen testi, joten se antaa vihjeen erosta mutta ei todista sitä. |
| fy1-3/lesson.md | — | Jos virhearviota ei lasketa, keskiarvo ilmoitetaan mittaustulosten tarkkuudella. |
| fy1-3/lesson.md | Korjattu tulos saadaan vähentämällä virhe lukemasta: | Kun virhe on kaikilla lukemilla sama, esimerkiksi väärän nollakohdan takia, korjattu tulos saadaan vähentämällä virhe lukemasta: |
| fy1-3/lesson.md | Se huomataan vertailuarvolla ja korjataan: $x = x_\text{lukema} - \Delta x_\text{sys}$. | Se huomataan vertailuarvolla ja korjataan; jos virhe on kaikilla lukemilla sama, $x = x_\text{lukema} - \Delta x_\text{sys}$. |
| fy1-3/lesson.md | — | Tarkistus on karkea, ei tilastollinen testi. |
| fy1-4/exercises/exercises.json | Ratkaise yhtälö s = 0 ajan suhteen ja tarkista yksikkö."} | Ratkaise yhtälö $s = 0$ ajan suhteen ja tarkista yksikkö."} |
| fy1-4/exercises/solutions.md | **Vastaus:** $2{,}0$ kertaa, kaksi merkitsevää numeroa, koska lämpötilat on mitattu kahden numeron tarkkuudella. | **Vastaus:** noin $2$ kertaa (laskimella $2{,}0$). Viimeisen välin lämpötilaero $51\,{}^\circ\text{C} - 60\,{}^\circ\text{C} = -9\,{}^\circ\text{C}$ on vain yhden merkitsevän numeron tarkkuudella. |
| fy1-4/inquiry.json | "Totesin, että suora ei kulje jokaisen pisteen kautta mutta sovitus on silti hyvä, koska pisteitä on suunnilleen yhtä monta suoran ylä- ja alapuolella pienimmällä $d$:n arvolla.", | "Totesin, että suora ei kulje jokaisen pisteen kautta mutta sovitus on silti hyvä, koska pienimmällä $d$:n arvolla poikkeamat ovat pieniä ja ylä- ja alapuolen poikkeamat suunnilleen kumoavat toisensa.", |
| fy1-4/kalvot.json | …tta**, erityisesti satunnaisvirhettä.", "f": false}, {"p": "Pisteitä **ei yhdistetä** murtoviivaksi: viiva seuraisi myös virheitä."}, {"p": "Sovitetaan **yksi suora** pisteiden joukon keskeltä."}, {"p": "Pisteitä on molemmin puolin suunnilleen **yhtä monta**."}, {"p": "Suoran **ei tarvitse** kulke | …tta**, erityisesti satunnaisvirhettä.", "f": false}, {"p": "Kun mallia sovitetaan, pisteitä **ei yhdistetä** murtoviivaksi: viiva seuraisi myös virheitä."}, {"p": "Sovitetaan **yksi suora** pisteiden joukon keskeltä."}, {"p": "Poikkeamat ylös ja alas **tasaavat toisensa**: myös poikkeaman **suuruus** ratkaisee."}, {"p": "Suoran **ei tarvitse** kulke |
| fy1-4/lesson.md | Pisteitä ei siksi yhdistetä murtoviivaksi, sillä viiva seuraisi myös virheitä. | Kun pisteisiin sovitetaan fysikaalista mallia, niitä ei siksi yhdistetä murtoviivaksi, sillä viiva seuraisi myös virheitä. |
| fy1-4/lesson.md | — | Pelkkien havaintojen näyttämisessä pisteet voidaan kuitenkin yhdistää, esimerkiksi lämpötilan muuttumisessa tunnista toiseen. Silloin väliltä voi arvioida arvon pala kerrallaan, mutta murtoviiva ei ole malli eikä kerro, miksi suure muuttuu. |
| fy1-4/lesson.md | Pisteitä on suoran molemmin puolin suunnilleen yhtä monta, ja ylä- ja alapuolen poikkeamat suunnilleen kumoavat toisensa. | Pelkkä pisteiden määrä suoran kummallakin puolella ei riitä: myös poikkeamien suuruudella on väliä. Ohjelma valitsee suoran niin, että pisteiden pystysuorien poikkeamien neliöiden summa on mahdollisimman pieni (pienimmän neliösumman menetelmä), joten suuri poikkeama painaa paljon enemmän kuin pieni. |
| fy1-4/lesson.md | Moni yhdistää mittauspisteet toisiinsa viivalla tai pakottaa suoran kulkemaan jonkin mittauspisteen kautta, vaikka siinäkin pisteessä on mittausepävarmuutta. | Moni yhdistää mittauspisteet toisiinsa viivalla, kun pitäisi sovittaa malli, tai pakottaa suoran kulkemaan jonkin mittauspisteen kautta, vaikka siinäkin pisteessä on mittausepävarmuutta. |
| fy1-4/lesson.md | Mittauspisteitä ei yhdistetä toisiinsa. - Mittauspisteisiin sovitetaan suora, joka kulkee pisteiden joukon keskeltä: pisteitä on sen molemmin puolin suunnilleen yhtä monta. | Kun mallia sovitetaan, mittauspisteitä ei yhdistetä toisiinsa. - Mittauspisteisiin sovitetaan suora, joka kulkee pisteiden joukon keskeltä: poikkeamat sen ylä- ja alapuolella tasaavat toisensa, eivätkä suuret poikkeamat jää huomiotta. |
| fy1-5/exercises/exercises.json | Ratkaise aika yhtälöstä s = vt."} | Ratkaise aika yhtälöstä $s = vt$."} |
| fy1-5/exercises/exercises.json | {"value": 756, "feedback": "Kerroit keskenään km/h ja sekunnit. Muunna nopeus ensin yksikköön m/s."} | {"value": 756, "feedback": "Kerroit keskenään $\text{km/h}$ ja sekunnit. Muunna nopeus ensin yksikköön $\text{m/s}$."} |
| fy1-5/exercises/exercises.json | Toinen lähtee ovelta $40\,\text{s}$ myöhemmin pyörällä ja ajaa tasaisesti nopeudella $4{,}5\,\text{m/s}$. Kuinka kaukana ovelta pyöräilijä saavuttaa kävelijän?", | Toinen lähtee ovelta $40\,\text{s}$ myöhemmin juosten ja juoksee tasaisesti nopeudella $4{,}5\,\text{m/s}$. Kuinka kaukana ovelta juoksija saavuttaa kävelijän?", |
| fy1-5/exercises/exercises.json | {"value": 60, "feedback": "Tämä on kävelijän etumatka, kun pyöräilijä lähtee. | {"value": 60, "feedback": "Tämä on kävelijän etumatka, kun juoksija lähtee. |
| fy1-5/exercises/exercises.json | {"value": 180, "feedback": "Kerroit pyöräilijän nopeuden kävelijän etumatka-ajalla. | {"value": 180, "feedback": "Kerroit juoksijan nopeuden kävelijän etumatka-ajalla. |
| fy1-5/exercises/solutions.md | **Annettu:** kävelijän nopeus $v_1 = 1{,}5\,\text{m/s}$, pyöräilijän nopeus $v_2 = 4{,}5\,\text{m/s}$, pyöräilijän viive $t_0 = 40\,\text{s}$; molemmat lähtevät ovelta, joten $s_0 = 0$ **Kysytty:** etäisyys ovelta $s$ siinä kohdassa, jossa pyöräilijä saavuttaa kävelijän | **Annettu:** kävelijän nopeus $v_1 = 1{,}5\,\text{m/s}$, juoksijan nopeus $v_2 = 4{,}5\,\text{m/s}$, juoksijan viive $t_0 = 40\,\text{s}$; molemmat lähtevät ovelta, joten $s_0 = 0$ **Kysytty:** etäisyys ovelta $s$ siinä kohdassa, jossa juoksija saavuttaa kävelijän |
| fy1-5/exercises/solutions.md | Aika $t$ mitataan kävelijän lähdöstä, joten pyöräilijä on liikkunut ajan $t - t_0$. | Aika $t$ mitataan kävelijän lähdöstä, joten juoksija on liikkunut ajan $t - t_0$. |
| fy1-5/exercises/solutions.md | **Järkevyys:** Pyöräilijä ajaa $60\,\text{s} - 40\,\text{s} = 20\,\text{s}$, ja $4{,}5\,\text{m/s} \cdot 20\,\text{s} = 90\,\text{m}$, sama tulos. Toinen tarkistus: kävelijän etumatka $40\,\text{s}$ jälkeen on $1{,}5 \cdot 40 = 60\,\text{m}$, ja pyöräilijä kuroo sen umpeen nopeuserolla $3{,}0\,\ | **Järkevyys:** Juoksija juoksee $60\,\text{s} - 40\,\text{s} = 20\,\text{s}$, ja $4{,}5\,\text{m/s} \cdot 20\,\text{s} = 90\,\text{m}$, sama tulos. Toinen tarkistus: kävelijän etumatka $40\,\text{s}$ jälkeen on $1{,}5 \cdot 40 = 60\,\text{m}$, ja juoksija kuroo sen umpeen nopeuserolla $3{,}0\,\ |
| fy1-5/exercises/solutions.md | **Vastaus:** $1{,}3\,\text{m/s}$, kaksi merkitsevää numeroa kuten tiedoissa. | **Vastaus:** $1{,}3\,\text{m/s}$, kaksi merkitsevää numeroa, koska aikavälin päätepiste $35\,\text{s}$ on annettu kahdella numerolla. |
| fy1-5/exercises/solutions.md | **Muunnos.** $1\,\text{h} = 3600\,\text{s}$, joten $36\,\text{h} = 36 \cdot 3600\,\text{s}$. | **Muunnos.** $1\,\text{h} = 3600\,\text{s}$. |
| fy1-5/exercises/solutions.md | Kerroin 1,3 on alle 3, joten suuruusluokka on $10^{5}\,\text{s}$. | Kerroin 1,3 on alle 3, joten suuruusluokka on $10^{5}\,\text{s}$ (rajan 3 perustelu luvussa *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). |
| fy1-5/inquiry.json | Tähtitieteellinen yksikkö AU on suunnilleen Maan ja Auringon etäisyys. | Astronominen yksikkö AU on suunnilleen Maan ja Auringon etäisyys. |
| fy1-5/inquiry.json | "text": "Kuljettu matka $\Delta s = s - s_0$ on suoraan verrannollinen aikaan $t$.", | "text": "Paikan muutos $\Delta s = s - s_0$ on suoraan verrannollinen aikaan $t$.", |
| fy1-5/inquiry.json | Paikasta $s$ vähennetään alkupaikka $s_0$, ja jäljelle jäävä matka on verrannollinen aikaan." | Paikasta $s$ vähennetään alkupaikka $s_0$, ja jäljelle jäävä paikan muutos on verrannollinen aikaan." |
| fy1-5/kalvot.json | …ässä Auringosta.", "f": false}, {"p": "Silti sen paikan voi laskea etukäteen mille tahansa päivälle.", "f": false}, {"p": "Mitä laskua vart | …ässä Auringosta.", "f": false}, {"p": "Silti sen paikan voi ennustaa vuosiksi eteenpäin.", "f": false}, {"p": "Mitä laskua vart |
| fy1-5/lesson.md | > **Miksi** Voyager 2 -luotaimen paikan voi laskea etukäteen mille tahansa päivälle, vaikka se on yli 20 miljardin kilometrin päässä Auringosta? | > **Miksi** Voyager 2 -luotaimen paikan voi ennustaa vuosiksi eteenpäin, vaikka se on yli 20 miljardin kilometrin päässä Auringosta? |
| fy1-5/lesson.md | Kun tasainen liike alkaa nollakohdasta, paikka $s$ on sama kuin kuljettu matka, ja se on suoraan verrannollinen aikaan $t$: kaksinkertainen aika antaa kaksinkertaisen matkan, ja suhde $s : t$ on nopeus $v$. | Kun tasainen liike alkaa nollakohdasta ja suuntautuu positiiviseen suuntaan, paikka $s$ on sama kuin kuljettu matka, ja se on suoraan verrannollinen aikaan $t$: kaksinkertainen aika antaa kaksinkertaisen matkan, ja suhde $s : t$ on nopeus $v$. |
| fy1-5/lesson.md | Aurinkokunnan mittakaavan etäisyyksiä ilmoitetaan usein tähtitieteellisinä yksikköinä: $1\,\text{AU} = 149\,597\,870{,}7\,\text{km}$ on suunnilleen Maan ja Auringon keskietäisyys. | Aurinkokunnan mittakaavan etäisyyksiä ilmoitetaan usein astronomisina yksikköinä: $1\,\text{AU} = 149\,597\,870{,}7\,\text{km}$ on suunnilleen Maan ja Auringon keskietäisyys. |
| fy1-5/lesson.md | Alkupaikka on tähtitieteellisinä yksikköinä ja aika vuorokausina, joten nopeuskin tarvitaan yksikössä AU/vrk. | Alkupaikka on astronomisina yksikköinä ja aika vuorokausina, joten nopeuskin tarvitaan yksikössä AU/vrk. |
| fy1-5/lesson.md | Sitten kilometrit tähtitieteellisiksi yksiköiksi, $1\,\text{AU} = 149\,597\,870{,}7\,\text{km}$: $v = \dfrac{1\,325\,462\,\text{km/vrk}}{149\,597\,870{,}7\,\text{km/AU}} = 0{,}0088602\,\tfrac{\text{AU}}{\text{vrk}}$. | Sitten kilometrit astronomisiksi yksiköiksi, $1\,\text{AU} = 149\,597\,870{,}7\,\text{km}$: $v = \dfrac{1\,325\,462\,\text{km/vrk}}{149\,597\,870{,}7\,\text{km/AU}} = 0{,}0088602\,\tfrac{\text{AU}}{\text{vrk}}$. |
| fy1-6/exercises/exercises.json | Ratkaise aika yhtälöstä v = gt."}, | Ratkaise aika yhtälöstä $v = gt$."}, |
| fy1-6/exercises/solutions.md | **Sijoitus:** Osamäärät: $\dfrac{4{,}9}{0{,}65} = 7{,}5$, $\dfrac{14{,}7}{1{,}65} = 8{,}9$ ja $\dfrac{24{,}5}{2{,}65} = 9{,}2$ (yksikkö $\text{m/s}^2$), ne lähestyvät arvoa $9{,}8$ kellon lukeman kasvaessa. | **Sijoitus:** Osamäärät: $\tfrac{4{,}9}{0{,}65} = 7{,}5$, $\tfrac{14{,}7}{1{,}65} = 8{,}9$ ja $\tfrac{24{,}5}{2{,}65} = 9{,}2$ (yksikkö $\text{m/s}^2$), ne lähestyvät arvoa $9{,}8$ kellon lukeman kasvaessa. |
| fy1-6/exercises/solutions.md | **Vastaus:** $t_0 = 0{,}15\,\text{s}$, kaksi merkitsevää numeroa kuten kellon lukemissa. | **Vastaus:** $t_0 = 0{,}15\,\text{s}$, kaksi desimaalia kuten kellon lukemissa: erotuksessa ratkaisee desimaalien määrä. |
| fy1-6/exercises/solutions.md | Kerroin 1,96 on alle 3, joten suuruusluokka on $10^{1}\,\text{m/s}$. | Kerroin 1,96 on alle 3 (raja perustellaan luvussa *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*), joten suuruusluokka on $10^{1}\,\text{m/s}$. |
| fy1-6/inquiry.json | "Sanon, että ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on samankokoisista kappaleista, kun nopeus on sama, ja että höyhenellä on suuri pinta ja pieni massa, joten se putoaa ilmassa hitaammin.", | "Sanon, että ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on samanmuotoisista ja samankokoisista kappaleista, kun nopeus on sama, ja että höyhenellä on suuri pinta ja pieni massa, joten se putoaa ilmassa hitaammin.", |
| fy1-6/kalvot.json | …vasara?", "f": false}, {"p": "**Ilmanvastus** hidastaa samankokoisista kappaleista kevyttä enemmän k | …vasara?", "f": false}, {"p": "**Ilmanvastus** hidastaa samanmuotoisista ja samankokoisista kappaleista kevyttä enemmän k |
| fy1-6/lesson.md | Ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi kappaleen massa on, kun koko ja nopeus ovat samat: samankokoisista palloista kevyempi jää ilmassa jälkeen. | Kun kaksi muodoltaan ja kooltaan samanlaista kappaletta liikkuu samassa ilmassa samalla nopeudella, niihin kohdistuu yhtä suuri ilmanvastus. Se hidastaa putoamista sitä enemmän, mitä pienempi massa on: samankokoisista palloista kevyempi jää ilmassa jälkeen. |
| fy1-6/lesson.md | Ilmanvastus hidastaa samankokoisista kappaleista kevyttä enemmän kuin raskasta, kun nopeus on sama. | Kun muoto, koko ja nopeus ilman suhteen ovat samat, ilmanvastus hidastaa kevyttä enemmän kuin raskasta. |
| fy1-6/lesson.md | Arkikokemus näyttää toista, koska ilmanvastus hidastaa samankokoisista kappaleista kevyttä enemmän kuin raskasta, ja höyhenellä on suuri pinta ja pieni massa. | Arkikokemus näyttää toista, koska ilmanvastus hidastaa samanmuotoisista ja samankokoisista kappaleista kevyttä enemmän kuin raskasta samalla nopeudella, ja höyhenellä on suuri pinta ja pieni massa. |
| fy1-6/lesson.md | - Ilmassa ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on samankokoisilla kappaleilla ja samalla nopeudella, joten kaava $v = g\,t$ pätee vain, kun ilmanvastus voidaan jättää huomiotta. | - Ilmassa ilmanvastus hidastaa samanmuotoisia ja samankokoisia kappaleita samalla nopeudella sitä enemmän, mitä pienempi massa on, joten kaava $v = g\,t$ pätee vain, kun ilmanvastus voidaan jättää huomiotta. |
| fy1-7/exercises/solutions.md | **Kuvaajan lukeminen:** Asteikon numerot ovat $20\,\text{ml}$ välein, pitkät viivat $10\,\text{ml}$ välein ja pienet viivat $2\,\text{ml}$ välein. | **Kuvan lukeminen:** Asteikon numerot ovat $20\,\text{ml}$ välein, pitkät viivat $10\,\text{ml}$ välein ja pienet viivat $2\,\text{ml}$ välein. |
| fy1-7/exercises/solutions.md | Vastaukseksi hyväksytään arvo, joka poikkeaa oikeasta enintään $3\,\%$. | — |
| fy1-7/exercises/solutions.md | …3\,\tfrac{\text{kg}}{\text{m}^3}$, kaksi merkitsevää numeroa, koska lukemien erotus on noin $(10 \pm 2)\,\text{ml}$. | …3\,\tfrac{\text{kg}}{\text{m}^3}$, kaksi merkitsevää numeroa numerosäännön mukaan, kun lukemat otetaan tarkalleen viivoilta. Todellinen epävarmuus on suurempi: yhden pienen viivan ($2\,\text{ml}$) lukuvirhe muuttaisi tilavuutta $20\,\%$, joten tulokseen voi luottaa vain yhden merkitsevän numeron tarkkuudella: tiheys on noin $9\cdot10^3\,\tfrac{\text{kg}}{\text{m}^3}$. |
| fy1-7/exercises/solutions.md | Virhe on $\dfrac{9{,}42 - 11{,}3}{11{,}3} \cdot 100\,\% = -16{,}7\,\%$. | Virhe on $\dfrac{9{,}417 - 11{,}3}{11{,}3} \cdot 100\,\% = -16{,}7\,\%$. |
| fy1-7/inquiry.json | **Vastaus:** $4{,}00\,\text{kg}$, kolme merkitsevää numeroa kuten särmässä $20{,}0\,\text{cm}$. | **Vastaus:** $4{,}0\,\text{kg}$, kaksi merkitsevää numeroa: männyn tiheys $500\,\text{kg/m}^3$ on tyypillinen arvo, joka tunnetaan enintään kahden numeron tarkkuudella (taulukossa $0{,}50\,\text{g/cm}^3$). |
| fy1-8/exercises/solutions.md | **Vastaus:** $0{,}2\,\text{cm}$, yksi merkitsevä numero, koska epävarmuus ilmoitetaan yhdellä numerolla. | **Vastaus:** $0{,}2\,\text{cm}$, yksi merkitsevä numero, koska epävarmuus ilmoitetaan yhdellä numerolla (kahdella, jos ensimmäinen numero on 1). |
| fy1-8/exercises/solutions.md | Vastauskenttä hyväksyy kummankin. | — |
| fy1-8/exercises/solutions.md | Lisäksi akselilta puuttuivat suureet ja yksiköt, joten lukemalle $3{,}3$ ei voi antaa merkitystä. | Lisäksi akselilta puuttuivat suureet ja yksiköt, joten lukemasta $3{,}3$ ei näe, mitä se kuvaa, ennen kuin akselit on nimetty. |
| fy1-8/exercises/solutions.md | — | Erotuksessa on vain yksi merkitsevä numero, joten suhde on karkea. |
| fy1-8/exercises/solutions.md | **Sijoitus:** $t_\text{min} = \dfrac{0{,}2\,\text{s}}{0{,}05} = 4{,}0\,\text{s}$ ja $s = 343{,}4\,\tfrac{\text{m}}{\text{s}} \cdot 4{,}0\,\text{s} = 1373{,}6\,\text{m} = 1{,}3736\,\text{km}$ | **Sijoitus:** $t_\text{min} = \dfrac{0{,}2\,\text{s}}{0{,}05} = 4\,\text{s}$ ja $s = 343{,}4\,\tfrac{\text{m}}{\text{s}} \cdot 4\,\text{s} = 1373{,}6\,\text{m} = 1{,}3736\,\text{km}$ |
| fy1-8/exercises/solutions.md | Vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | — |
| fy1-8/inquiry.json | Tämän sivun tehtävät ovat harjoitus; varsinainen tutkimus tehdään oikeilla välineillä." | Tämän sivun tehtävät ovat harjoitus; varsinainen tutkimus tehdään oikeilla välineillä. Raportin arviointikriteerit ovat kurssin *Haastetehtävät*-sivun tehtävässä *Arvioi oma tutkimusraporttisi*." |
| fy1-8/lesson.md | Tutkimuskysymys on kysymys, johon mittaus voi vastata: "Miten leluauton kulkuaika riippuu ajomatkan pituudesta?" Kysymys "Mikä auto on paras?" ei kelpaa, koska sitä ei voi mitata. | Tutkimuskysymys on kysymys, johon mittaus voi vastata: ”Miten leluauton kulkuaika riippuu ajomatkan pituudesta?” Kysymys ”Mikä auto on paras?” ei kelpaa, koska sitä ei voi mitata. |
| fy1-8/lesson.md | Esimerkiksi: "Auto liikkuu radalla vakionopeudella, joten sen kulkema matka on suoraan verrannollinen aikaan, $s = vt$." Hypoteesista pitää seurata jotain mitattavaa, joka voi osoittautua vääräksi. Ennuste "auto kulkee jotenkin" ei ole hypoteesi, koska mikään mittaus  | Esimerkiksi: ”Auto liikkuu radalla vakionopeudella, joten sen kulkema matka on suoraan verrannollinen aikaan, $s = vt$.” Hypoteesista pitää seurata jotain mitattavaa, joka voi osoittautua vääräksi. Ennuste ”auto kulkee jotenkin” ei ole hypoteesi, koska mikään mittaus  |
| fy1-8/lesson.md | Ennuste on: "Jos matka kaksinkertaistuu, kulkuaika kaksinkertaistuu." Kelpaako se hypoteesiksi, ja miksi? | Ennuste on: ”Jos matka kaksinkertaistuu, kulkuaika kaksinkertaistuu.” Kelpaako se hypoteesiksi, ja miksi? |
| fy1-8/lesson.md | Siihen kirjataan tutkimuskysymys, päivämäärä, välineet ja niiden tarkkuus, vakioidut asiat, mittaukset taulukkona yksikköineen sekä havainnot, esimerkiksi "auto kääntyi sivuun". | Siihen kirjataan tutkimuskysymys, päivämäärä, välineet ja niiden tarkkuus, vakioidut asiat, mittaukset taulukkona yksikköineen sekä havainnot, esimerkiksi ”auto kääntyi sivuun”. |
| fy1-8/lesson.md | — | Se ilmoitetaan samalla merkitsevien numeroiden määrällä kuin epävarmuus, josta se lasketaan: yhdellä numerolla, tai kahdella, jos epävarmuuden ensimmäinen numero on 1. |
| fy1-8/lesson.md | Matkalla $0{,}50\,\text{m}$ aika olisi vain $1{,}2\,\text{s}$ ja epävarmuus noin $17\,\%$, ja siksi lyhyt matka olisi huono valinta. | Matkalla $0{,}50\,\text{m}$ aika olisi vain $1{,}2\,\text{s}$ ja epävarmuus noin $17\,\%$ (laskimen arvoja, joita käytetään rajaan vertaamiseen), ja siksi lyhyt matka olisi huono valinta. |
| koe/solutions.md | Pisteet sopivat tähän, koska ne poikkeavat origon kautta kulkevasta suorasta enintään noin $1\,\text{mm}$ eli lukeman epävarmuuden verran. | Pisteet sopivat tähän, koska ne poikkeavat origon kautta kulkevasta suorasta enintään noin $1\,\text{mm}$ eli mitatun paksuuden epävarmuuden verran. |
| koe/solutions.md | Tässä $\Delta d$ on lukeman epävarmuus. | Tässä $\Delta d$ on mitatun paksuuden epävarmuus. |
| koe/solutions.md | **Vastaus:** Yhden arkin paksuus on $d_1 = (102 \pm 2)\,\mu\text{m}$, kun annettu lukeman epävarmuus $1\,\text{mm}$ jaetaan $500$ arkilla. | **Vastaus:** Yhden arkin paksuus on $d_1 = (102 \pm 2)\,\mu\text{m}$, kun annettu mitatun paksuuden epävarmuus $1\,\text{mm}$ jaetaan $500$ arkilla. |
| koe/tasks.json | Kunkin lukeman epävarmuus on $1\,\text{mm}$. | Kunkin mitatun paksuuden $d$ epävarmuus on $1\,\text{mm}$. |
| koe/tasks.json | "text": "Jaoin lukeman epävarmuuden $1\,\text{mm}$ arkkien määrällä $500$.", | "text": "Jaoin paksuuden epävarmuuden $1\,\text{mm}$ arkkien määrällä $500$.", |

### englanti (81 muutosta)

| tiedosto | NYT | UUSI |
|---|---|---|
| fy1-1/inquiry.json | "L": "order of magnitude of the view width", | "L": "exponent of the view width", |
| fy1-1/inquiry.json | …dot10^{4}\,\text{km} \end{aligned}$$, and the result agrees. The circumference $4.0\cdot10^{4}\,\text{km}$ is of the order $10^{4}\,\text{km}$, which corresponds to the size of the globe.", | …dot10^{4}\,\text{km} \end{aligned}$$, and the result agrees.", |
| fy1-1/lesson.md | — | The key point of this part is the order of the size classes and structures; the details of the heliosphere, the Oort cloud and the different types of objects are extra information. |
| fy1-2/exercises/solutions.md | **Substitution:** $N = \dfrac{1.295\cdot10^{6}\,\text{px}}{1920\,\text{px}} = 674.4$ | **Substitution:** $N = \dfrac{1.2949\cdot10^{6}\,\text{px}}{1920\,\text{px}} = 674.4$ |
| fy1-2/exercises/solutions.md | **More exact calculation.** $t = \tfrac{1}{f} = 3.125\cdot10^{-10}\, | **More exact calculation.** The boundary of an order of magnitude is about 3 (chapter *Physics as a science and the scales of the universe*). $t = \tfrac{1}{f} = 3.125\cdot10^{-10}\, |
| fy1-2/inquiry.json | "$s = 15.341\,\text{km/s}\cdot3.156\cdot10^{7}\,\text{s} = 4.842\cdot10^{8}\,\text{km}$. The number of AU is $$\begin{aligned} &4.842\cdot10^{8}\,\text{km} \\ &: 1.496\cdot10^{8}\,\text{km} \end{aligned}$$." | "$s = 15.341\,\text{km/s}\cdot3.156\cdot10^{7}\,\text{s} = 4.8416\cdot10^{8}\,\text{km}$. The number of AU is $$\begin{aligned} &4.8416\cdot10^{8}\,\text{km} \\ &: 1.496\cdot10^{8}\,\text{km} \end{aligned}$$." |
| fy1-2/inquiry.json | …c{\text{km}}{\text{s}}\cdot3.156\cdot10^{7}\,\text{s} = 4.842\cdot10^{8}\,\text{km}$. The number of AU is $$\begin{aligned} &4.842\cdot10^{8}\,\text{km} \\ &: 1.496\cdot1 | …c{\text{km}}{\text{s}}\cdot3.156\cdot10^{7}\,\text{s} = 4.8416\cdot10^{8}\,\text{km}$. The number of AU is $$\begin{aligned} &4.8416\cdot10^{8}\,\text{km} \\ &: 1.496\cdot1 |
| fy1-2/inquiry.json | "$s = 0.387\cdot1.496\cdot10^{8}\,\text{km} = 5.790\cdot10^{7}\,\text{km}$ and $t = \dfrac{5.790\cdot10^{7}\,\text{km}}{2.998\cdot10^{5}\,\text{km/s}}$; finally convert to minutes." | "$s = 0.387\cdot1.496\cdot10^{8}\,\text{km} = 5.7895\cdot10^{7}\,\text{km}$ and $t = \dfrac{5.7895\cdot10^{7}\,\text{km}}{2.998\cdot10^{5}\,\text{km/s}}$; finally convert to minutes." |
| fy1-2/inquiry.json | **Conversions:** $s = 0.387\,\text{AU} = 0.387\cdot1.496\cdot10^{8}\,\text{km} = 5.790\cdot10^{7}\,\text{km}$. | **Conversions:** $s = 0.387\,\text{AU} = 0.387\cdot1.496\cdot10^{8}\,\text{km} = 5.7895\cdot10^{7}\,\text{km}$. |
| fy1-2/inquiry.json | **Substitution:** $t = \dfrac{5.790\cdot10^{7}\,\text{km}}{2.998\cdot10^{5}\,\text{km/s}} = 193.1\,\text{s}$. The number of minutes is $193.1\,\text{s} : 60\,\text{s} = 3.219$, so $t = 3.219\,\text{min}$ | **Substitution:** $t = \dfrac{5.7895\cdot10^{7}\,\text{km}}{2.998\cdot10^{5}\,\text{km/s}} = 193.11\,\text{s}$. The number of minutes is $193.11\,\text{s} : 60\,\text{s} = 3.219$, so $t = 3.219\,\text{min}$ |
| fy1-2/kalvot.json | …any significant figures does it have?", "f": false}, {"p": "You cannot see it: the trailing zeros may be significant or only **placeholders**."}, {"p": "Show the precision in scient | …any significant figures does it have?", "f": false}, {"p": "Usually the trailing zeros of a whole number are not significant, but the context can make them significant."}, {"p": "Show the precision in scient |
| fy1-2/lesson.md | All other quantities are derived from them: speed is length divided by time, so its unit is $\text{m/s}$, and the unit of area is $\text{m}^2$. | All other quantities, the **derived quantities**, are derived from them, and their unit is a **derived unit**: speed is length divided by time, so its unit is $\text{m/s}$, and the unit of area is $\text{m}^2$. |
| fy1-2/lesson.md | That is why a **prefix**, an abbreviation for a power of ten, is attached in front of the unit: $1\,\text{km} = 10^{3}\,\text{m}$ and $1\,\text{mm} = 10^{-3}\,\text{m}$. | That is why a **prefix**, an abbreviation for a power of ten, is attached in front of the unit. The result is a **prefixed unit**: $1\,\text{km} = 10^{3}\,\text{m}$ and $1\,\text{mm} = 10^{-3}\,\text{m}$. |
| fy1-2/lesson.md | In a bare whole number the trailing zeros may be significant or only placeholders: from $384\,400\,\text{km}$ you cannot see whether the precision is a hundred, ten or one kilometre. So show the precision in scientific notation, for example $3.844\cdot10^{5}\,\text{km}$ (four significant figures). In the tasks of this book the trailing zeros of a measured or rated value are read as significant unless the task says otherwise: $230\,\text{V}$ has three significant figures. A time span or count that the task sets, such as $10\,\text{min}$, is instead exact and does not limit the significant figures of the result. | A whole number's trailing zeros are usually not significant: a power of $1500\,\text{W}$ is normally read as a two-figure value. The context can still make them significant: a meter reading of $230\,\text{V}$ has three significant figures. You can infer this from the situation. A time span or count that the task sets, such as $10\,\text{min}$, is exact and does not limit the significant figures of the result. If the precision has to show in the number itself, write it in scientific notation, for example $3.844\cdot10^{5}\,\text{km}$ (four significant figures). |
| fy1-3/exercises/exercises.json | In the answer box, enter only the mean in seconds.", | In the answer box, enter only the mean time of one revolution in seconds.", |
| fy1-3/exercises/solutions.md | In addition $\Delta V_\text{A} = \dfrac{51.1\,\text{ml} - 50.8\,\text{ml}}{2} = 0.15\,\text{ml}$ and $\Delta V_\text{B} = \dfrac{50.5\,\text{ml} - 49.4\,\text{ml}}{2} = 0.55\,\text{ml}$; $\bar{V}_\text{B} = 50.02\,\text{ml}$. | In addition $\Delta V_\text{A} = \dfrac{51.1\,\text{ml} - 50.8\,\text{ml}}{2} = 0.15\,\text{ml}$ and $\Delta V_\text{B} = \dfrac{50.5\,\text{ml} - 49.4\,\text{ml}}{2} = 0.55\,\text{ml} \approx 0.6\,\text{ml}$; $\bar{V}_\text{B} = 50.02\,\text{ml}$. |
| fy1-3/exercises/solutions.md | The table value is from the MAFY table (density of water at different temperatures); an answer within about $\pm 4\,\%$ is accepted. | The table value is from the MAFY table (density of water at different temperatures). |
| fy1-3/inquiry.json | So the systematic error was noticed by comparing with a known reference value, and it is corrected by subtracting the error from the readings." | So the systematic error was noticed by comparing with a known reference value, and it is corrected by subtracting the error from the readings, when the error is the same in all of them." |
| fy1-3/kalvot.json | In the mean its effect is damped.", "f": false}, {"p": "A **systematic error** is almost the same in direction and size every time. | In the mean its effect is damped.", "f": false}, {"p": "A **systematic error** distorts every measurement in the same direction. |
| fy1-3/lesson.md | A **systematic error** is almost the same in direction and size in every measurement. It comes, for example, from a wrong zero ( | A **systematic error** distorts every measurement in the same direction. Often it is equally large in all readings, but not always: a stretched measuring tape shows every length too short in the same ratio, so the error grows with the length. A systematic error comes, for example, from a wrong zero ( |
| fy1-3/lesson.md | The error estimate is a rough estimate, not a strict limit: a single result can sometimes fall outside it. | The error estimate is a rough estimate, not a strict limit: a single result often falls just outside it. |
| fy1-3/lesson.md | The uncertainty of the mean is usually smaller, and the more measurements there are, the smaller it is, so for the mean $\Delta x$ is a cautious estimate. | The uncertainty of the mean is usually smaller than this scatter, and it shrinks when there are more measurements. So for the mean $\Delta x$ is a cautious estimate. |
| fy1-3/lesson.md | If the intervals do not overlap, the difference is larger than the uncertainty estimates explain. | If the intervals do not overlap, the difference looks larger than the uncertainty estimates explain. This is a simple check, not a statistical test, so it gives a hint of a difference but does not prove it. |
| fy1-3/lesson.md | — | If no error estimate is calculated, the mean is given with the precision of the measurement results. |
| fy1-3/lesson.md | The corrected result is obtained by subtracting the error from the reading: | When the error is the same in all readings, for example because of a wrong zero, the corrected result is obtained by subtracting the error from the reading: |
| fy1-3/lesson.md | It is noticed with a reference value and corrected: $x = x_\text{reading} - \Delta x_\text{sys}$. | It is noticed with a reference value and corrected; if the error is the same in all readings, $x = x_\text{reading} - \Delta x_\text{sys}$. |
| fy1-3/lesson.md | — | The check is rough, not a statistical test. |
| fy1-4/exercises/exercises.json | Solve s = 0 for time and check the unit."} | Solve $s = 0$ for time and check the unit."} |
| fy1-4/exercises/solutions.md | **Answer:** $2.0$ times, two significant figures, because the temperatures were measured to two figures. | **Answer:** about $2$ times ($2.0$ on the calculator). The temperature difference of the last interval, $51\,{}^\circ\text{C} - 60\,{}^\circ\text{C} = -9\,{}^\circ\text{C}$, has only one significant figure. |
| fy1-4/inquiry.json | "I stated that the line does not pass through every point but the fit is still good, because there are roughly equal numbers of points above and below the line at the smallest value of $d$.", | "I stated that the line does not pass through every point but the fit is still good, because at the smallest value of $d$ the deviations are small and those above and below the line roughly cancel.", |
| fy1-4/kalvot.json | …certainty**, especially random error.", "f": false}, {"p": "The points are **not joined** into a broken line: the line would follow the errors too."}, {"p": "Fit **one straight line** through the middle of the set of points."}, {"p": "There are roughly **equally many** points on each side."}, {"p": "The line **does not have to* | …certainty**, especially random error.", "f": false}, {"p": "When a model is fitted, the points are **not joined** into a broken line: the line would follow the errors too."}, {"p": "Fit **one straight line** through the middle of the set of points."}, {"p": "The deviations upward and downward **balance each other**: the **size** of a deviation matters too."}, {"p": "The line **does not have to* |
| fy1-4/lesson.md | So you do not join the points into a broken line, since that line would follow the errors too. | So when you fit a physical model to the points, you do not join them into a broken line, since that line would follow the errors too. |
| fy1-4/lesson.md | — | When you only show observations, the points can still be joined, for example when temperature changes from one hour to the next. Then you can estimate a value between points piece by piece, but the broken line is not a model and does not say why the quantity changes. |
| fy1-4/lesson.md | There are roughly as many points on each side of the line, and the deviations above and below roughly cancel each other. | The number of points on each side of the line is not enough: the size of the deviations matters too. The program chooses the line so that the sum of the squares of the vertical deviations of the points is as small as possible (the method of least squares), so a large deviation weighs much more than a small one. |
| fy1-4/lesson.md | Many students join the data points with a line, or force the line to pass through one of the data points, even though that point, too, has measurement uncertainty. | Many students join the data points with a line when a model should be fitted, or force the line to pass through one of the data points, even though that point, too, has measurement uncertainty. |
| fy1-4/lesson.md | The data points are not joined to each other. - A straight line is fitted to the data points so that it runs through the middle of the set: there are roughly as many points on each side of it. | When a model is fitted, the data points are not joined to each other. - A straight line is fitted to the data points so that it runs through the middle of the set: the deviations above and below it balance each other, and large deviations are not ignored. |
| fy1-5/exercises/exercises.json | Solve s = vt for the time."} | Solve $s = vt$ for the time."} |
| fy1-5/exercises/exercises.json | {"value": 756, "feedback": "You multiplied km/h by seconds. Convert the speed to m/s first."} | {"value": 756, "feedback": "You multiplied $\text{km/h}$ by seconds. Convert the speed to $\text{m/s}$ first."} |
| fy1-5/exercises/exercises.json | The second leaves the door $40\,\text{s}$ later on a bicycle and rides uniformly at $4.5\,\text{m/s}$. How far from the door does the cyclist catch up with the walker?", | The second leaves the door $40\,\text{s}$ later running and runs uniformly at $4.5\,\text{m/s}$. How far from the door does the runner catch up with the walker?", |
| fy1-5/exercises/exercises.json | {"value": 60, "feedback": "This is the walker's head start when the cyclist leaves. | {"value": 60, "feedback": "This is the walker's head start when the runner leaves. |
| fy1-5/exercises/exercises.json | {"value": 180, "feedback": "You multiplied the cyclist's speed by the walker's head-start time. | {"value": 180, "feedback": "You multiplied the runner's speed by the walker's head-start time. |
| fy1-5/exercises/solutions.md | …* speed of the walker $v_1 = 1.5\,\text{m/s}$, speed of the cyclist $v_2 = 4.5\,\text{m/s}$, delay of the cyclist $t_0 = 40\,\text{s}$; both start from the door, so $s_0 = 0$ **Find:** distance from the door $s$ at the point where the cyclist catches up with the walker | …* speed of the walker $v_1 = 1.5\,\text{m/s}$, speed of the runner $v_2 = 4.5\,\text{m/s}$, delay of the runner $t_0 = 40\,\text{s}$; both start from the door, so $s_0 = 0$ **Find:** distance from the door $s$ at the point where the runner catches up with the walker |
| fy1-5/exercises/solutions.md | The time $t$ is measured from the start of the walker, so the cyclist has been moving for the time $t - t_0$. | The time $t$ is measured from the start of the walker, so the runner has been moving for the time $t - t_0$. |
| fy1-5/exercises/solutions.md | **Reasonableness:** The cyclist rides for $60\,\text{s} - 40\,\text{s} = 20\,\text{s}$, and $4.5\,\text{m/s} \cdot 20\,\text{s} = 90\,\text{m}$, the same result. Another check: the walker's lead after $40\,\text{s}$ is $1.5 \cdot 40 = 60\,\text{m}$, and the cyclist closes it at the speed difference $3.0\ | **Reasonableness:** The runner runs for $60\,\text{s} - 40\,\text{s} = 20\,\text{s}$, and $4.5\,\text{m/s} \cdot 20\,\text{s} = 90\,\text{m}$, the same result. Another check: the walker's lead after $40\,\text{s}$ is $1.5 \cdot 40 = 60\,\text{m}$, and the runner closes it at the speed difference $3.0\ |
| fy1-5/exercises/solutions.md | **Answer:** $1.3\,\text{m/s}$, two significant figures as in the data. | **Answer:** $1.3\,\text{m/s}$, two significant figures, because the end point of the time interval, $35\,\text{s}$, is given with two figures. |
| fy1-5/exercises/solutions.md | **Conversion.** $1\,\text{h} = 3600\,\text{s}$, so $36\,\text{h} = 36 \cdot 3600\,\text{s}$. | **Conversion.** $1\,\text{h} = 3600\,\text{s}$. |
| fy1-5/exercises/solutions.md | The factor 1.3 is below 3, so the order of magnitude is $10^{5}\,\text{s}$. | The factor 1.3 is below 3, so the order of magnitude is $10^{5}\,\text{s}$ (the reason for the limit 3 is in chapter *Physics as a science and the scales of the universe*). |
| fy1-5/inquiry.json | "text": "The distance travelled $\Delta s = s - s_0$ is directly proportional to the time $t$.", | "text": "The change in position $\Delta s = s - s_0$ is directly proportional to the time $t$.", |
| fy1-5/inquiry.json | When the initial position $s_0$ is subtracted from the position $s$, the remaining distance is proportional to time." | When the initial position $s_0$ is subtracted from the position $s$, the remaining change in position is proportional to time." |
| fy1-5/kalvot.json | …m the Sun.", "f": false}, {"p": "Still, its position can be calculated in advance for any day.", "f": false}, {"p": "What do we need  | …m the Sun.", "f": false}, {"p": "Still, its position can be predicted years ahead.", "f": false}, {"p": "What do we need  |
| fy1-5/lesson.md | > **Why** can the position of the Voyager 2 probe be calculated in advance for any day, even though it is more than 20 billion kilometres from the Sun? | > **Why** can the position of the Voyager 2 probe be predicted years ahead, even though it is more than 20 billion kilometres from the Sun? |
| fy1-5/lesson.md | When uniform motion starts from the zero point, the position $s$, which here equals th | When uniform motion starts from the zero point and goes in the positive direction, the position $s$, which here equals th |
| fy1-6/exercises/exercises.json | Solve v = gt for the time."}, | Solve $v = gt$ for the time."}, |
| fy1-6/exercises/solutions.md | **Substitution:** The quotients: $\dfrac{4.9}{0.65} = 7.5$, $\dfrac{14.7}{1.65} = 8.9$ and $\dfrac{24.5}{2.65} = 9.2$ (unit $\text{m/s}^2$); they approach the value $9.8$ as the clock reading grows. | **Substitution:** The quotients: $\tfrac{4.9}{0.65} = 7.5$, $\tfrac{14.7}{1.65} = 8.9$ and $\tfrac{24.5}{2.65} = 9.2$ (unit $\text{m/s}^2$); they approach the value $9.8$ as the clock reading grows. |
| fy1-6/exercises/solutions.md | **Answer:** $t_0 = 0.15\,\text{s}$, two significant figures as in the clock readings. | **Answer:** $t_0 = 0.15\,\text{s}$, two decimal places like the clock readings: in a difference the number of decimal places decides. |
| fy1-6/exercises/solutions.md | The factor 1.96 is below 3, so the order of magnitude is $10^{1}\,\text{m/s}$. | The factor 1.96 is below 3 (the boundary is explained in chapter *Physics as a science and the scales of the universe*), so the order of magnitude is $10^{1}\,\text{m/s}$. |
| fy1-6/inquiry.json | "I say that air resistance slows the fall more the smaller the mass is for objects of the same size at the same speed, and that a feather has a large surface and a small mass, so it falls more slowly in air.", | "I say that air resistance slows the fall more the smaller the mass is for objects of the same shape and size at the same speed, and that a feather has a large surface and a small mass, so it falls more slowly in air.", |
| fy1-6/kalvot.json | … resistance** slows the lighter of two objects of the same size more than the heavier one when the s | … resistance** slows the lighter of two objects of the same shape and size more than the heavier one when the s |
| fy1-6/lesson.md | Air resistance slows the fall more the smaller the mass of the object is when the size and speed are the same: of two balls of the same size, the lighter one lags behind in air. | When two objects of the same shape and size move in the same air at the same speed, the air resistance on them is equally large. It slows the fall more the smaller the mass is: of two balls of the same size, the lighter one lags behind in air. |
| fy1-6/lesson.md | Air resistance slows the lighter of two objects of the same size more when the speed is the same. | When the shape, size and speed relative to the air are the same, air resistance slows the light object more than the heavy one. |
| fy1-6/lesson.md | Everyday experience seems to show otherwise, because air resistance slows the lighter of two objects of the same size more than the heavier one, and a feather has a large surface and a small mass. | Everyday experience seems to show otherwise, because air resistance slows the lighter of two objects of the same shape and size more than the heavier one at the same speed, and a feather has a large surface and a small mass. |
| fy1-6/lesson.md | - In air, air resistance slows the fall more the smaller the mass is for objects of the same size and speed, so the formula $v = g\,t$ holds only when air resistance can be ignored. | - In air, air resistance slows objects of the same shape and size at the same speed more the smaller the mass is, so the formula $v = g\,t$ holds only when air resistance can be ignored. |
| fy1-7/exercises/solutions.md | **Reading the graph:** The numbers on the scale are at $20\,\text{ml}$ intervals, the long marks are at $10\,\text{ml}$ intervals and the small marks at $2\,\text{ml}$ intervals. | **Reading the figure:** The numbers on the scale are at $20\,\text{ml}$ intervals, the long marks are at $10\,\text{ml}$ intervals and the small marks at $2\,\text{ml}$ intervals. |
| fy1-7/exercises/solutions.md | An answer is accepted if it deviates from the correct value by at most $3\,\%$. | — |
| fy1-7/exercises/solutions.md | …0^3\,\tfrac{\text{kg}}{\text{m}^3}$, two significant figures, because the difference of the readings is about $(10 \pm 2)\,\text{ml}$. | …0^3\,\tfrac{\text{kg}}{\text{m}^3}$, two significant figures by the significant-figure rule when the readings are taken exactly on the lines. The real uncertainty is larger: a reading error of one small line ($2\,\text{ml}$) would change the volume by $20\,\%$, so the result can be trusted to only one significant figure: the density is about $9\cdot10^3\,\tfrac{\text{kg}}{\text{m}^3}$. |
| fy1-7/exercises/solutions.md | The error is $\dfrac{9.42 - 11.3}{11.3} \cdot 100\,\% = -16.7\,\%$. | The error is $\dfrac{9.417 - 11.3}{11.3} \cdot 100\,\% = -16.7\,\%$. |
| fy1-7/inquiry.json | **Answer:** $4.00\,\text{kg}$, three significant figures like the edge $20.0\,\text{cm}$. | **Answer:** $4.0\,\text{kg}$, two significant figures: the density of pine, $500\,\text{kg/m}^3$, is a typical value known to at most two figures ($0.50\,\text{g/cm}^3$ in the table). |
| fy1-8/exercises/solutions.md | **Answer:** $0.2\,\text{cm}$, one significant figure, because the uncertainty is given with one figure. | **Answer:** $0.2\,\text{cm}$, one significant figure (two if the first digit is 1), because the uncertainty is given with one figure. |
| fy1-8/exercises/solutions.md | The answer field accepts both. | — |
| fy1-8/exercises/solutions.md | In addition, the axes lacked quantities and units, so no meaning can be given to the number $3.3$. | In addition, the axes lacked quantities and units, so from the reading $3.3$ you cannot see what it describes before the axes are named. |
| fy1-8/exercises/solutions.md | — | The difference has only one significant figure, so the ratio is rough. |
| fy1-8/exercises/solutions.md | **Substitution:** $t_\text{min} = \dfrac{0.2\,\text{s}}{0.05} = 4.0\,\text{s}$ and $s = 343.4\,\tfrac{\text{m}}{\text{s}} \cdot 4.0\,\text{s} = 1373.6\,\text{m} = 1.3736\,\text{km}$ | **Substitution:** $t_\text{min} = \dfrac{0.2\,\text{s}}{0.05} = 4\,\text{s}$ and $s = 343.4\,\tfrac{\text{m}}{\text{s}} \cdot 4\,\text{s} = 1373.6\,\text{m} = 1.3736\,\text{km}$ |
| fy1-8/exercises/solutions.md | The answer is accepted within about $\pm 4\,\%$. | — |
| fy1-8/inquiry.json | The exercises on this page are practice; the actual investigation is done with real equipment." | The exercises on this page are practice; the actual investigation is done with real equipment. The assessment criteria of the report are in the task *Assess your own investigation report* on the course's *Challenge tasks* page." |
| fy1-8/lesson.md | — | It is given with the same number of significant figures as the uncertainty it is calculated from: one figure, or two if the first figure of the uncertainty is 1. |
| fy1-8/lesson.md | Over $0.50\,\text{m}$ the time would be only $1.2\,\text{s}$ and the uncertainty about $17\,\%$, which is why the short distance would be a poor choice. | Over $0.50\,\text{m}$ the time would be only $1.2\,\text{s}$ and the uncertainty about $17\,\%$ (calculator values, used for comparing with the limit), which is why the short distance would be a poor choice. |
| koe/solutions.md | The points fit this, because they differ from a line through the origin by at most about $1\,\text{mm}$, that is, by the uncertainty of the reading. | The points fit this, because they differ from a line through the origin by at most about $1\,\text{mm}$, that is, by the uncertainty of the measured thickness. |
| koe/solutions.md | Here $\Delta d$ is the uncertainty of the reading. | Here $\Delta d$ is the uncertainty of the measured thickness. |
| koe/solutions.md | **Answer:** The thickness of one sheet is $d_1 = (102 \pm 2)\,\mu\text{m}$, when the given reading uncertainty $1\,\text{mm}$ is divided by $500$ sheets. | **Answer:** The thickness of one sheet is $d_1 = (102 \pm 2)\,\mu\text{m}$, when the given uncertainty of the measured thickness $1\,\text{mm}$ is divided by $500$ sheets. |
| koe/tasks.json | The uncertainty of each reading is $1\,\text{mm}$. | The uncertainty of each measured thickness $d$ is $1\,\text{mm}$. |
| koe/tasks.json | "text": "I divided the reading uncertainty $1\,\text{mm}$ by the number of sheets, $500$.", | "text": "I divided the thickness uncertainty $1\,\text{mm}$ by the number of sheets, $500$.", |

### selkosuomi (91 muutosta)

| tiedosto | NYT | UUSI |
|---|---|---|
| fy1-1/exercises/exercises.json | "text": "Taulukossa on planeettojen keskimääräinen etäisyys $r$ Auringosta tähtitieteellisinä yksikköinä. Yksi tähtitieteellinen yksikkö on $1\,\text{AU}$. | "text": "Taulukossa on planeettojen keskimääräinen etäisyys $r$ Auringosta astronomisina yksikköinä. Yksi astronominen yksikkö on $1\,\text{AU}$. |
| fy1-1/exercises/exercises.json | Laske mallin oikea ennuste etäisyydelle $d$ tähtitieteellisinä yksikköinä. | Laske mallin oikea ennuste etäisyydelle $d$ astronomisina yksikköinä. |
| fy1-1/exercises/solutions.md | Tähtitieteelliset yksiköt supistuvat suhteesta pois. | Astronomiset yksiköt supistuvat suhteesta pois. |
| fy1-1/exercises/solutions.md | Lisäksi hän laski yhteen kilometrejä ja tähtitieteellisiä yksiköitä. | Lisäksi hän laski yhteen kilometrejä ja astronomisia yksiköitä. |
| fy1-1/inquiry.json | "L": "näkymän leveyden suuruusluokka", | "L": "näkymän leveyden eksponentti", |
| fy1-1/inquiry.json | …,}27\cdot10^{4}\,\text{km} \end{aligned}$$, ja tulos täsmää. Ympärysmitta $4{,}0\cdot10^{4}\,\text{km}$ on suuruusluokkaa $10^{4}\,\text{km}$, mikä vastaa maapallon kokoa.", | …,}27\cdot10^{4}\,\text{km} \end{aligned}$$, ja tulos täsmää.", |
| fy1-1/lesson.md | — | Tärkeintä tässä kohdassa on kokoluokkien ja rakenteiden järjestys. Heliosfäärin, Oortin pilven ja eri kohdetyyppien yksityiskohdat ovat lisätietoa. |
| fy1-2/exercises/exercises.json | …logram\" target=\"_blank\" rel=\"noopener\">BIPM – Kilogrammen historia (History of the SI: kilogram) | …logram\" target=\"_blank\" rel=\"noopener\">BIPM – Kilogramman historia (History of the SI: kilogram) |
| fy1-2/exercises/solutions.md | **Sijoitus:** $N = \dfrac{1{,}295\cdot10^{6}\,\text{px}}{1920\,\text{px}} = 674{,}4$ | **Sijoitus:** $N = \dfrac{1{,}2949\cdot10^{6}\,\text{px}}{1920\,\text{px}} = 674{,}4$ |
| fy1-2/exercises/solutions.md | **Tarkempi lasku.** $t = \tfrac{1}{f} = 3{,}125\cdot10^{-10} | **Tarkempi lasku.** Suuruusluokan raja on noin 3 (luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). $t = \tfrac{1}{f} = 3{,}125\cdot10^{-10} |
| fy1-2/inquiry.json | "$s = 15{,}341\,\text{km/s}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}842\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}842\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdot10^{8}\,\text{km} \end{aligned}$$." | "$s = 15{,}341\,\text{km/s}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}8416\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}8416\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdot10^{8}\,\text{km} \end{aligned}$$." |
| fy1-2/inquiry.json | …ext{km}}{\text{s}}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}842\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}842\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdo | …ext{km}}{\text{s}}\cdot3{,}156\cdot10^{7}\,\text{s} = 4{,}8416\cdot10^{8}\,\text{km}$. AU:ita on $$\begin{aligned} &4{,}8416\cdot10^{8}\,\text{km} \\ &: 1{,}496\cdo |
| fy1-2/inquiry.json | "$s = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}790\cdot10^{7}\,\text{km}$ ja $t = \dfrac{5{,}790\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}}$; muuta lopuksi minuuteiksi." | "$s = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}7895\cdot10^{7}\,\text{km}$ ja $t = \dfrac{5{,}7895\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}}$; muuta lopuksi minuuteiksi." |
| fy1-2/inquiry.json | **Muunnokset:** $s = 0{,}387\,\text{AU} = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}790\cdot10^{7}\,\text{km}$. | **Muunnokset:** $s = 0{,}387\,\text{AU} = 0{,}387\cdot1{,}496\cdot10^{8}\,\text{km} = 5{,}7895\cdot10^{7}\,\text{km}$. |
| fy1-2/inquiry.json | **Sijoitus:** $t = \dfrac{5{,}790\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}} = 193{,}1\,\text{s}$. Minuutteja on $193{,}1\,\text{s} : 60\,\text{s} = 3{,}219$, joten $t = 3{,}219\,\text{min}$ | **Sijoitus:** $t = \dfrac{5{,}7895\cdot10^{7}\,\text{km}}{2{,}998\cdot10^{5}\,\text{km/s}} = 193{,}11\,\text{s}$. Minuutteja on $193{,}11\,\text{s} : 60\,\text{s} = 3{,}219$, joten $t = 3{,}219\,\text{min}$ |
| fy1-2/lesson.md | — | Niitä sanotaan **johdannaissuureiksi**, ja niiden yksikkö on **johdannaisyksikkö**. |
| fy1-2/lesson.md | — | Näin syntyy **kerrannaisyksikkö** eli isompi tai pienempi yksikkö. |
| fy1-2/lesson.md | Pelkässä kokonaisluvussa loppunollat voivat olla merkitseviä tai vain paikanvaraajia. Luvusta $384\,400\,\text{km}$ ei näe, onko tarkkuus sata, kymmenen vai yksi kilometri. Kirjoita siksi tarkkuus näkyviin kymmenpotenssimuodossa, esimerkiksi $3{,}844\cdot10^{5}\,\text{km}$ (neljä merkitsevää numeroa). Tämän kirjan tehtävissä mitatun tai nimellisarvon loppunollat luetaan merkitseviksi, ellei tehtävä toisin sano. Luvussa $230\,\text{V}$ on kolme merkitsevää numeroa. Tehtävän asettama aikaväli tai lukumäärä, kuten $10\,\text{min}$, on sen sijaan tarkka. | Kokonaisluvun loppunollat eivät yleensä ole merkitseviä: teho $1500\,\text{W}$ luetaan tavallisesti kahden merkitsevän numeron arvoksi. Asiayhteys voi kuitenkin tehdä niistä merkitseviä. Esimerkiksi mittarin lukemassa $230\,\text{V}$ on kolme merkitsevää numeroa. Sen voi päätellä tilanteesta. Tehtävän asettama aikaväli tai lukumäärä, kuten $10\,\text{min}$, on tarkka. |
| fy1-2/lesson.md | — | Joskus tarkkuuden pitää näkyä itse luvusta. Kirjoita luku silloin kymmenpotenssimuodossa, esimerkiksi $3{,}844\cdot10^{5}\,\text{km}$ (neljä merkitsevää numeroa). |
| fy1-3/exercises/exercises.json | Kirjoita vastauskenttään vain keskiarvo sekunteina.", | Kirjoita vastauskenttään vain yhden kierroksen ajan keskiarvo sekunteina.", |
| fy1-3/exercises/solutions.md | Lisäksi $\Delta V_\text{A} = \dfrac{51{,}1\,\text{ml} - 50{,}8\,\text{ml}}{2} = 0{,}15\,\text{ml}$ ja $\Delta V_\text{B} = \dfrac{50{,}5\,\text{ml} - 49{,}4\,\text{ml}}{2} = 0{,}55\,\text{ml}$; $\bar{V}_\text{B} = 50{,}02\,\text{ml}$. | Lisäksi $\Delta V_\text{A} = \dfrac{51{,}1\,\text{ml} - 50{,}8\,\text{ml}}{2} = 0{,}15\,\text{ml}$ ja $\Delta V_\text{B} = \dfrac{50{,}5\,\text{ml} - 49{,}4\,\text{ml}}{2} = 0{,}55\,\text{ml} \approx 0{,}6\,\text{ml}$; $\bar{V}_\text{B} = 50{,}02\,\text{ml}$. |
| fy1-3/inquiry.json | Se korjataan vähentämällä virhe lukemista." | Jos virhe on kaikilla lukemilla sama, se korjataan vähentämällä virhe lukemista." |
| fy1-3/lesson.md | **Systemaattinen virhe** on joka mittauksessa suunnaltaan ja suuruudeltaan lähes sama. Se syntyy esimerkiksi väärästä nollakohda | **Systemaattinen virhe** vääristää jokaista mittausta samaan suuntaan. Usein se on kaikilla lukemilla yhtä suuri, mutta ei aina. Venynyt mittanauha näyttää jokaisen pituuden samassa suhteessa liian lyhyeksi, joten virhe kasvaa pituuden mukana. Systemaattinen virhe syntyy esimerkiksi väärästä nollakohda |
| fy1-3/lesson.md | Yksittäinen tulos voi joskus jäädä sen ulkopuolelle. | Yksittäinen tulos jää usein juuri sen ulkopuolelle. |
| fy1-3/lesson.md | Keskiarvon epävarmuus on yleensä pienempi. Se on sitä pienempi, mitä enemmän mittauksia on. Siksi keskiarvolle $\Delta x$ on varovainen arvio. | Keskiarvon epävarmuus on yleensä tätä hajontaa pienempi. Se pienenee, kun mittauksia on enemmän. Siksi $\Delta x$ on keskiarvolle varovainen arvio. |
| fy1-3/lesson.md | Jos välit eivät mene päällekkäin, ero on suurempi kuin epävarmuusarviot selittävät. | Jos välit eivät mene päällekkäin, ero näyttää suuremmalta kuin epävarmuusarviot selittävät. Tämä on yksinkertainen tarkistus eikä tilastollinen testi. Se antaa vihjeen erosta mutta ei todista sitä. |
| fy1-3/lesson.md | — | Jos virhearviota ei lasketa, keskiarvo ilmoitetaan yhtä tarkasti kuin mittaustulokset. |
| fy1-3/lesson.md | Korjattu tulos saadaan vähentämällä virhe lukemasta: | Joskus virhe on kaikilla lukemilla sama, esimerkiksi väärän nollakohdan takia. Silloin korjattu tulos saadaan vähentämällä virhe lukemasta: |
| fy1-3/lesson.md | Se huomataan vertailuarvolla ja korjataan: $x = x_\text{lukema} - \Delta x_\text{sys}$. | Se huomataan vertailuarvolla ja korjataan. Jos virhe on kaikilla lukemilla sama, $x = x_\text{lukema} - \Delta x_\text{sys}$. |
| fy1-3/lesson.md | — | Tarkistus on karkea, ei tilastollinen testi. |
| fy1-4/exercises/exercises.json | Ratkaise aika yhtälöstä s = 0. | Ratkaise aika yhtälöstä $s = 0$. |
| fy1-4/exercises/solutions.md | **Vastaus:** $2{,}0$ kertaa, kaksi merkitsevää numeroa. Syy on se, että lämpötilat on mitattu kahden numeron tarkkuudella. | **Vastaus:** noin $2$ kertaa (laskimella $2{,}0$). Viimeisen välin lämpötilaero $51\,{}^\circ\text{C} - 60\,{}^\circ\text{C} = -9\,{}^\circ\text{C}$ on vain yhden merkitsevän numeron tarkkuudella. |
| fy1-4/inquiry.json | "Totesin, että suora ei kulje jokaisen pisteen kautta mutta sovitus on silti hyvä, koska pisteitä on suunnilleen yhtä monta suoran ylä- ja alapuolella pienimmällä $d$:n arvolla.", | "Totesin, että suora ei kulje jokaisen pisteen kautta mutta sovitus on silti hyvä, koska pienimmällä $d$:n arvolla poikkeamat ovat pieniä. Ylä- ja alapuolen poikkeamat suunnilleen kumoavat toisensa.", |
| fy1-4/lesson.md | Siksi pisteitä ei yhdistetä murtoviivaksi, koska viiva seuraisi myös virheitä. | Kun pisteisiin sovitetaan fysikaalista mallia, niitä ei siksi yhdistetä murtoviivaksi, koska viiva seuraisi myös virheitä. |
| fy1-4/lesson.md | — | Pelkkien havaintojen näyttämisessä pisteet voidaan kuitenkin yhdistää, esimerkiksi kun lämpötila muuttuu tunnista toiseen. Silloin väliltä voi arvioida arvon pala kerrallaan. Murtoviiva ei kuitenkaan ole malli eikä kerro, miksi suure muuttuu. |
| fy1-4/lesson.md | Pisteitä on suoran molemmin puolin suunnilleen yhtä monta. Ylä- ja alapuolen poikkeamat kumoavat suunnilleen toisensa. | Pelkkä pisteiden määrä suoran kummallakin puolella ei riitä: myös poikkeamien suuruudella on väliä. Ohjelma valitsee suoran niin, että pisteiden pystysuorien poikkeamien neliöiden summa on mahdollisimman pieni (pienimmän neliösumman menetelmä). Siksi suuri poikkeama painaa paljon enemmän kuin pieni. |
| fy1-4/lesson.md | Moni yhdistää mittauspisteet toisiinsa viivalla. | Moni yhdistää mittauspisteet toisiinsa viivalla, kun pitäisi sovittaa malli. |
| fy1-4/lesson.md | Mittauspisteitä ei yhdistetä toisiinsa. | Kun mallia sovitetaan, mittauspisteitä ei yhdistetä toisiinsa. |
| fy1-4/lesson.md | Pisteitä on sen molemmin puolin suunnilleen yhtä monta. | Poikkeamat sen ylä- ja alapuolella tasaavat toisensa, eivätkä suuret poikkeamat jää huomiotta. |
| fy1-5/exercises/exercises.json | Ratkaise aika kaavasta s = vt."} | Ratkaise aika kaavasta $s = vt$."} |
| fy1-5/exercises/exercises.json | {"value": 756, "feedback": "Kerroit km/h ja sekunnit. Muuta nopeus ensin yksikköön m/s."} | {"value": 756, "feedback": "Kerroit $\text{km/h}$ ja sekunnit. Muuta nopeus ensin yksikköön $\text{m/s}$."} |
| fy1-5/exercises/exercises.json | Toinen lähtee ovelta $40\,\text{s}$ myöhemmin pyörällä. Hän ajaa tasaisesti nopeudella $4{,}5\,\text{m/s}$. Kuinka kaukana ovelta pyöräilijä saavuttaa kävelijän?", | Toinen lähtee ovelta $40\,\text{s}$ myöhemmin juosten. Hän juoksee tasaisesti nopeudella $4{,}5\,\text{m/s}$. Kuinka kaukana ovelta juoksija saavuttaa kävelijän?", |
| fy1-5/exercises/solutions.md | **Annettu:** kävelijän nopeus $v_1 = 1{,}5\,\text{m/s}$, pyöräilijän nopeus $v_2 = 4{,}5\,\text{m/s}$, pyöräilijän viive $t_0 = 40\,\text{s}$; molemmat lähtevät ovelta, joten $s_0 = 0$ **Kysytty:** etäisyys ovelta $s$ siinä kohdassa, jossa pyöräilijä saavuttaa kävelijän | **Annettu:** kävelijän nopeus $v_1 = 1{,}5\,\text{m/s}$, juoksijan nopeus $v_2 = 4{,}5\,\text{m/s}$, juoksijan viive $t_0 = 40\,\text{s}$; molemmat lähtevät ovelta, joten $s_0 = 0$ **Kysytty:** etäisyys ovelta $s$ siinä kohdassa, jossa juoksija saavuttaa kävelijän |
| fy1-5/exercises/solutions.md | Siksi pyöräilijä on liikkunut ajan $t - t_0$. | Siksi juoksija on liikkunut ajan $t - t_0$. |
| fy1-5/exercises/solutions.md | **Järkevyys:** Pyöräilijä ajaa $60\,\text{s} - 40\,\text{s} = 20\,\text{s}$. | **Järkevyys:** Juoksija juoksee $60\,\text{s} - 40\,\text{s} = 20\,\text{s}$. |
| fy1-5/exercises/solutions.md | Pyöräilijä on nopeampi. | Juoksija on nopeampi. |
| fy1-5/exercises/solutions.md | Pyöräilijä saa etumatkan kiinni ajassa $60 : 3{,}0 = 20\,\text{s}$. | Juoksija saa etumatkan kiinni ajassa $60 : 3{,}0 = 20\,\text{s}$. |
| fy1-5/exercises/solutions.md | **Vastaus:** $1{,}3\,\text{m/s}$, kaksi merkitsevää numeroa kuten tiedoissa. | **Vastaus:** $1{,}3\,\text{m/s}$, kaksi merkitsevää numeroa, koska aikavälin päätepiste $35\,\text{s}$ on annettu kahdella numerolla. |
| fy1-5/exercises/solutions.md | **Muunnos.** $1\,\text{h} = 3600\,\text{s}$, joten $36\,\text{h} = 36 \cdot 3600\,\text{s}$. | **Muunnos.** $1\,\text{h} = 3600\,\text{s}$. |
| fy1-5/exercises/solutions.md | Kerroin 1,3 on alle 3, joten suuruusluokka on $10^{5}\,\text{s}$. | Kerroin 1,3 on alle 3, joten suuruusluokka on $10^{5}\,\text{s}$ (rajan 3 perustelu luvussa *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). |
| fy1-5/inquiry.json | Tähtitieteellinen yksikkö AU on suunnilleen Maan ja Auringon etäisyys. | Astronominen yksikkö AU on suunnilleen Maan ja Auringon etäisyys. |
| fy1-5/inquiry.json | "text": "Kuljettu matka $\Delta s = s - s_0$ on suoraan verrannollinen aikaan $t$.", | "text": "Paikan muutos $\Delta s = s - s_0$ on suoraan verrannollinen aikaan $t$.", |
| fy1-5/inquiry.json | Jäljelle jäävä matka on verrannollinen aikaan." | Jäljelle jäävä paikan muutos on verrannollinen aikaan." |
| fy1-5/lesson.md | > **Miksi** Voyager 2 -luotaimen paikan voi laskea etukäteen mille tahansa päivälle, vaikka se on yli 20 miljardin kilometrin päässä Auringosta? | > **Miksi** Voyager 2 -luotaimen paikan voi ennustaa vuosiksi eteenpäin, vaikka se on yli 20 miljardin kilometrin päässä Auringosta? |
| fy1-5/lesson.md | Oletetaan, että tasainen liike alkaa nollakohdasta. | Oletetaan, että tasainen liike alkaa nollakohdasta ja kulkee positiiviseen suuntaan. |
| fy1-5/lesson.md | Aurinkokunnan etäisyyksiä ilmoitetaan usein tähtitieteellisinä yksikköinä. | Aurinkokunnan etäisyyksiä ilmoitetaan usein astronomisina yksikköinä. |
| fy1-5/lesson.md | Alkupaikka on tähtitieteellisinä yksikköinä. | Alkupaikka on astronomisina yksikköinä. |
| fy1-5/lesson.md | Sitten kilometrit muunnetaan tähtitieteellisiksi yksiköiksi. | Sitten kilometrit muunnetaan astronomisiksi yksiköiksi. |
| fy1-6/exercises/exercises.json | Ratkaise aika kaavasta v = gt."}, | Ratkaise aika kaavasta $v = gt$."}, |
| fy1-6/exercises/solutions.md | **Sijoitus:** Osamäärät: $\dfrac{4{,}9}{0{,}65} = 7{,}5$, $\dfrac{14{,}7}{1{,}65} = 8{,}9$ ja $\dfrac{24{,}5}{2{,}65} = 9{,}2$ (yksikkö $\text{m/s}^2$). | **Sijoitus:** Osamäärät: $\tfrac{4{,}9}{0{,}65} = 7{,}5$, $\tfrac{14{,}7}{1{,}65} = 8{,}9$ ja $\tfrac{24{,}5}{2{,}65} = 9{,}2$ (yksikkö $\text{m/s}^2$). |
| fy1-6/exercises/solutions.md | **Vastaus:** $t_0 = 0{,}15\,\text{s}$, kaksi merkitsevää numeroa kuten kellon lukemissa. | **Vastaus:** $t_0 = 0{,}15\,\text{s}$, kaksi desimaalia kuten kellon lukemissa: erotuksessa ratkaisee desimaalien määrä. |
| fy1-6/exercises/solutions.md | Luku 1,96 on pienempi kuin 3. | Luku 1,96 on pienempi kuin 3 (raja perustellaan luvussa *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). |
| fy1-6/inquiry.json | "Sanon, että ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on samankokoisista kappaleista, kun nopeus on sama. | "Sanon, että ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on samanmuotoisista ja samankokoisista kappaleista, kun nopeus on sama. |
| fy1-6/lesson.md | Ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi kappaleen massa on, kun koko ja nopeus ovat samat. | Ajattele kahta kappaletta, joilla on sama muoto ja koko. Ne liikkuvat samassa ilmassa samalla nopeudella. Silloin niihin kohdistuu yhtä suuri ilmanvastus. Se hidastaa putoamista sitä enemmän, mitä pienempi massa on. |
| fy1-6/lesson.md | Ilmanvastus hidastaa samankokoisista kappaleista kevyttä enemmän kuin raskasta, kun nopeus on sama. | Kun muoto, koko ja nopeus ilman suhteen ovat samat, ilmanvastus hidastaa kevyttä enemmän kuin raskasta. |
| fy1-6/lesson.md | Arkikokemus näyttää toista, koska ilmanvastus hidastaa samankokoisista kappaleista kevyttä enemmän kuin raskasta, ja höyhenellä on suuri pinta ja pieni massa. | Arkikokemus näyttää toista, koska ilmanvastus hidastaa samanmuotoisista ja samankokoisista kappaleista kevyttä enemmän kuin raskasta samalla nopeudella, ja höyhenellä on suuri pinta ja pieni massa. |
| fy1-6/lesson.md | - Ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on samankokoisilla kappaleilla ja samalla nopeudella. | - Ilmanvastus hidastaa putoamista sitä enemmän, mitä pienempi massa on, kun kappaleet ovat samanmuotoisia ja samankokoisia ja niiden nopeus on sama. |
| fy1-7/exercises/solutions.md | **Kuvaajan lukeminen:** Asteikon numerot ovat $20\,\text{ml}$ välein. | **Kuvan lukeminen:** Asteikon numerot ovat $20\,\text{ml}$ välein. |
| fy1-7/exercises/solutions.md | Vastaus hyväksytään, jos se poikkeaa oikeasta arvosta korkeintaan $3\,\%$. | — |
| fy1-7/exercises/solutions.md | Vastauksessa on kaksi merkitsevää numeroa, koska lukemien erotus on noin $(10 \pm 2)\,\text{ml}$. | Vastauksessa on kaksi merkitsevää numeroa numerosäännön mukaan, kun lukemat otetaan tarkalleen viivoilta. Todellinen epävarmuus on suurempi. Yhden pienen viivan ($2\,\text{ml}$) lukuvirhe muuttaisi tilavuutta $20\,\%$. Siksi tulokseen voi luottaa vain yhden merkitsevän numeron tarkkuudella. Tiheys on noin $9\cdot10^3\,\tfrac{\text{kg}}{\text{m}^3}$. |
| fy1-7/exercises/solutions.md | Virhe on $\dfrac{9{,}42 - 11{,}3}{11{,}3} \cdot 100\,\% = -16{,}7\,\%$. | Virhe on $\dfrac{9{,}417 - 11{,}3}{11{,}3} \cdot 100\,\% = -16{,}7\,\%$. |
| fy1-7/inquiry.json | **Vastaus:** $4{,}00\,\text{kg}$. Vastauksessa on kolme merkitsevää numeroa kuten särmässä $20{,}0\,\text{cm}$. | **Vastaus:** $4{,}0\,\text{kg}$. Vastauksessa on kaksi merkitsevää numeroa. Männyn tiheys $500\,\text{kg/m}^3$ on tyypillinen arvo, joka tunnetaan enintään kahden numeron tarkkuudella (taulukossa $0{,}50\,\text{g/cm}^3$). |
| fy1-8/exercises/solutions.md | **Vastaus:** $0{,}2\,\text{cm}$, yksi merkitsevä numero, koska epävarmuus ilmoitetaan yhdellä numerolla. | **Vastaus:** $0{,}2\,\text{cm}$, yksi merkitsevä numero (kaksi, jos ensimmäinen numero on 1), koska epävarmuus ilmoitetaan yhdellä numerolla. |
| fy1-8/exercises/solutions.md | Vastauskenttä hyväksyy kummankin. | — |
| fy1-8/exercises/solutions.md | Lisäksi akseleilta puuttuivat suureet ja yksiköt, joten luvulle $3{,}3$ ei voi antaa merkitystä. | Lisäksi akseleilta puuttuivat suureet ja yksiköt, joten lukemasta $3{,}3$ ei näe, mitä se kuvaa, ennen kuin akselit on nimetty. |
| fy1-8/exercises/solutions.md | — | Erotuksessa on vain yksi merkitsevä numero, joten suhde on karkea. |
| fy1-8/exercises/solutions.md | **Sijoitus:** $t_\text{min} = \dfrac{0{,}2\,\text{s}}{0{,}05} = 4{,}0\,\text{s}$ ja $s = 343{,}4\,\tfrac{\text{m}}{\text{s}} \cdot 4{,}0\,\text{s} = 1373{,}6\,\text{m} = 1{,}3736\,\text{km}$ | **Sijoitus:** $t_\text{min} = \dfrac{0{,}2\,\text{s}}{0{,}05} = 4\,\text{s}$ ja $s = 343{,}4\,\tfrac{\text{m}}{\text{s}} \cdot 4\,\text{s} = 1373{,}6\,\text{m} = 1{,}3736\,\text{km}$ |
| fy1-8/exercises/solutions.md | Vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | — |
| fy1-8/inquiry.json | Varsinainen tutkimus tehdään oikeilla välineillä." | Varsinainen tutkimus tehdään oikeilla välineillä. Raportin arviointiohjeet ovat kurssin *Haastetehtävät*-sivulla tehtävässä *Arvioi oma tutkimusraporttisi*." |
| fy1-8/lesson.md | Esimerkki on "Miten leluauton kulkuaika riippuu ajomatkan pituudesta?" Kysymys "Mikä auto on paras?" ei kelpaa, koska sitä ei voi mitata. | Esimerkki on ”Miten leluauton kulkuaika riippuu ajomatkan pituudesta?” Kysymys ”Mikä auto on paras?” ei kelpaa, koska sitä ei voi mitata. |
| fy1-8/lesson.md | Siksi sen kulkema matka on suoraan verrannollinen aikaan, $s = vt$." Hypoteesista pitää seurata jotain mitattavaa. | Siksi sen kulkema matka on suoraan verrannollinen aikaan, $s = vt$.” Hypoteesista pitää seurata jotain mitattavaa. |
| fy1-8/lesson.md | Ennuste "auto kulkee jotenkin" ei ole hypoteesi, koska mikään mittaus ei voi kumota sitä eli osoittaa sitä vääräksi. | Ennuste ”auto kulkee jotenkin" ei ole hypoteesi, koska mikään mittaus ei voi kumota sitä eli osoittaa sitä vääräksi. |
| fy1-8/lesson.md | Ennuste on: "Jos matka kaksinkertaistuu, kulkuaika kaksinkertaistuu." Kelpaako se hypoteesiksi? | Ennuste on: ”Jos matka kaksinkertaistuu, kulkuaika kaksinkertaistuu.” Kelpaako se hypoteesiksi? |
| fy1-8/lesson.md | - havainnot, esimerkiksi "auto kääntyi sivuun". | - havainnot, esimerkiksi ”auto kääntyi sivuun”. |
| fy1-8/lesson.md | — | Se ilmoitetaan yhtä monella merkitsevällä numerolla kuin epävarmuus, josta se lasketaan: yhdellä numerolla, tai kahdella, jos epävarmuuden ensimmäinen numero on 1. |
| fy1-8/lesson.md | — | Nämä ovat laskimen arvoja, joita käytetään rajaan vertaamiseen. |
| koe/solutions.md | Pisteet sopivat tähän, koska ne poikkeavat origon kautta kulkevasta suorasta enintään noin $1\,\text{mm}$ eli lukeman epävarmuuden verran. | Pisteet sopivat tähän, koska ne poikkeavat origon kautta kulkevasta suorasta enintään noin $1\,\text{mm}$ eli mitatun paksuuden epävarmuuden verran. |
| koe/solutions.md | Tässä $\Delta d$ on lukeman epävarmuus. | Tässä $\Delta d$ on mitatun paksuuden epävarmuus. |
| koe/solutions.md | **Vastaus:** Yhden arkin paksuus on $d_1 = (102 \pm 2)\,\mu\text{m}$, kun annettu lukeman epävarmuus $1\,\text{mm}$ jaetaan $500$ arkilla. | **Vastaus:** Yhden arkin paksuus on $d_1 = (102 \pm 2)\,\mu\text{m}$, kun annettu mitatun paksuuden epävarmuus $1\,\text{mm}$ jaetaan $500$ arkilla. |
| koe/tasks.json | Kunkin lukeman epävarmuus on $1\,\text{mm}$. | Kunkin mitatun paksuuden $d$ epävarmuus on $1\,\text{mm}$. |
| koe/tasks.json | "text": "Jaoin lukeman epävarmuuden $1\,\text{mm}$ arkkien määrällä $500$.", | "text": "Jaoin paksuuden epävarmuuden $1\,\text{mm}$ arkkien määrällä $500$.", |

## Arvion havainnot (varmat virheet)

| Luku | Havainto | Tila | Perustelu | Laskettu / luettu |
|---|---|---|---|---|
| fy1-1 | Esimerkki 5: ympärysmitan suuruusluokka | korjattu | 4,0·10⁴ km > 3·10⁴, joten virke oli väärä; poistettu | laskettu |
| fy1-1 | ”suuruusluokka = 7,7 / 27,5” | korjattu | ”eksponentti” | luettu |
| fy1-1 | kaksi nimeä samalle yksikölle | korjattu | ”astronominen yksikkö” | luettu |
| fy1-1, fy1-7 | käsitekorttien tavutus | odottaa jaettua korjausta | tavutin on jaettu (110.9) | luettu |
| fy1-2 | Esimerkki 4: 4,842 → 3,236 | korjattu | 4,8416 : 1,496 = 3,2364 | laskettu |
| fy1-2 | 2-21: 1,295·10⁶ px | korjattu | 1,2949·10⁶ : 1920 = 674,4 | laskettu |
| fy1-2 | Testaa 4: 193,1 s → 3,219 | korjattu | 193,11 : 60 = 3,2185 → 3,219 | laskettu |
| fy1-2 | Johdannais- ja kerrannaisyksikkö puuttui teoriasta | korjattu | nimetty teoriassa | luettu |
| fy1-2 | ”Kilogrammen” | korjattu | ”Kilogramman” | luettu |
| fy1-4 | 4-20: kaksi merkitsevää numeroa | korjattu | erotus −9 °C on yhden numeron | laskettu |
| fy1-5 | 5-22 perustelu | korjattu | aikavälin päätepiste 35 s | laskettu |
| fy1-5 | 5-18 muunnos ennen arvoa | korjattu | Muunnoksessa vain 1 h = 3600 s | luettu |
| fy1-5 | 5-21 kuva vastaan pyörä | korjattu | kuvaa ei muutettu; tarinassa juoksija | luettu |
| fy1-6 | 6-23 perustelu | korjattu | desimaalit erotuksessa | laskettu |
| fy1-7 | 7-24 sijoitus 9,42 | korjattu | (9,417 − 11,3) : 11,3 = −16,7 % | laskettu |
| fy1-7 | 7-13 perustelu ja sallittu väli | korjattu (teksti), toleranssi odottaa opettajaa | numerosääntö ja todellinen epävarmuus kirjoitettu; vastaus ja toleranssi ennallaan | laskettu |
| fy1-7 | ”Kuvaajan lukeminen” | korjattu | ”Kuvan lukeminen” | luettu |
| fy1-8 | suhteellisen epävarmuuden numeromäärä | korjattu | yksi sääntö teoriaan ja ratkaisuihin | laskettu |
| fy1-8 | 8-17 ”ei voi antaa merkitystä” | korjattu | uusi sanamuoto | luettu |
| fy1-8 | lainausmerkit | korjattu | ” ” (fi, selkosuomi) | luettu |
| fy1-3 (liite A) | ei FY1:n varmoja virheitä | — | kaksi todennäköistä korjattiin samalla: ΔV_B ≈ 0,6 ml, ”±4 %” pois | luettu |

Todennäköisiä ongelmia ei korjattu, paitsi yllä mainitut. Vastausta tai opetettua sisältöä muuttavat ovat kohdassa Kysymykset opettajalle.

## STYLE-FY1-4-raportin kohdat (koordinaattori, haara claude/korjauslista-style-fy1-4)

Kaikki kuusi tekstikorjausta hyväksytty ja tehty kolmella kielellä (korttia ei ole selkosuomeksi).

| Kohta | Tila | UUSI (suomi) |
|---|---|---|
| fy1-6 teoria | korjattu (virke oli tässä työssä tehty virhe: ehto oli muuttunut väitteeksi) | Kun kaksi muodoltaan ja kooltaan samanlaista kappaletta liikkuu samassa ilmassa samalla nopeudella, niihin kohdistuu yhtä suuri ilmanvastus. |
| fy1-7 Testaa 3 | korjattu; mäntyä käytetään vain tässä laskussa; vastausarvo ja toleranssi ennallaan | 4,0 kg, kaksi merkitsevää numeroa (B 1027) |
| fy1-3 virhearvio | korjattu | Keskiarvon epävarmuus on yleensä tätä hajontaa pienempi, ja se pienenee, kun mittauksia on enemmän. Siksi Δx on keskiarvolle varovainen arvio. |
| fy1-5 suoraan verrannollisuus | korjattu | … ja suuntautuu positiiviseen suuntaan … |
| fy1-5 Testaa 1 | korjattu (vaihtoehto ja palaute) | Paikan muutos Δs = s − s₀ on suoraan verrannollinen aikaan t. |
| kortti fy1-keskinopeus | korjattu | Kun kappale liikkuu suoraa pitkin yhteen suuntaan, siirtymän suuruus on sama kuin kuljettu matka. |

### Ehdotukset opettajalle (PED-08; ei tehty)

**fy1-4, Testaa ja arvioi (tavoite ”milloin lineaarinen malli ei sovi”).** Uusi monivalinta käsitetehtävän jälkeen.
Kysymys: ”Mittauspisteet ovat sarjan päissä sovitetun suoran yläpuolella ja keskellä sen alapuolella. Mitä tästä voi päätellä?”
- ”Lineaarinen malli ei sovi, koska poikkeamat ovat systemaattisia.” (oikein) Palaute: ”Oikein. Satunnaisvirhe hajottaisi pisteitä suoran molemmin puolin ilman säännönmukaisuutta.”
- ”Malli sopii, koska pisteitä on suoran kummallakin puolella.” Palaute: ”Katso, missä kohdissa pisteet ovat ylä- ja alapuolella. Säännönmukainen kaareutuminen kertoo, ettei suora kuvaa riippuvuutta.”
- ”Mittauksissa on vain suuri satunnaisvirhe.” Palaute: ”Satunnaisvirhe ei järjestä poikkeamia päiden ja keskikohdan mukaan.”

**fy1-1, Testaa ja arvioi (tavoite ”aineen rakenne ja Maan paikka”).** Uusi itsearvioitava selitystehtävä.
Kysymys: ”Järjestä suurimmasta pienimpään: kvarkki, atomi, protoni, molekyyli, ydin. Kerro sitten, mihin rakenteisiin Maa kuuluu planeettakunnasta galaksiryhmään.”
Mallivastaus: ”Molekyyli, atomi, ydin, protoni, kvarkki. Maa kuuluu Aurinkokuntaan, Aurinkokunta Linnunrataan ja Linnunrata Paikalliseen galaksiryhmään.”
Palaute (kriteerit): järjestys on oikein; kolme rakennetta on nimetty oikeassa järjestyksessä.

## YO, KOE, LOPS, QA

Riippumaton ratkaisu: kolme erillistä vain lukevaa tarkistajaa (suomenkieliset tekstit). Tehtäväavaimet olivat samassa tiedostossa kuin tehtävänannot, joten ratkaiseminen ei ollut täysin sokko.

| Tunnus | Tila | Mitä tarkistettiin / ei tarkistettu |
|---|---|---|
| QA-03 | tehty | fy1-1…4: 94 tehtävää ratkaistu. fy1-5…8: 93 tehtävästä 83 laskettu, 10 käsitetehtävää vain luettu. Koe, Haastetehtävät, rutiinit laskettu (7 200 satunnaisriviä). Ei vääriä vastauksia eikä avaimia. |
| QA-04 | osittain | fy1-5…8:n tehtäväkuvat katsottu (ilman KaTeXia); fy1-1…4:stä kaksi kuvaa, muut koodista tai ei; kokeen kuvia ei renderöity. |
| QA-05 | osittain | toleranssit verrattu lukutarkkuuteen; kenttiä ei kokeiltu selaimessa tässä työssä. |
| LOPS-01 | jo kunnossa | fy1-8 (suunnittelu, pöytäkirja, raportti), sen tutkimustehtävät ja fy1-s3 (14 pisteen itsearvio). Toteutus arvioidaan vain itsearviolla. |
| KOE-01 | vaatii päätöksen | ei yhtään tehtävää maailmankaikkeuden mittasuhteista eikä tiedonhankinnasta; fy1-8:sta ei pakollista, ei koesuunnittelua |
| KOE-02, 03, 05, 07, 08, 09 | ok | pisteet 70 / tarjolla 120; työmäärä arviolta noin 105 min 120:stä |
| KOE-04 | pieni puute | vain tehtävä 3 luettelee hyväksyttävät vaihtoehdot |
| KOE-06 | korjattu | tehtävä 7: ”Kunkin mitatun paksuuden d epävarmuus on 1 mm” (fi, en, selkosuomi) |
| KOE-10 | vaatii jaetun korjauksen | monivalinnasta ei näy ”kertaa”-linkkejä |
| YO-01…04, 06…10 | ok | (YO-02: kokeen 6d sijoituksesta puuttuu yksikkö m/s; pieni) |
| YO-05 | ei koske FY1:tä | voimakuviot eivät ole moduulin sisältöä |

## Kysymykset opettajalle

1. **8-21 (fy1-8-L3-04):** toleranssi 0,02 hylkää vastauksen 4, vaikka ratkaisu nyt sanoo suhteen olevan karkea. Ehdotus: 0,07.
2. **7-13:** toleranssi 3 %, vaikka yhden viivan lukuvirhe on 20 %. Ehdotus: säilytä (kuva luetaan viivoilta) tai levennä.
3. **7-25:** 520 g ja 100 cm³ sanotaan tarkoiksi, toisin kuin 7-9:ssä; vastaus 39,9 vai 40 cm³.
4. **6-22:** kriteeri ”yli 5 %” on vain ratkaisussa ja raja on 5,1 %. Ehdotus: hyväksy 0,10–0,15 s tai anna kriteeri tehtävässä.
5. **6-7:** väärä vaihtoehto ”9,8 m lisää” on puolustettavissa. Ehdotus: poista sana ”lisää”.
6. **4-23:** jyrkimmän ja loivimman suoran menetelmää ei opeteta; sanamuoto ”kaistan reunoille” on harhaanjohtava.
7. **1-2 (Ennuste 2):** valon kulkuaikaa kutsutaan yksiköksi.
8. **8-L2-07:** toleranssi 2 % hylkää omasta kuvaajasta luetut 0,29 ja 0,31 m/s. Ehdotus: 0,04.
9. **Esimerkkikoe (KOE-01):** vaihdetaanko monivalintaan yksi kohta mittasuhteista ja yksi koesuunnittelusta?
10. **Rutiinit (fy1-r-sn, osamäärä):** 26/300 rivillä aika 50–90 s; vastaus olettaa kaksi merkitsevää numeroa eikä ratkaisu sano sitä. Lisätäänkö lause vai poistetaanko rivit?

## Koordinaattorin päätökset kysymyksiin 1–10 (valtuutus B 910 (koordinaattorin päätös))

Opettaja ei ole lukenut näitä muutoksia. Kohta 2 (7-13): säilytetään, ei muutosta. Kohtaa 9 (esimerkkikoe) ja PED-08-ehdotuksia ei tehty.


### suomi

| Kohta, tiedosto | NYT | UUSI |
|---|---|---|
| 1: fy1-8/exercises/exercises.json, L3-04 | `"tolerance": 0.02` | `"tolerance": 0.07` |
| 8: fy1-8/exercises/exercises.json, L2-07 | `"tolerance": 0.02` | `"tolerance": 0.04` |
| 3: fy1-7/exercises/solutions.md, L3-05 (lisäys; 40 kelpaa jo toleranssilla 0,03, jota ei muutettu) | — | Jos $520\,\text{g}$ kuitenkin luetaan kahden merkitsevän numeron mittausarvoksi, vastaus pyöristetään kahteen numeroon, joten myös $40\,\text{cm}^3$ hyväksytään. |
| 4: fy1-6/exercises/exercises.json, L3-04 (lisäys) | — | Malli lakkaa pätemästä, kun mitattu nopeus poikkeaa mallin antamasta nopeudesta yli $5\,\%$. |
| 4: fy1-6/exercises/solutions.md, L3-04 | Kriteeriksi otetaan, että poikkeama on yli $5\,\%$. | Tehtävän kriteerin mukaan malli lakkaa pätemästä, kun poikkeama on yli $5\,\%$. |
| 5: fy1-6/exercises/exercises.json, L1-07 | Kappale putoaa joka sekunti $9{,}8\,\text{m}$ lisää. | Kappale putoaa joka sekunti $9{,}8\,\text{m}$. |
| 6: fy1-4/exercises/exercises.json, L3-05 | Suorat piirretään pisteiden kaistan reunoille, eikä niiden tarvitse kulkea mittauspisteiden kautta. | Jyrkempi suora vedetään sarjan alussa kaistan alareunasta sarjan lopussa kaistan yläreunaan ja loivempi päinvastoin yläreunasta alareunaan. Niiden ei tarvitse kulkea mittauspisteiden kautta. |
| 6: fy1-4/exercises/solutions.md, L3-05 | …, ja ne piirretään kaistan reunoille. | … Jyrkempi suora vedetään sarjan alussa kaistan alareunasta sarjan lopussa kaistan yläreunaan, loivempi sarjan alussa yläreunasta sarjan lopussa alareunaan. |
| 6: sama, Järkevyys | Reunoille piirrettyjen suorien … | Näin piirrettyjen suorien … |
| 7: fy1-2/inquiry.json, Ennuste 2, otsikko | mikä yksikkö antaa pienimmän luvun? | mikä esitystapa antaa pienimmän luvun? |
| 7: sama, tehtävänanto | Missä yksikössä lukuarvo on pienin? | Millä näistä tavoista lukuarvo on pienin? |
| 7: sama, palaute | ja AU on näistä yksiköistä suurin. | ja AU on paljon kilometriä suurempi yksikkö. |


### englanti

| Kohta, tiedosto | NYT | UUSI |
|---|---|---|
| 1: fy1-8/exercises/exercises.json, L3-04 | `"tolerance": 0.02` | `"tolerance": 0.07` |
| 8: fy1-8/exercises/exercises.json, L2-07 | `"tolerance": 0.02` | `"tolerance": 0.04` |
| 3: fy1-7 L3-05 (addition) | — | If, however, $520\,\text{g}$ is read as a measured value with two significant figures, the answer is rounded to two figures, so $40\,\text{cm}^3$ is also accepted. |
| 4: fy1-6 L3-04, task (addition) | — | The model stops being valid when the measured speed deviates from the speed given by the model by more than $5\,\%$. |
| 4: fy1-6 L3-04, solution | The criterion is taken to be a deviation of more than $5\,\%$. | According to the criterion of the task, the model stops being valid when the deviation is more than $5\,\%$. |
| 5: fy1-6 L1-07 | The object falls $9.8\,\text{m}$ farther every second. | The object falls $9.8\,\text{m}$ every second. |
| 6: fy1-4 L3-05, task | The lines are drawn along the edges of the band of points and need not pass through any data point. | The steeper line is drawn from the lower edge of the band at the start of the series to the upper edge at the end, and the gentler line the other way round, from the upper edge to the lower edge. The lines need not pass through any data point. |
| 6: fy1-4 L3-05, solution | …, and they are drawn along the edges of the band; … | … The steeper line is drawn from the lower edge of the band at the start of the series to the upper edge at the end, and the gentler line from the upper edge at the start to the lower edge at the end. … |
| 6: same, Reasonableness | lines drawn along the edges | lines drawn in this way |
| 7: fy1-2 Prediction 2, title | which unit gives the smallest number? | which way of writing it gives the smallest number? |
| 7: same, prompt | In which unit is the numerical value the smallest? | In which of these ways is the numerical value the smallest? |
| 7: same, feedback | and the AU is the largest of these units. | and the AU is a much larger unit than the kilometre. |


### selkosuomi

| Kohta, tiedosto | NYT | UUSI |
|---|---|---|
| 1: fy1-8/exercises/exercises.json, L3-04 | `"tolerance": 0.02` | `"tolerance": 0.07` |
| 8: fy1-8/exercises/exercises.json, L2-07 | `"tolerance": 0.02` | `"tolerance": 0.04` |
| 3: fy1-7 L3-05 (lisäys) | — | Myös $40\,\text{cm}^3$ hyväksytään. Jos $520\,\text{g}$ luetaan mittausarvoksi, siinä on kaksi merkitsevää numeroa. Silloin vastaus pyöristetään kahteen numeroon. |
| 4: fy1-6 L3-04, tehtävä (lisäys) | — | Malli lakkaa pätemästä, kun mitattu nopeus eroaa mallin nopeudesta yli $5\,\%$. |
| 4: fy1-6 L3-04, ratkaisu | Kriteeriksi otetaan, että poikkeama on yli $5\,\%$. | Tehtävän mukaan malli lakkaa pätemästä, kun ero on yli $5\,\%$. |
| 5: fy1-6 L1-07 | Kappale putoaa joka sekunti $9{,}8\,\text{m}$ lisää. | Kappale putoaa joka sekunti $9{,}8\,\text{m}$. |
| 6: fy1-4 L3-05, tehtävä | Suorat piirretään pisteiden kaistan reunoille, eikä niiden tarvitse kulkea mittauspisteiden kautta. | Jyrkempi suora alkaa kaistan alareunasta ja päättyy kaistan yläreunaan. Loivempi suora alkaa yläreunasta ja päättyy alareunaan. Suorien ei tarvitse kulkea mittauspisteiden kautta. |
| 6: fy1-4 L3-05, ratkaisu | Suorat piirretään kaistan reunoille. | Jyrkempi suora alkaa kaistan alareunasta ja päättyy yläreunaan. Loivempi suora alkaa yläreunasta ja päättyy alareunaan. |
| 6: sama, Järkevyys | Reunoille piirrettyjen suorien … | Näin piirrettyjen suorien … |
| 7: fy1-2 Ennuste 2, otsikko | mikä yksikkö antaa pienimmän luvun? | mikä esitystapa antaa pienimmän luvun? |
| 7: sama, tehtävänanto | Missä yksikössä luku on pienin? | Millä näistä tavoista luku on pienin? |
| 7: sama, palaute | ja AU on näistä yksiköistä suurin. | ja AU on paljon suurempi yksikkö kuin kilometri. |


### Kieliversioille yhteinen (rutiinipohja)

| Kohta, tiedosto | NYT | UUSI |
|---|---|---|
| 10: rutiinit/FY1/fy1-r-sn.json, osamäärä, rajoitteet | `vastaus >= 1.0`, `vastaus <= 12` | lisäksi `t != 50`, `t != 60`, `t != 70`, `t != 80`, `t != 90` (ei selittävää lausetta, B 1027) |
| 10: sama, käsinlasketut testit (t = 50 ei ole enää sallittu) | 99,9/50 = 2,0; 399/50 = 8,0; 600/50 = 12 | 99,9/51 = 2,0; 399/51 = 7,8; 600/51 = 12 |


Katselmoinnit: nämä muutokset vanhentavat fy1-2:n, fy1-4/6/7/8:n tehtäväsarjojen (kolme kieltä) ja fy1-r-sn:n katselmoinnit (`check_drafted.py` epäonnistuu, kunnes delta-katselmoinnit on tehty).


## Jaettuihin tiedostoihin (ei muutettu tässä PR:ssä)

- Käsitekorttien tavutus yhdyssanarajoilla (työjono 110.9).
- `scripts/practice.py`: monivalintatehtävän ”kertaa”-linkit (KOE-10).
- `scripts/round.py`: `zxing-cpp`-paketti raportoidaan puuttuvaksi asennettunakin (tuontinimi päätellään väärin) istunnon omassa Pythonissa.

## Sama virhe muualla

Kalvot (fy1-2…6), tiivistelmät ja selkosuomen vastaavat kohdat korjattiin samalla. Käsitekorteista, kokeesta ja Haastetehtävistä ei löytynyt ristiriitaa korjattujen kohtien kanssa.

## Tarkistukset

- Deterministiset: `lint_lesson.py` fy1-1…8 0 virhettä (varoituksia on), `answers.py` kaikki 8, `check_i18n.py` en ja selkosuomi 0 virhettä, `check_latex.py`, `needs.py check`, `practice.py check FY1/koe`, `reviews.py verify`.
- `check_lesson.py`:n selaintarkistuksia ei ajettu loppuun tässä istunnossa (liian hidas); ne ajaa CI.
- Katselmoinnit: kaikki 8 lukua ja niiden tehtäväsarjat sekä esimerkkikoe ovat katselmoituja kolmella kielellä (PASS tai dokumentoitu carry).
  - 1. kierros: estävät fy1-4 (koetehtävän kriteeri), virhepalautteiden pelkkänä tekstinä olleet kaavat (s = 0, s = vt, v = gt), fy1-6:n tehtävän L3-05 päällekkäiset murtoluvut ja fy1-7:n tehtävän 7-13 tarkkuuslause; korjattu ja 2. kierroksella PASS.
  - Esimerkkikoe: 1. kierroksen estävä (ratkaisussa vielä ”lukeman epävarmuus”) korjattu, 2. kierroksella PASS.
- Aiemmin hyväksyttyjä palautetekstejä muutettiin vain ladonnaltaan (kaavat ja yksiköt LaTeXiksi): fy1-4…fy1-6:n tehtäväsarjat.

### Kirjatut viimeistelyhuomiot (ei korjattu)

- fy1-4 `lesson.md`: esimerkin sovitusperustelu nojaa vain pisteiden lukumäärään; rivin 223 ”ei painotu yhden pisteen mukaan”; rivin 243 kuormalla x ei ole suuretta eikä yksikköä; en: ”The program” ilman edeltäjää.
- fy1-3 `lesson.md:168` (kuvan aria-label): ”ero on suurempi”, teksti sanoo ”näyttää suuremmalta”.
- fy1-5: kahden kaveruksen kuvassa molemmat kävelevät, tekstissä toinen juoksee; L2-03:n ja L1-08:n palautteen sanamuoto.
- Yksittäisiä yksiköitä tekstinä palautteissa (m/s, km/h, g/cm³) ilman lukuarvoa (vähäinen).
- fy1-8 `lesson.md:96` (aria-label): 5,0 % ja 2,0 %, vaikka epävarmuus on yhden numeron tarkkuudella.
- Esimerkkikoe: tehtävien 3 b, 4 a, 7 b ja 7 c arviointikriteerien sanamuotoja.
