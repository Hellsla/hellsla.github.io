# Tehtävät opiskelijan silmin: 50 korjausta (B 624)

Tiedostojen rivinumerot vastaavat mainin versiota 3af5b7bc.

# FY1–FY2

## 1. (osan kohta 1) Oikean vaihtoehdon tunnistaa pituudesta

**Paikat:** 211 monivalintaa (tehtävät, tutkimusvaiheet, kokeet). Oikea vaihtoehto on yksin pisin 81:ssä (38 %; sattumalta 26 %). 36:ssa se on vähintään 1,25 kertaa pisimmän väärän pituinen; luettelo on tiedostossa `mc-pituus.tsv` (tässä kansiossa). Pahimmat: `FY1/fy1-2/inquiry.json:214`, `FY1/fy1-3/inquiry.json:162`, `:384`, `:407`, `FY2/koe/tasks.json:56` ja `:168`.

**Opiskelija ajattelee:** "Pisin ja varovaisin lause on oikea. En lue muita."

**Miksi haittaa:** Palaute on hyvää, mutta se ei koskaan aukea väärästä kohdasta, jos oikean arvaa muodosta. Kokeessa kaksi kymmenestä monivalinnasta ratkeaa näin.

**Korjaus (kolme mallia, muut samalla periaatteella: lisätieto palautteeseen, väärät yhtä pitkiksi):**

- `fy1-3/inquiry.json:162` nyt: "Keskiarvon ero oikeaan aikaan pienenee, mutta vaihteluvälin puolikas ei pienene kohti nollaa vaan asettuu noin 0,25 s:iin (rivillä n = 1 se on nolla, koska tuloksia on vain yksi)." → uusi: "Keskiarvon ero oikeaan aikaan pienenee, mutta vaihteluvälin puolikas pysyy noin 0,25 s:ssa." Sulkulause siirretään palautteen loppuun.
- `fy1-2/inquiry.json:214` nyt: "Arvot on laskettu lähtötiedoista olettamalla vakionopeus. Todellinen etäisyys voi poiketa niistä hieman, koska …" → uusi: "Arvot on laskettu lähtötiedoista olettamalla, että luotaimen nopeus pysyy vakiona." Loppu palautteeseen.
- `FY2/koe/tasks.json:168` uudet vaihtoehdot (kaikki noin 90 merkkiä):
  - "Kasvihuonekaasut päästävät Auringon säteilyn suurelta osin läpi ja hidastavat Maan lämpösäteilyn poistumista." (oikea)
  - "Kasvihuonekaasut pysäyttävät Auringon säteilyn ilmakehään, joten maanpinta lämpenee ylhäältä päin."
  - "Kasvihuonekaasut päästävät lämpösäteilyn läpi, ja ilman niitä maanpinta olisi nykyistä lämpimämpi."
  - "Kasvihuonekaasut ohentavat otsonikerrosta, jolloin Auringon säteilyä pääsee maanpinnalle enemmän."

**Työmäärä:** keskisuuri (36 kohtaa, kukin pieni; palautteet säilyvät).

---

## 2. (osan kohta 2) Neljässä tehtävässä oikea vaihtoehto erottuu sanamuodosta

**Paikat:** `FY2/fy2-4/exercises/exercises.json:57–70` (L1-06), `FY1/fy1-7/exercises/exercises.json:87–100` (L1-07), `FY2/fy2-8/exercises/exercises.json:58–73` (L1-06), `FY2/fy2-5/exercises/exercises.json:58–70` (L1-06).

**Opiskelija ajattelee:** "Kolme alkaa 'Väite on mahdollinen, jos', yksi 'Väite on mahdoton'. Se yksi." / "Tiheysluvussa vain yksi vaihtoehto puhuu tiheydestä." / "Kysytään kasvihuoneilmiötä, ja vain yksi alkaa sanalla Kasvihuonekaasut."

**Miksi haittaa:** Käsitettä ei tarvitse ymmärtää. Luvun tärkein virhekäsitys (hyötysuhde yli 100 %, raskas vajoaa, kasvihuone heijastaa) jää testaamatta.

**Korjaus:**

- fy2-4 L1-06: korvaa rivin 66 vaihtoehto ("…jos laite muuttaa osan energiasta uudeksi energiaksi") vaihtoehdolla "Väite on mahdoton, koska energia säilyy ja hyötysuhde on siksi aina tasan 100 %." Palaute: "Energia säilyy, mutta osa siitä muuttuu häviöiksi, joten hyötysuhde on yleensä alle 100 %. Mahdoton on vain yli 100 %." Nyt kaksi alkaa "mahdoton" ja kaksi "mahdollinen".
- fy1-7 L1-07: väärät muotoon "Öljy vajoaa pohjalle, koska sakea neste on tiheämpää kuin vesi." · "Öljy jää päälle vain, jos sitä on vähemmän kuin vettä, koska tiheys riippuu määrästä." · "Öljy ja vesi asettuvat vierekkäin, koska tiheyksien ero on alle kymmenen prosenttia." Jokainen mainitsee tiheyden.
- fy2-8 L1-06: väärät alkamaan samalla sanalla: "Kasvihuonekaasut heijastavat suurimman osan Auringon säteilystä takaisin avaruuteen." · "Kasvihuonekaasut imevät kaiken Auringon säteilyn ja lämmittävät sillä maanpintaa." · "Kasvihuonekaasut tuottavat itse lämpöenergiaa ja lämmittävät sillä maanpintaa."
- fy2-5 L1-06: väärät lyhyiksi ja uskottaviksi: "Bensiinin liekin lämpötilaa kuvaa luku 43." · "Yhden megajoulen saamiseksi bensiiniä on poltettava 43 kg." · "Kilogramman palaessa syntyy 43 MJ energiaa, jota ei ennen ollut."

**Työmäärä:** pieni (neljä tehtävää; fy2-4:ään yksi uusi palaute).

---

## 3. (osan kohta 3) Vihje antaa valmiin vastauksen kokeeseen, jota ei ole tehty

**Paikat:** `FY2/fy2-4/inquiry.json:174` (Koe 1, kolmas vihje), `FY1/fy1-3/inquiry.json:277` (Koe 3) ja `:216` (Koe 2).

**Opiskelija ajattelee:** "Vihjeessä lukee 450 : 600 = 0,75. Kirjoitan 75. En tarvitse simulaatiota."

**Miksi haittaa:** Vihjeet ovat auki ennen yritystä. Näissä kolmessa kysymys on koko kokeen tulos, ja vihje lukee taulukon opiskelijan puolesta. Sääntö "vastausta ei paljasteta ennen kuin opiskelija on toiminut" ei toteudu.

**Korjaus:**

- fy2-4:174 nyt: "Esimerkiksi rivillä t = 10 s otettu energia on 600 kJ ja häviöenergia 450 kJ, joten 450 : 600 = 0,75." → uusi: "Valitse oman taulukkosi yksi rivi ja jaa sarakkeen E_h luku sarakkeen E_o luvulla. Tarkista toisella rivillä: tuloksen pitää olla sama."
- fy1-3:277 nyt: "Riveiltä 0,525 s : 0,085 s." → uusi: "Jaa rivin 0,30 s vaihteluvälin puolikas rivin 0,05 s puolikkaalla. Molemmat luvut ovat omassa taulukossasi."
- fy1-3:216 nyt: "Jos keskiarvo on 2,70 s, erotus on 2,70 s − 2,40 s." → uusi: "Vähennä taulukkosi rivin n = 40 keskiarvosta oikea aika 2,40 s."

Tarkistus: 450 : 600 = 0,75; 0,525 : 0,085 = 6,2; 2,70 − 2,40 = 0,30. Vastaukset eivät muutu.

**Työmäärä:** pieni.

---

## 4. (osan kohta 4) Yksikkötarkastelutehtävässä tarvitaan yksikkö, jota ei ole opetettu

**Paikka:** `FY1/fy1-2/exercises/exercises.json:387` (L3-04, heilurin jaksonaika $T = kL^a g^b m^c$).

**Opiskelija ajattelee:** "Mikä on putoamiskiihtyvyyden yksikkö? Ja miten kirjaimista a, b ja c saa lukuja?"

**Miksi haittaa:** Putoamiskiihtyvyys ja sen yksikkö tulevat vasta luvussa *Putoamiskiihtyvyys ja lineaarinen malli*. Luvun teoria opettaa yksiköiden tarkistamisen valmiista kaavasta (`lesson.md:191`), ei eksponenttien ratkaisemista. Tehtävässä ei ole vihjeitä.

**Korjaus:** lisää tekstiin yksikkö ja tehtävälle kaksi vihjettä.

> nyt: "…voi riippua vain heilurin pituudesta $L$, putoamiskiihtyvyydestä $g$ ja heilurin massasta $m$."
> uusi: "…voi riippua vain heilurin pituudesta $L$ (yksikkö $\text{m}$), putoamiskiihtyvyydestä $g$ (yksikkö $\text{m/s}^2$) ja heilurin massasta $m$ (yksikkö $\text{kg}$)."

Vihjeet: "Kirjoita yhtälön molemmille puolille pelkät yksiköt: vasemmalla $\text{s}$, oikealla $\text{m}^{a} \cdot (\text{m/s}^2)^{b} \cdot \text{kg}^{c}$." · "Kilogramma on vain massassa, joten $c = 0$. Sekunti on vain $g$:ssä: vertaa sekunnin eksponentteja puolittain, sitten metrin."

Tarkistus: $-2b = 1$, $b = -\tfrac12$; $a + b = 0$, $a = \tfrac12$; $T_2 = 1{,}00\,\text{s} \cdot \sqrt{4} = 2{,}00\,\text{s}$.

**Työmäärä:** pieni.

---

## 5. (osan kohta 5) Kokeen tiheystehtävä vaatii säännön, jonka teoria sanoo vain sanoin

**Paikat:** `FY1/koe/tasks.json:624` ja `:643` (k5 c), `FY1/koe/solutions.md:288`; teoria `FY1/fy1-7/lesson.md:201`.

**Opiskelija ajattelee:** "Lukeman epävarmuus on 0,5 ml, siis tilavuus on 12,5 ± 0,5 ml ja tiheys 7,4–8,0. Messinki 8,5 on selvästi ulkona."

**Miksi haittaa:** Pisteytys odottaa epävarmuuksien summaa 1,0 ml ja johtopäätöstä "niukasti ulkona". Kokeen omat *Yleisiä virheitä* nimeää juuri tämän virheen. Summa lasketaan numeroin vain kahdessa tason 3 tehtävässä (fy1-3 L3-05, fy1-4 L3-03), ja koetehtävä on osassa Perustehtävät.

**Korjaus:** `fy1-7/lesson.md:201`, lisää virkkeen "…siihen tulee kummankin lukeman epävarmuus" jälkeen:

> Pahimmassa tapauksessa lukemat ovat pielessä eri suuntiin, joten erotuksen epävarmuus on lukemien epävarmuuksien summa: jos kumpikin lukema tunnetaan $0{,}5\,\text{ml}$:n tarkkuudella, tilavuus tunnetaan $1{,}0\,\text{ml}$:n tarkkuudella.

Tarkistus: $96\,\text{g} : 13{,}5\,\text{cm}^3 = 7{,}11$ ja $96 : 11{,}5 = 8{,}35\,\text{g/cm}^3$, kuten kokeen ratkaisussa.

**Työmäärä:** pieni (teoriateksti, yksi virke).

---

## 6. (osan kohta 6) Palaute käyttää termejä, joita ei selitetä missään

**Paikat:** `FY2/fy2-8/inquiry.json:63` (ennusteen palaute, ennen teoriaa), `:158`, `FY2/fy2-8/exercises/exercises.json:75`; sama ilmaus teoriassa `lesson.md:12`.

**Opiskelija ajattelee:** "Mikä on säteilytasapainomalli? Mikä on efektiivinen säteilylämpötila? Onko −18 astetta siis oikea lämpötila vai ei?"

**Miksi haittaa:** Palautteen pitäisi korjata ajattelua. Kaksi selittämätöntä termiä samassa virkkeessä pysäyttää lukemisen juuri luvun ydinkohdassa.

**Korjaus** (sama muotoilu kaikkiin neljään paikkaan):

> nyt: "Maan yksinkertainen säteilytasapainomalli antaa efektiiviseksi säteilylämpötilaksi noin −18 °C, kun maanpinnan keskilämpötila on noin +15 °C."
> uusi: "Jos lasketaan lämpötila, jossa Maa säteilisi avaruuteen yhtä paljon energiaa kuin se saa Auringosta eikä ilmakehä pidättäisi lämpösäteilyä, saadaan noin $-18\,{}^\circ\text{C}$. Maanpinnan keskilämpötila on noin $+15\,{}^\circ\text{C}$."

Tarkistus: ero $15 - (-18) = 33\,\text{K}$, kuten palautteissa.

**Työmäärä:** pieni.

---

## 7. (osan kohta 7) Tason 3 tehtävä on sama kuin tason 1 monivalinta

**Paikka:** `FY1/fy1-6/exercises/exercises.json:381` (L3-01); sama asia riveillä `:49` (L1-06), `:328` (L2-08) ja kokeessa `FY1/koe/tasks.json:154`.

**Opiskelija ajattelee:** "Vastaus on 1. Tämähän kysyttiin jo kahdesti. Miksi tämä on vaikein taso?"

**Miksi haittaa:** Tason 3 ensimmäinen tehtävä ei vaadi päättelyä eikä laskua, ja massasta riippumattomuus harjoitetaan neljännen kerran ilman uutta.

**Korjaus:** uusi teksti, jossa sama ajatus vaatii askeleen:

> Tyhjiökammiossa pudotetaan levosta kaksi palloa, joiden massat ovat $0{,}50\,\text{kg}$ ja $4{,}0\,\text{kg}$. Raskaampi pallo päästetään irti $0{,}50\,\text{s}$ kevyemmän jälkeen. Kuinka paljon suurempi on kevyemmän pallon nopeus, kun raskaampi on pudonnut $1{,}5\,\text{s}$? Muuttuuko ero pudotuksen jatkuessa?

Tarkistus: $v_\text{kevyt} = 9{,}81 \cdot 2{,}0 = 19{,}62\,\text{m/s}$, $v_\text{raskas} = 9{,}81 \cdot 1{,}5 = 14{,}72\,\text{m/s}$, ero $4{,}9\,\text{m/s}$ ($= g \cdot 0{,}50\,\text{s}$, pysyy samana). Vastaus 4,9, yksikkö m/s.

**Työmäärä:** keskisuuri (uusi vastaus, `answers.py`, ratkaisu, arviot).

---

## 8. (osan kohta 8) Tason 1 alku on sama sijoitus viidesti

**Paikat:** `FY2/fy2-5/exercises/exercises.json:7,15,24,32,40` (viisi peräkkäistä $E = Hm$); `FY1/fy1-6/…:7,15,24,40,124` (viisi kertaa $v = gt$, kahdesti Kuussa); `FY2/fy2-8/…:7,15,23,39,113` (viisi kertaa $m = eE$); `FY2/fy2-1/…:204–229` (taso 2: neljä vähennyslaskua, uutta vain kJ-muunnos). Tasolla 3: `FY2/fy2-5/…:360` ja `:430` (sama pelletti–öljy-vertailu kahdesti); `FY1/fy1-5/…:316` on sama tehtävä kuin `FY1/fy1-2/…:379` eri luvuilla.

**Opiskelija ajattelee:** "Kerroin taas kaksi lukua. Opin tämän jo toisella kerralla."

**Miksi haittaa:** Rutiini siirtyy rutiinipohjiin. Tehtäväsarjassa toisto vie paikan käänteiseltä kysymykseltä ja vertailulta, joita kokeessa kysytään.

**Korjaus:** vaihda kustakin viisikosta yksi.

- fy2-5 L1-04 uusi: "Kuinka monta kilogrammaa jyrsinturvetta ($10\,\text{MJ/kg}$) on poltettava, jotta vapautuu yhtä paljon energiaa kuin $1{,}0\,\text{kg}$:sta bensiiniä ($43\,\text{MJ/kg}$)?" Vastaus $4{,}3\,\text{kg}$.
- fy1-6 L1-09 uusi kysymys (taulukkohaku säilyy): "Kuinka monen sekunnin kuluttua vasaran nopeus on $4{,}0\,\text{m/s}$?" Vastaus $4{,}0 : 1{,}622 = 2{,}5\,\text{s}$.
- fy2-8 L1-08 uusi: "Kuinka monta kilowattituntia tuulisähköä ($12\,\text{g/kWh}$) voi tuottaa, ennen kuin päästö on sama kuin yhdestä kilowattitunnista kivihiilisähköä ($820\,\text{g/kWh}$)?" Vastaus $68\,\text{kWh}$.
- fy2-5 L3-05: poista kohta c (sama kuin L3-04 d).

**Työmäärä:** keskisuuri (kolme uutta vastausta ja ratkaisua, arviot).

---

## 9. (osan kohta 9) Kolme lähtölippua ei mittaa luvun tavoitetta

**Paikat:** `FY2/fy2-6/exit-ticket.json:3`, `FY2/fy2-2/exit-ticket.json:3`, `FY2/fy2-5/exit-ticket.json:3`.

**Opiskelija ajattelee:** fy2-6: "Mikä ominaisuus? Uusiutuva? Päästötön? Halpa?" fy2-2: "Joule ja tuhat. Tiesin tämän ennen lukua."

**Miksi haittaa:** fy2-6:n kysymys ei kerro, mitä ominaisuutta haetaan, joten oikea ajattelu saa väärän palautteen. fy2-2:n kysymys mittaa esitietoa, ei energiaketjua eikä suuruusluokkia. fy2-5:n ainoa kysymys on tason 1 sijoitus, ja tavoitteet 2 ja 3 jäävät mittaamatta.

**Korjaus:**

- fy2-6 nyt: "Mikä ominaisuus tuulivoimalla on, ja miksi se ei yksin riitä pitämään sähköverkkoa käynnissä?" → uusi: "Miksi tuulivoima ei yksin riitä pitämään sähköverkkoa käynnissä, vaikka tuulivoimaloita olisi hyvin paljon? Käytä sanoja sääriippuvainen ja säädettävä." Vastaus säilyy.
- fy2-2, ensimmäinen kysymys uusi: "Voimala tuottaa vuorokaudessa $0{,}14\,\text{TJ}$ ja kotitalous käyttää $50\,\text{MJ}$. Kuinka monen kotitalouden vuorokauden tarpeen tuotanto kattaa?" Vastaus: $0{,}14\,\text{TJ} = 140\,000\,\text{MJ}$, ja $140\,000 : 50 = 2800$.
- fy2-5, toinen kysymys lisää: "Kattilan hyötysuhde on $85\,\%$. Kuinka paljon hyötyenergiaa saadaan $10\,\text{kg}$:sta pellettejä ($17\,\text{MJ/kg}$), ja miksi se on vähemmän kuin vapautuva energia?" Vastaus: $170\,\text{MJ} \cdot 0{,}85 \approx 1{,}4 \cdot 10^{2}\,\text{MJ}$; loppu siirtyy savukaasujen mukana ympäristöön.

**Työmäärä:** pieni.

---

## 10. (osan kohta 10) Kokeen monivalinta on tehtävä samoilla luvuilla

**Paikka:** `FY2/koe/tasks.json:69–70` ("Puhelimen akkuun mahtuu 15 Wh … jouleina") on sama tehtävä samalla laitteella ja samoilla luvuilla kuin `FY2/fy2-3/exercises/exercises.json:151` (L2-02, vastaus 54 000 J).

**Opiskelija ajattelee:** "Tämä oli 54 jotain. Valitsen 54 kJ."

**Miksi haittaa:** Kohta mittaa muistia. Neljästä vaihtoehdosta kaksi alkaa luvulla 54, joten muistikuva riittää.

**Korjaus:** `tasks.json:69–70`

> uusi: "Kannettavan kaiuttimen akkuun mahtuu $12\,\text{Wh}$ energiaa. Kuinka paljon se on jouleina?" Vaihtoehdot: "$432\,\text{J}$" · "$12\,\text{kJ}$" · "$43\,\text{kJ}$" (oikea) · "$43\,\text{MJ}$".

Tarkistus: $12\,\text{Wh} = 12 \cdot 3600\,\text{J} = 43\,200\,\text{J} \approx 43\,\text{kJ}$. Oikean vaihtoehdon paikka säilyy (indeksi 2).

**Työmäärä:** pieni (myös kokeen ratkaisun vastaava rivi).

---

## 11. (osan kohta 11) Kaksi kohtaa neljästä vaatii englanninkielisen tiedotteen lukemista

**Paikka:** `FY1/fy1-3/exercises/exercises.json:451` (L3-06, OPERA-koe), kohdat a ja c.

**Opiskelija ajattelee:** "Sivu on englantia. En löydä, mitä mittausjärjestelmästä havaittiin. Lasken b:n ja jätän loput."

**Miksi haittaa:** Tehtävän opetus (systemaattinen virhe voi näyttää löydöltä) on kohdissa a, c ja d. Edellisen luvun aineistotehtävä (`FY1/fy1-2/exercises/exercises.json:297`, kilogramma) kertoo lähteen olennaiset tiedot suomeksi tehtävässä; tämä ei.

**Korjaus:** lisää johdantokappaleen perään tiivistelmä (luvut tarkistettava tiedotteesta ennen käyttöä):

> Tiedotteen mukaan neutriinot näyttivät saapuvan noin $60\,\text{ns}$ aiemmin kuin valo olisi ehtinyt kulkea $730\,\text{km}$:n matkan. Matka tunnettiin noin $20\,\text{cm}$:n ja kulkuaika noin $10\,\text{ns}$:n tarkkuudella. Vuonna 2012 ajanmittauksen valokuitukaapelin liitin todettiin huonosti kiinnitetyksi, ja uusissa mittauksissa neutriinojen nopeus ei ylittänyt valon nopeutta.

Tarkistus: $730\,\text{km} : 2{,}998 \cdot 10^{5}\,\text{km/s} = 2{,}435\,\text{ms}$; $60\,\text{ns} : 2{,}435\,\text{ms} = 0{,}00246\,\%$; vastaus ei muutu.

**Työmäärä:** pieni (lähdetarkistus mukaan).

---


# FY3–FY4

## 12. (osan kohta 1) Lämpöopin tehtävissä ei kerrota ainearvoja eikä sitä, mistä ne otetaan

**Missä:** `FY3/fy3-14/exercises/exercises.json:4–330` (15 tehtävää 23:sta, esim. L1-01, L1-05, L2-01, L3-01); sama luvuissa fy3-6, fy3-7 ja fy3-16. Näiden neljän luvun ratkaisuista 65 alkaa sanoilla "taulukosta $c = …$".

**Opiskelija ajattelee:** "Jääpala 0,050 kg sulaa, kuinka suuri lämpömäärä. Millä luvulla? Tehtävässä L1-09 käsketään hakea MAFY:sta, tässä ei sanota mitään." fy3-6-L1-01: "Valurautapannu. Taulukossa on rauta. Onko se sama?"

**Miksi haittaa:** Puhelimella arvo on kymmenien ruutujen päässä luvun taulukossa (`fy3-14/lesson.md:75`). MAFY:n arvo on eri (333 ja 2090, luvussa 334 ja 2100), joten oikein laskenut saa eri luvun kuin ratkaisu eikä tiedä miksi.

**Korjaus.** Lisää tehtäväosion johdantoon yksi virke. `FY3/fy3-14/inquiry.json:330`:

> nyt: "…taso 3 vaatii päättelyä: sulaako kaikki jää, vai jääkö jäätä?"
> uusi, lisätään perään: " Käytä näitä arvoja, ellei tehtävä anna muuta: veden $c_\text{v} = 4190\,\text{J/(kg}\cdot\text{K)}$, jään $c_\text{j} = 2100\,\text{J/(kg}\cdot\text{K)}$, jään ominaissulamislämpö $s = 334\,\text{kJ/kg}$."

Vastaava virke: `fy3-6/inquiry.json:300` (vesi 4190, jää 2100, alumiini 900, hiekka 800, rauta ja valurauta 450, kupari 385), `fy3-7/inquiry.json:318` (4190, $s = 334\,\text{kJ/kg}$, $r = 2260\,\text{kJ/kg}$), `fy3-16/inquiry.json:292` (kenttä `text` puuttuu, lisätään samoilla kolmella arvolla). Arvot on poimittu ratkaisuista.

**Työmäärä:** pieni (4 virkettä).

## 13. (osan kohta 2) "Etsi virhe": oikean vaihtoehdon tunnistaa siitä, että vain siinä on lasku

**Missä:** 13 FY3-lukua, esim. `FY3/fy3-12/inquiry.json:234`, `fy3-7:272`, `fy3-6:254`, `fy3-13:265`, `fy3-8:310`, `fy3-16:247` (myös fy3-1:277, fy3-2:289, fy3-4:278, fy3-5:274, fy3-10:383, fy3-11:303, fy3-14:280). Lisäksi vaihtoehto "Laskussa ei ole virhettä" on 18 kohdassa eikä kertaakaan oikea.

**Opiskelija ajattelee:** "Yksi vaihtoehto on kolme riviä ja siinä on valmis oikea tulos, muut ovat yhden rivin. Ja kysymys on 'Missä on virhe?', joten 'ei ole virhettä' ei voi olla oikein." Valinta syntyy lukematta laskua. FY3:n tutkimuksissa oikea vaihtoehto on pisin 64 kohdassa 116:sta.

**Korjaus.** Oikeaan vaihtoehtoon jää vain diagnoosi, korjattu lasku siirtyy palautteeseen. Esimerkit:

> `fy3-12:234` nyt: "Ulkolämpötila on $-10\,{}^\circ\text{C}$, joten $\Delta T = 20 - (-10) = 30\,\text{K}$ ja $P = 45\,\text{W}$."
> uusi: "Lämpötilaero on laskettu väärin: ulkolämpötilan miinusmerkki jäi pois." (palautteessa lasku on jo.)

> `fy3-7:272` nyt: "Kaava $Q = cm\Delta T$ koskee lämpenemistä. Olomuodon muutoksessa … $Q = sm = … \approx 66{,}8\,\text{kJ}$."
> uusi: "Kaava $Q = cm\Delta T$ koskee lämpenemistä, ei olomuodon muutosta." Palautteen loppuun: "Tässä $Q = sm = 334\,\text{kJ/kg} \cdot 0{,}20\,\text{kg} \approx 66{,}8\,\text{kJ}$."

"Laskussa ei ole virhettä" poistetaan (kolme vaihtoehtoa riittää, kuten fy4-9:n virhe-kohdassa) tai kysymys muutetaan muotoon "Onko laskussa virhe, ja jos on, missä?" ja kahdessa luvussa lasku tehdään oikeaksi. Tarkistus: $1{,}0 \cdot 1{,}5 \cdot 30 = 45\,\text{W}$; $334 \cdot 0{,}20 = 66{,}8\,\text{kJ}$.

**Työmäärä:** keskisuuri (13 kohtaa, kukin pieni; sisältömuutos, vaatii arviot).

## 14. (osan kohta 3) Kolmen opiskelijan selityksissä Bea on oikeassa 10 kertaa 12:sta, Aino ei koskaan

**Missä:** `FY3/fy3-2/inquiry.json:117`, `fy3-3:121`, `fy3-4:117`, `fy3-5:58`, `fy3-7:126`, `fy3-8:121`, `fy3-9:125`, `fy3-11:166`, `fy3-12:58` ja `:82`; Cem oikeassa `fy3-15:86` ja `fy3-16:63`.

**Opiskelija ajattelee:** kolmannessa luvussa "Bea taas". Ennuste on luvun tärkein ajattelukohta, ja se muuttuu nimen valitsemiseksi. Vaihtoehtojen sekoitus ei auta, koska nimi kulkee tekstin mukana.

**Korjaus.** Vaihda nimet keskenään (teksti ja palautteen mahdollinen nimiviittaus): Aino ↔ Bea kohdissa fy3-2:117, fy3-4:117, fy3-8:121 ja fy3-12:82; Cem ↔ Bea kohdissa fy3-3:121 ja fy3-9:125. Tulos: Aino 4, Bea 4, Cem 4.

**Työmäärä:** pieni (6 kohtaa; sisältömuutos).

## 15. (osan kohta 4) Epävarmuuden tarkistuskysymyksen väärät vaihtoehdot ovat vitsejä

**Missä:** `FY3/fy3-13/inquiry.json:325–338` (tarkistus-1).

**Opiskelija ajattelee:** "'Mittauksessa tehtiin 18 virhettä', 'Tulos on varmasti oikein, koska 18 on pieni'. Ei kukaan valitse näitä." Oikea on 131 merkkiä, muut alle 55. Kysymys ei mittaa luvun kolmatta tavoitetta (epävarmuuden tulkinta).

**Korjaus.** Uudet vaihtoehdot:

> oikea: "Mittauksiin sopivat suorat osuvat nollapaineeseen välillä $-294\,{}^\circ\text{C}$ … $-258\,{}^\circ\text{C}$."
> "Jokainen mitattu lämpötila voi olla $18\,{}^\circ\text{C}$ pielessä." Palaute: "Lämpötilat ja paineet mitattiin paljon tarkemmin. $18\,{}^\circ\text{C}$ on ekstrapoloidun nollakohdan epävarmuus: pieni ero suoran kaltevuudessa kasvaa pitkällä jatkeella."
> "Tulos poikkeaa oikeasta arvosta $-273{,}15\,{}^\circ\text{C}$ juuri $18\,{}^\circ\text{C}$." Palaute: "Ero on vain noin $3\,{}^\circ\text{C}$. Epävarmuus ei kerro eroa oikeaan arvoon, vaan välin, jolle sopivat suorat osuvat."
> "Nollapiste on joko $-294\,{}^\circ\text{C}$ tai $-258\,{}^\circ\text{C}$, ei niiden välissä." Palaute: "Ääriviivat rajaavat välin. Paras arvio on sen keskellä, ja kaikki välin arvot sopivat mittauksiin."

Tarkistus: $-276 \pm 18$ antaa $-294$ ja $-258$; $276 - 273{,}15 \approx 3$.

**Työmäärä:** pieni.

## 16. (osan kohta 5) Ydintehtävä vaatii puolisuunnikassumman, jota luku ei näytä, ja ratkaisu hyppää sen yli

**Missä:** `FY4/fy4-9/exercises/exercises.json:243` (L2-07, ydintehtävä; sama L3-04 `:400`), ratkaisu `solutions.md:175–176`.

**Opiskelija ajattelee:** "Määritä pinta-ala puolisuunnikkaiden summana. Luvussa oli kolmio ja suorakulmio. Ratkaisussa lukee 'summa on $\Delta t$ kertaa sisäpisteiden voimien summa'. Miksi?" Sanaa puolisuunnikas ei ole luvun fy4-9 tekstissä eikä tutkimuksessa.

**Korjaus.** Tehtävän tekstiin virkkeen "…puolisuunnikkaiden summana." perään: "Yhden puolisuunnikkaan pinta-ala on $\tfrac{1}{2}(F_1 + F_2)\,\Delta t$, missä $F_1$ ja $F_2$ ovat vierekkäiset lukemat." Ratkaisun riville 175, ennen virkettä "Päätepisteissä $F = 0$…":

> "Ensimmäinen on $\tfrac{1}{2}(0 + 11{,}0)\,\text{N} \cdot 0{,}010\,\text{s} = 0{,}055\,\text{N}\cdot\text{s}$ ja toinen $\tfrac{1}{2}(11{,}0 + 26{,}0)\,\text{N} \cdot 0{,}010\,\text{s} = 0{,}185\,\text{N}\cdot\text{s}$. Jokainen sisäpiste on mukana kahdessa puolisuunnikkaassa puolikkaana, eli yhteensä kerran."

Tarkistus: $0{,}055 + 0{,}185 + 0{,}3125 + 0{,}3575 + 0{,}3025 + 0{,}1775 + 0{,}050 = 1{,}44\,\text{N}\cdot\text{s}$; $1{,}44 : 0{,}50 = 2{,}88\,\text{m/s}$.

**Työmäärä:** pieni.

## 17. (osan kohta 6) Vaikeimman jäätehtävän ratkaisussa on selittämätön $N$ ja puuttuva välivaihe

**Missä:** `FY3/fy3-14/exercises/solutions.md:158–160` (L3-03, kaikki vesi jäätyy). Luku lupaa (`lesson.md:147`), että tapaus "ratkaistaan tason 3 tehtävässä", joten ratkaisu on sen ainoa opetus.

**Opiskelija ajattelee:** "$N = c_\text{v} m_\text{v} \Delta T_\text{v} + …$ ja heti perään $N = c_\text{j}(m_\text{j} + m_\text{v})T$. Mikä $N$? Tukivoima? Mihin $-c_\text{j} m_\text{v} T$ katosi?"

**Korjaus.** Korvaa kaksi $N$-riviä ja viimeinen rivi:

> `c_\text{v} m_\text{v} \Delta T_\text{v} + s m_\text{v} - c_\text{j} m_\text{v} T &= c_\text{j} m_\text{j} T - c_\text{j} m_\text{j} T_\text{j} \\`
> `c_\text{v} m_\text{v} \Delta T_\text{v} + s m_\text{v} + c_\text{j} m_\text{j} T_\text{j} &= c_\text{j} (m_\text{j} + m_\text{v})\,T \\`
> `T &= \dfrac{c_\text{v} m_\text{v} \Delta T_\text{v} + s m_\text{v} + c_\text{j} m_\text{j} T_\text{j}}{c_\text{j} (m_\text{j} + m_\text{v})}`

ja väliin sanat "Siirretään $T$:n termit oikealle ja muut vasemmalle:". Tarkistus: $4190 + 33\,400 - 42\,000 = -4410\,\text{J}$; $-4410 : 1260 = -3{,}5\,{}^\circ\text{C}$. Sama $N$ on rivillä 268.

**Työmäärä:** pieni.

## 18. (osan kohta 7) Luvun fy3-1 lähtölippu mittaa vain jousen venymää

**Missä:** `FY3/fy3-1/exit-ticket.json:3` (ainoa kysymys). Luvun tavoitteista kaksi kolmesta on paino ja massa.

**Opiskelija ajattelee:** "Osasin verrannon, luku on hallussa." Painon ja massan ero, luvun otsikon asia, jää tarkistamatta.

**Korjaus.** Lisää toinen kysymys:

> "q": "Astronautin massa on $80\,\text{kg}$. Mikä on hänen massansa ja painonsa Kuussa, kun $g_\text{Kuu} = 1{,}62\,\text{m/s}^2$?"
> "a": "Massa on sama kuin Maassa, $80\,\text{kg}$, koska se ei riipu paikasta. Paino on $G = mg_\text{Kuu} = 80\,\text{kg} \cdot 1{,}62\,\text{m/s}^2 \approx 130\,\text{N}$. Maassa se olisi noin $780\,\text{N}$."

Tarkistus: $129{,}6\,\text{N}$; $784{,}8\,\text{N}$.

**Työmäärä:** pieni.

## 19. (osan kohta 8) Tason 2 ensimmäinen tehtävä on tason 1 ensimmäinen uudestaan

**Missä:** `FY4/fy4-14/exercises/exercises.json:164` (L2-01) ja `:4` (L1-01): molemmissa kappale putoaa rajanopeudella ja kysytään ilmanvastus, eli $F_\text{v} = mg$. Ero on gramma–kilogramma-muunnos.

**Opiskelija ajattelee:** "Tämän tein jo. Onko tässä koukku?" Ei ole.

**Korjaus.**

> uusi: "Sulkapallo, jonka massa on $5{,}10\,\text{g}$, putoaa. Eräällä hetkellä ilmanvastus on $60{,}0\,\%$ pallon painosta. Kuinka suuri on pallon kiihtyvyys tällä hetkellä?" Vastaus $3{,}92\,\text{m/s}^2$.

Uutta: massa supistuu, $a = (mg - 0{,}600\,mg) : m = 0{,}400\,g$. Tarkistus: $0{,}400 \cdot 9{,}81 = 3{,}924$.

**Työmäärä:** pieni (teksti, ratkaisu, `answers.py`).

## 20. (osan kohta 9) Viisi peräkkäistä tehtävää, joissa $\Delta U$ on valmiiksi ratkaistuna

**Missä:** `FY3/fy3-5/exercises/exercises.json:4–37` (L1-01…L1-05). Jokaisen ratkaisussa lukee "kysytty $\Delta U$ on jo yhtälön vasemmalla puolella"; L1-03 ja L1-05 ovat sama etumerkkitapaus ($Q > 0$, $W < 0$).

**Opiskelija ajattelee:** kolmannen jälkeen laskee yhteen lukematta tilannetta. Ensimmäinen tehtävä, jossa pitää ratkaista $Q$, on kuvaajatehtävä L2-01, jossa tulee samalla uusi asia (työ pinta-alana).

**Korjaus.** L1-05 (`:37`):

> uusi: "Polkupyörän renkaasta päästetään ilmaa venttiilin kautta. Ulos purkautuva ilma laajenee ja tekee ympäristöön työn $85\,\text{J}$, ja sen sisäenergia pienenee $70\,\text{J}$. Kuinka suuri lämpömäärä ilmaan siirtyy? Anna vastaus etumerkkeineen." Vastaus $+15\,\text{J}$.

Tarkistus: $Q = \Delta U - W = -70 - (-85) = +15\,\text{J}$ (samat luvut kuin nyt, eri tuntematon).

**Työmäärä:** pieni.

## 21. (osan kohta 10) Kolmas vihje kertoo vastauksen

**Missä:** `FY4/fy4-6/inquiry.json:271` (Tutki, liukukitkakerroin keskiarvona; vastaus 0,3504, toleranssi 3 %).

**Opiskelija ajattelee:** "Vihjeessä lukee $\approx 0{,}35$. Kirjoitan sen." Kelpaa, ja kolme muuta riviä jää laskematta.

**Korjaus.**

> nyt: "…$\mu = \dfrac{1{,}7\,\text{N}}{0{,}50\,\text{kg}\cdot 9{,}81\,\text{m/s}^2} \approx 0{,}35$. Laske kaikki neljä ja niiden keskiarvo."
> uusi: "…$\mu = \dfrac{1{,}7\,\text{N}}{0{,}50\,\text{kg}\cdot 9{,}81\,\text{m/s}^2}$. Laske samoin kaikki neljä riviä ja niiden keskiarvo."

Koneellinen haku 100 numeerisesta kohdasta ei löytänyt muita vihjeitä, joissa vastaus näkyy.

**Työmäärä:** hyvin pieni.

## 22. (osan kohta 11) Oikein laskettu 221 N, vastauksena 230 N

**Missä:** `FY4/fy4-6/exercises/exercises.json:79–88` (L1-07), `solutions.md:255`.

**Opiskelija ajattelee:** "$0{,}45 \cdot 50 \cdot 9{,}81 = 220{,}7$. Vastaus 230? Missä mokasin?" Ratkaisu pyöristää "turvalliseen suuntaan" kahteen numeroon, jolloin tulos kasvaa 4 %. Tason 1 tehtävässä se näyttää laskuvirheeltä.

**Korjaus.** Anna lähtöarvot kolmella numerolla:

> uusi: "…levossa $50{,}0\,\text{kg}$:n laatikko. … lepokitkakerroin on $0{,}450$. …" Vastaus $221\,\text{N}$, toleranssi takaisin 0,02.

Tarkistus: $0{,}450 \cdot 50{,}0 \cdot 9{,}81 = 220{,}7 \to 221\,\text{N}$, ylöspäin pyöristys ei muuta lukua.

**Työmäärä:** pieni.

## 23. (osan kohta 12) Lähtölipun kysymykseen ei voi vastata ilman taulukkoa

**Missä:** `FY3/fy3-6/exit-ticket.json:7` ("Kilo vettä ja kilo rautaa… suunnilleen kuinka moninkertaisesti?").

**Opiskelija ajattelee:** "Rauta, se on selvä. Mutta moninkertaisesti? En muista raudan arvoa." Vastaus käyttää arvoa 450, jota kysymys ei anna.

**Korjaus.** Kysymyksen loppuun: "($c_\text{vesi} = 4190$ ja $c_\text{rauta} = 450\,\text{J/(kg}\cdot\text{K)}$)". Tarkistus: $4190 : 450 \approx 9{,}3$.

**Työmäärä:** hyvin pieni.

---


# FY3–FY4, lisää

## 24. (osan kohta 1) Sovella-tehtävät eivät anna vakioita, vaikka koe antaa

**Missä:** `FY3/sovella/tasks.json:2` (johdanto), tehtävät s1 b (`:36`), s2 c (`:209`), s3; `FY4/sovella/tasks.json:2`.

**Opiskelija ajattelee:** "Kuinka paljon vettä höyrystyy 20 minuutissa. Millä höyrystymislämmöllä? Kokeen alussa luki, että arvot annetaan. Tässä ei lue mitään." Ratkaisu käyttää arvoja $c = 4190$, $r = 2260\,\text{kJ/kg}$, $\rho = 1000\,\text{kg/m}^3$ ja $g = 9{,}81$; tehtävissä niitä ei ole yhtään.

**Miksi haittaa:** Sovella on itsenäinen osio moduulin lopussa, eikä sen sivulla ole luvun taulukkoa. Sama aukko kuin `LISTA.md`:n kohdassa 1, eri paikassa.

**Korjaus.** Johdannon loppuun:

> FY3: " Käytä arvoja: veden ominaislämpökapasiteetti $4190\,\text{J/(kg}\cdot\text{K)}$, veden ominaishöyrystymislämpö $2260\,\text{kJ/kg}$, veden tiheys $1000\,\text{kg/m}^3$ ja $g = 9{,}81\,\text{m/s}^2$."
> FY4: " Käytä putoamiskiihtyvyytenä arvoa $g = 9{,}81\,\text{m/s}^2$." (sama virke kuin kokeessa)

Tarkistus näillä arvoilla: s2 c $0{,}80 \cdot 300\,\text{W} \cdot 1200\,\text{s} : 2260\,\text{kJ/kg} = 0{,}127\,\text{kg}$; s3 a $p = 101 + 147{,}2 = 248{,}2\,\text{kPa}$ ja $V = 10{,}3\,\text{cm}^3$.

**Työmäärä:** hyvin pieni.

## 25. (osan kohta 2) Kahden kalorimetritehtävän ratkaisussa on apukirjaimet $K$ ja $N$ ja viittaus hakasulkeisiin, joita ei ole

**Missä:** `FY3/fy3-14/exercises/solutions.md:111–116` (L2-04) ja `:267–270` (L3-04). (L3-03 on `LISTA.md`:n kohta 6; haun mukaan ilmiö rajoittuu tähän lukuun.)

**Opiskelija ajattelee:** "$K = m_\text{v}(T_\text{v} - T) - m_\text{j} T$. Mikä $K$? Seuraavalla rivillä yksikkö on $\text{kg}\cdot\text{K}$, onko se sama K? Ja 'hakasulkeiden lauseke': missä hakasulkeet?"

**Miksi haittaa:** L2-04 on luvun ainoa tehtävä, jossa $s$ ratkaistaan mittauksesta, ja kokeen tehtävä k6 kysyy samaa. Kirjain $K$ on samalla rivillä myös kelvin.

**Korjaus.** L2-04, rivit 111–113 pois ja tilalle:

> `s &= \dfrac{c_\text{v}\,\bigl[\,m_\text{v} (T_\text{v} - T) - m_\text{j} T\,\bigr]}{m_\text{j}}`

Silloin rivin 116 "Hakasulkeiden lauseke on…" pitää paikkansa. L3-04, rivit 267–270 pois ja tilalle:

> `s &= \dfrac{c_\text{v}\,\bigl[\,m_\text{v} (T_\text{v} - T) - m_\text{j} T\,\bigr] - c_\text{j} m_\text{j} \Delta T_\text{j}}{m_\text{j}}`

Jos rivi ei mahdu 360 px:n leveyteen, osoittaja ja nimittäjä kirjoitetaan sanoin nimettyinä ("osoittaja", "nimittäjä"), ei kirjaimina. Tarkistus L2-04: $0{,}200 \cdot 21{,}9 - 0{,}0500 \cdot 8{,}1 = 3{,}975\,\text{kg}\cdot\text{K}$; $4190 \cdot 3{,}975 : 0{,}0500 = 333\,\text{kJ/kg}$.

**Työmäärä:** pieni (uudelleenrivitys; visuaalinen tarkistus 360 px).

## 26. (osan kohta 3) Kuudessa voimatehtävässä vastaus on tehtävässä annettu luku

**Missä:** `FY4/fy4-3/exercises/exercises.json:4` (L1-01: 18 N → 18 N), `:12` (L1-02: 850 → 850), `:20` (L1-03: 90 → 90), `:106` (L1-08: 38 → 38), `:136` (L2-02: 65 → 65), L2-05 (4,8 → 4,8).

**Opiskelija ajattelee:** "Kirjoitan saman luvun. Oikein." Laatikko hyväksyy vastauksen riippumatta siitä, ajatteliko opiskelija Newtonin I vai III lakia, ja juuri niiden erottaminen on luvun tavoite. L1-01 on I lain tehtävä, L1-03 III lain tehtävä, ja ne näyttävät samalta.

**Korjaus.** Lisää kenttä `reason_prompt` ja `reasons` (sama rakenne kuin tehtävässä fy4-9-L2-10). L1-03:

> "reason_prompt": "Mikä laki perustelee vastauksen?"
> oikea: "Newtonin III laki: luistelijan voima laitaan ja laidan voima luistelijaan kuuluvat samaan vuorovaikutukseen." Palaute: "Oikein. Voimat ovat yhtä suuret, vaikka luistelija lähtisi liukumaan."
> "Newtonin I laki: luistelija on levossa, joten häneen vaikuttavat voimat kumoavat toisensa." Palaute: "Nämä kaksi voimaa vaikuttavat eri kappaleisiin, laitaan ja luistelijaan, joten ne eivät voi kumota toisiaan."
> "Newtonin II laki: voima on massa kertaa kiihtyvyys." Palaute: "Massaa ja kiihtyvyyttä ei tarvita. Vastavoima on aina yhtä suuri kuin voima."

L1-01:een samat kolme vaihtoehtoa, oikeana I laki ("Lamppu on levossa, joten jännitysvoima ja paino kumoavat toisensa; molemmat vaikuttavat lamppuun") ja III lain palautteena "Painon vastavoima on lampun voima Maahan, ei johdon voima."

**Työmäärä:** pieni–keskisuuri (2–4 tehtävää; sisältömuutos).

## 27. (osan kohta 4) Kymmenestä perustehtävästä kuusi on sama muunnos ±273

**Missä:** `FY3/fy3-3/exercises/exercises.json:4, 12, 20, 36, 75, 144` (L1-01, -02, -03, -05, -07, -10).

**Opiskelija ajattelee:** "Taas lisätään tai vähennetään 273." Luvun kolme tavoitetta (systeemi, tilanmuuttujat, mikromalli) saavat tasolla 1 kolme tehtävää, muunnos kuusi.

**Korjaus.** Pidä L1-01, L1-02 ja L1-10. Vaihda L1-03 ja L1-05 mikromalliin:

> L1-03 uusi (monivalinta): "Kaasua lämmitetään suljetussa jäykässä astiassa $300\,\text{K}$:stä $600\,\text{K}$:iin. Mitä hiukkasten keskimääräiselle liike-energialle tapahtuu?" Oikea: "Se kaksinkertaistuu, koska se on verrannollinen kelvinlämpötilaan." Väärät: "Se pysyy samana, koska hiukkasia on yhtä monta." / "Se nelinkertaistuu, koska hiukkaset liikkuvat kaksi kertaa nopeammin." / "Sitä ei voi päätellä ilman painetta."
> L1-05 uusi (numeerinen): "Kaasun lämpötila nousee $27\,{}^\circ\text{C}$:sta $327\,{}^\circ\text{C}$:seen. Kuinka moninkertaiseksi hiukkasten keskimääräinen liike-energia kasvaa?" Vastaus 2,0.

Tarkistus: $600{,}15 : 300{,}15 = 2{,}00$ (celsiuslukujen suhde 12 on tehtävän ansa).

**Työmäärä:** pieni.

## 28. (osan kohta 5) Kuusi kertaa $G = mg$, ja tason 2 tehtävä on tason 1 tehtävä grammoina

**Missä:** `FY3/fy3-1/exercises/exercises.json:4, 20, 37, 107, 151` (L1-01, -03, -05, -08, -10) ja `:173` (L2-02: kananmuna 60 g, paino Maassa).

**Opiskelija ajattelee:** L2-02:n kohdalla "tämä oli jo, L1-08:ssa oli tonnit, nyt grammat". Tasolta 2 odottaa kahta vaihetta.

**Korjaus.** L2-02:

> uusi: "Kananmunan massa on $60\,\text{g}$. Kuinka monta kananmunaa painaa Kuussa ($g = 1{,}62\,\text{m/s}^2$) yhtä paljon kuin yksi kananmuna Maassa?" Vastaus 6,1.

Tarkistus: $9{,}81 : 1{,}62 = 6{,}06$; massa supistuu, mikä on tehtävän oivallus. L1-05 (Jupiter) voi jäädä; L1-08 ja L1-10 erottuvat yksikkömuunnoksella ja taulukkohaulla.

**Työmäärä:** pieni.

## 29. (osan kohta 6) Rivitarkistuksissa virhe on kolmessa neljästä viimeisellä rivillä, eikä "ei virhettä" ole koskaan oikein

**Missä:** `FY3/fy3-10/exercises/exercises.json:307` (L2-08, rivi 4), `FY3/fy3-6/…:275` (L2-08, rivi 4), `FY4/fy4-4/…:256` (L2-08, rivi 4), `FY4/fy4-10/…:232` (L2-08, rivi 3).

**Opiskelija ajattelee:** toisella kerralla "se on taas viimeinen rivi". Rivejä ei tarvitse tarkistaa järjestyksessä, mikä on tehtävätyypin koko tarkoitus.

**Korjaus.** Siirrä virhe aikaisemmalle riville kahdessa tehtävässä. fy4-4-L2-08: tee rivistä 2 virheellinen ja korjaa rivi 4:

> rivi 2 uusi: "$\Sigma F = 45\,\text{N} + 9{,}0\,\text{N}$, eli $\Sigma F = 54\,\text{N}$."
> rivi 4 uusi: "$a = \dfrac{\Sigma F}{m}$, eli $a = \dfrac{54\,\text{N}}{18\,\text{kg}} = 3{,}0\,\text{m/s}^2$."

Oikea vaihtoehto on silloin rivi 2 (kitka on vähennettävä: oikea $a = 36 : 18 = 2{,}0\,\text{m/s}^2$); rivi 3 jää tarpeettomaksi mutta oikeaksi laskuksi, kuten nytkin. Lisäksi yhdessä neljästä (esim. fy3-6-L2-08) lasku tehdään kokonaan oikeaksi, jolloin "Laskussa ei ole virhettä" on kerran oikea vastaus: rivi 4 muotoon "$Q$ on negatiivinen, joten levy luovuttaa ympäristöön $243\,\text{kJ}$." Tarkistus: $450 \cdot 3{,}0 \cdot (-180) = -243\,000\,\text{J}$.

**Työmäärä:** pieni (2 tehtävää, ratkaisut ja `answers.py`; sisältömuutos).

---


# FY5–FY6

## 30. (osan kohta 1) Suuruusluokkatehtävä rankaisee oikein laskenutta (3 tehtävää)

- `FY5/fy5-3/exercises/exercises.json:161` ja `:165` (L1-12, Maan pyöriminen)
- `FY6/fy6-1/exercises/exercises.json:171` (L1-10, elektronien määrä)
- `FY6/fy6-13/exercises/exercises.json:186` (L1-11, salaman energia)
- lisäksi `FY6/fy6-10/exercises/exercises.json:348` (L2-11): oikea palaute ei perustele

**Opiskelija ajattelee:** "Sain 460 m/s. Se on satoja, siis 10². Palaute sanoo, että unohdin 2π:n ja sain 74 m/s. En
unohtanut. Mikä meni vikaan?" Sama fy6-1:ssä (6,2·10¹⁶ → valitsee 10¹⁶, palaute: "tämä vastaa virtaa 1,0 mA") ja
fy6-13:ssa (4,5 J → valitsee 10⁰ J, palaute: "100 µF on muunnettu väärin").

**Miksi haittaa:** Lasku on oikein, mutta palaute väittää toista virhettä. Sääntö "kerroin yli 3 pyöristyy ylöspäin"
on opetettu vain FY1:n luvussa Suureet ja yksiköt. Opiskelija alkaa etsiä virhettä, jota ei ole.

**Korjaus (fy5-3:161), nyt:** "Virhe: ratanopeudeksi on laskettu säde jaettuna ajalla, jolloin $2\pi$ unohtuu: $v \approx 74\,\text{m/s}$. Matka yhdellä kierroksella on kehä $2\pi r$, ei säde."
**Uusi:** "Jos sait noin $460\,\text{m/s}$, lasku on oikein, mutta suuruusluokka on $10^{3}\,\text{m/s}$: kerroin $4{,}6$ on yli $3$, joten pyöristetään ylöspäin seuraavaan kymmenen potenssiin. Jos sait noin $74\,\text{m/s}$, jaoit säteen ajalla ja $2\pi$ unohtui: matka yhdellä kierroksella on kehä $2\pi r$."

**fy5-3:165, nyt:** "… nopeus on noin $4{,}6\cdot10^{2}\,\text{m/s}$ eli satoja metrejä sekunnissa, lähempänä tuhatta."
**Uusi:** "… nopeus on noin $4{,}6\cdot10^{2}\,\text{m/s}$. Kerroin $4{,}6$ on yli $3$, joten suuruusluokka on $10^{3}\,\text{m/s}$."

**fy6-1:171, uusi alku:** "Jos sait $N = 6{,}2\cdot10^{16}$, lasku on oikein, mutta kerroin $6{,}2$ on yli $3$, joten suuruusluokka on $10^{17}$. Jos sait $6{,}2\cdot10^{15}$, käytit virtaa $1{,}0\,\text{mA}$: virta on $10\,\text{mA} = 0{,}010\,\text{A}$."

**fy6-13:186, uusi alku:** "Jos sait $4{,}5\,\text{J}$, lasku on oikein, mutta kerroin $4{,}5$ on yli $3$, joten suuruusluokka on $10^{1}\,\text{J}$. Jos sait $0{,}45\,\text{J}$, muunsit kapasitanssin väärin: $100\,\mu\text{F} = 10^{-4}\,\text{F}$."

**fy6-10:348, lisää loppuun:** "Kerroin $8{,}2$ on yli $3$, joten pyöristetään ylöspäin." (Malli on jo `fy6-11/exercises/solutions.md:73`.)

**Työmäärä:** pieni, viisi palautevirkettä. Kannattaa hakea samalla muutkin suuruusluokkatehtävät, joissa oikean laskun kerroin on 3–10.

## 31. (osan kohta 2) Viisi selittämätöntä vaihtovirtatermiä kahdessa virkkeessä (3 lukua)

- `FY6/fy6-7/lesson.md:79`, `FY6/fy6-15/lesson.md:138`, `FY6/fy6-16/lesson.md:186`
- tehtävässä: `FY6/fy6-15/exercises/exercises.json:281` (L2-09 b: "kun tehokerroin oletetaan yhdeksi")
- ratkaisuissa: `fy6-7/exercises/solutions.md:24`, `fy6-15/exercises/solutions.md:4` ja `:174`, `fy6-16/exercises/solutions.md:14`

**Opiskelija ajattelee:** "Tehollinen arvo, samanvaiheiset, tehokerroin, pätöteho, vaihe-ero. En tiedä yhtäkään. Pitääkö nämä osata kokeessa?"

**Miksi haittaa:** Mitään näistä ei selitetä eikä tarvita yhdessäkään tehtävässä. Kappale katkaisee lukemisen juuri siinä, missä pitäisi oppia $I = P : U$.

**Korjaus (fy6-7:79), nyt:** "Se on vaihtojännitteen tehollinen arvo. Tässä luvussa tarkastellaan yksinkertaistettuja sähköpiirejä, joissa virta ja jännite ovat samanvaiheiset, kuten lämmittävissä laitteissa, tai tehokerroin oletetaan likimain yhdeksi. Silloin laitteen pätöteho lasketaan samoin kuin tasajännitteellä: $P = UI$. Yleisesti vaihtovirtapiirin pätöteho riippuu myös jännitteen ja virran vaihe-erosta."
**Uusi:** "Se on vaihtojännitettä. Lämmittävissä laitteissa, kuten vedenkeittimessä ja kiukaassa, teho lasketaan tällä arvolla samoin kuin tasajännitteellä: $P = UI$. Moottoreissa ja elektroniikassa lasku on mutkikkaampi, eikä sitä käsitellä tässä kurssissa."

Sama korvaus kohtiin fy6-15:138 ja fy6-16:186. Tehtävä fy6-15 L2-09 b: "… kun tehokerroin oletetaan yhdeksi" → "… kun teho lasketaan kuten tasajännitteellä, $P = UI$". Ratkaisuista sana "tehollinen arvo" ja "tehokerroin" pois samalla tavalla.

**Työmäärä:** pieni–keskisuuri (kolme kappaletta, yksi tehtävä, neljä ratkaisuriviä). Tarkistettava tieteen arvioijalla, koska lause on alun perin lisätty tarkkuuden vuoksi.

## 32. (osan kohta 3) Ratkaisu käyttää pienimmän neliösumman kaavaa, jota ei ole opetettu

- `FY6/fy6-10/exercises/solutions.md:157–159` (L2-05), `FY6/fy6-12/exercises/solutions.md:164–167` (L2-05), `FY6/fy6-15/exercises/solutions.md:265–268` (L3-04)

**Opiskelija ajattelee:** "Piirsin pisteet ja suoran viivoittimella. Ratkaisussa lukee 'kulmakerrointa ei lueta kahdesta pisteestä, vaan $s = \sum xy : \sum x^2$'. Mistä tuo tulee? Teinkö väärin?"

**Miksi haittaa:** Kaavaa ei johdeta eikä mainita missään luvussa. Tehtävä pyytää sovittamaan suoran, ja ratkaisu kieltää juuri sen tavan, jonka opiskelija osaa. Muualla (esim. `fy6-13/exercises/solutions.md:176`, `fy5-4/exercises/solutions.md:194`) ratkaisu lukee pisteen suoralta ja mainitsee sovituksen vain tarkistuksena.

**Korjaus (fy6-10:157–159), nyt:** "Kulmakerrointa ei lueta kahdesta piirretyn suoran pisteestä, vaan se on pienimmän neliösumman sovitus origon kautta: $s = \sum xy : \sum x^2$, missä $x = 1 : r^2$ ja $y = F$. Tulos on $s = 5{,}50 \cdot 10^{-6}\,\text{N} \cdot \text{m}^2$."
**Uusi:** "Kulmakerroin luetaan sovitetulta suoralta kaukana origosta olevasta pisteestä, esimerkiksi $(2000\,\text{m}^{-2};\ 11{,}0\,\text{mN})$: $s = 11{,}0 \cdot 10^{-3}\,\text{N} : 2000\,\text{m}^{-2} = 5{,}5 \cdot 10^{-6}\,\text{N} \cdot \text{m}^2$. Laskimen tai taulukkolaskennan origon kautta kulkeva sovitus antaa saman, $5{,}50 \cdot 10^{-6}\,\text{N} \cdot \text{m}^2$."

**fy6-12:164, uusi:** "Piirretyltä suoralta luetaan piste, esimerkiksi $(5{,}0\,\text{cm};\ 25{,}1\,\text{V})$, jolloin $k = 25{,}1\,\text{V} : 5{,}0\,\text{cm} = 5{,}02\,\text{V/cm}$. Laskimen sovitus antaa $5{,}013\,\text{V/cm}$." (Summalasku rivillä 167 pois tai otsikon "Laskimella" alle.)

**fy6-15:265, uusi:** "Kulmakerroin luetaan sovitetulta suoralta, esimerkiksi pisteestä $(100\,\text{W};\ 29{,}7\,\text{K})$: $k = 29{,}7\,\text{K} : 100\,\text{W} \approx 0{,}30\,\text{K/W}$. Laskimen sovitus antaa $0{,}2974\,\text{K/W}$."

**Työmäärä:** pieni (kolme ratkaisua). Luvut tarkistin: vastaukset pysyvät toleranssissa.

## 33. (osan kohta 4) Eksponenttiyhtälö ratkaistaan ilman selitystä

- `FY5/fy5-16/exercises/solutions.md:217–219` (L3-04 b)

**Opiskelija ajattelee:** "$2^{\Delta L/3} \ge 3{,}375$, ja seuraavalla rivillä on $\lg 3{,}375 : \lg 2$. Miten siihen päästiin?"

**Miksi haittaa:** Luvun teksti ratkaisee vain $2^n = 4$ päättelemällä. Luku Äänen voimakkuus opettaa $\lg$:n määritelmän, ei sääntöä $\lg(2^x) = x \lg 2$. Ratkaisu sanoo mitä, ei miksi.

**Korjaus, nyt:**
`2^{ΔL/(3 dB)} ≥ 3,375` → `ΔL ≥ 3 dB · lg 3,375 / lg 2`
**Uusi (väliin yksi rivi ja yksi virke):** "Tuntematon on eksponentissa, joten otetaan molemmista puolista $\lg$. Koska $\lg(2^x) = x \cdot \lg 2$, saadaan $\dfrac{\Delta L}{3\,\text{dB}} \cdot \lg 2 \ge \lg 3{,}375$."

**Työmäärä:** hyvin pieni.

## 34. (osan kohta 5) Sama suure kahdella nimellä, ensimmäinen ilman selitystä

- `FY6/fy6-11/exercises/exercises.json:117` (L1-09): "Hae ilman läpilyöntikestävyys MAFY-taulukosta"
- `FY6/fy6-13/lesson.md:90` ja `FY6/fy6-15/lesson.md:110`: "läpilyöntilujuus"

**Opiskelija ajattelee:** "Mikä on läpilyöntikestävyys? Luvussa ei puhuttu siitä." Kaksi lukua myöhemmin: "Onko läpilyöntilujuus eri asia?"

**Miksi haittaa:** Luku Homogeeninen sähkökenttä ei mainitse läpilyöntiä lainkaan, joten L1-tehtävää ei voi aloittaa. Selitys tulee vasta seuraavassa tehtävässä (L1-10).

**Korjaus (fy6-11:117), nyt:** "… ja niiden välillä on homogeeninen sähkökenttä. Hae ilman läpilyöntikestävyys MAFY-taulukosta (mafytaulukot.fi)."
**Uusi:** "… ja niiden välillä on homogeeninen sähkökenttä. Ilma eristää vain tiettyyn sähkökentän voimakkuuteen asti: kun raja ylittyy, ilmaan syntyy kipinä. Rajaa kutsutaan läpilyöntikestävyydeksi. Hae ilman läpilyöntikestävyys MAFY-taulukosta (mafytaulukot.fi)."

**fy6-13:90, nyt:** "ylittää eristeen **läpilyöntilujuuden** $E_\text{max}$" → **uusi:** "ylittää eristeen **läpilyöntilujuuden** $E_\text{max}$ (MAFY-taulukossa läpilyöntikestävyys)".

**Työmäärä:** hyvin pieni.

## 35. (osan kohta 6) Ohmi ja MΩ ennen kuin yksikkö on nimetty

- `FY6/fy6-2/lesson.md:62`; myös `fy6-2/inquiry.json:90` ja `:117`; tehtävät `fy6-2/exercises/exercises.json:348` (L3-04) ja `:360` (L3-05)

**Opiskelija ajattelee:** "$10\,\text{M}\Omega$. Mikä on Ω, ja mikä M?"

**Miksi haittaa:** Resistanssin yksikkö nimetään vasta seuraavassa luvussa, mutta tässä luvussa sillä jo lasketaan.

**Korjaus, nyt:** "… kuinka voimakkaasti se vastustaa sähkövirtaa; suure tarkennetaan luvussa *Resistanssi ja Ohmin laki*."
**Uusi:** "… kuinka voimakkaasti se vastustaa sähkövirtaa. Sen yksikkö on ohmi ($\Omega$), ja $1\,\text{M}\Omega = 1\,000\,000\,\Omega$. Suure tarkennetaan luvussa *Resistanssi ja Ohmin laki*."

**Työmäärä:** hyvin pieni.

## 36. (osan kohta 7) Sovella-tehtävässä E on kolme eri suuretta

- `FY6/sovella/tasks.json:457`, `:478`, `:499`, `:504` ja `FY6/sovella/solutions.md:267–283` (fy6-s4, kameran salama)

**Opiskelija ajattelee:** "Luvussa Kondensaattori ja sen energia sanottiin, että energia on $W$, koska $E$ on kentän voimakkuus. Nyt kondensaattorin energia on $E$. Tehtävässä 1 $E$ oli lähdejännite ja tehtävässä 3 kentän voimakkuus."

**Miksi haittaa:** Tunnuksen merkitys vaihtuu kolmesti saman tehtäväsarjan sisällä, ja viimeinen on ristiriidassa luvun oman sopimuksen kanssa (`fy6-13/lesson.md:172`). Koe (`FY6/koe`) käyttää johdonmukaisesti $W$:tä.

**Korjaus, nyt:** "Kondensaattorin energia $E = \dfrac{1}{2} C U^2$." → **uusi:** "Kondensaattorin energia $W = \dfrac{1}{2} C U^2$." Samoin $\Delta E \to \Delta W$, $E_1, E_2 \to W_1, W_2$ ja vastauksen nimi.

**Työmäärä:** pieni (hae ja korvaa yhdessä tehtävässä ja sen ratkaisussa).

## 37. (osan kohta 8) "Osasävel" ja "harmoninen" ilman määritelmää

- `FY5/fy5-14/lesson.md:533`; `fy5-14/inquiry.json:236`, `:240`, `:244`; `fy5-14/exercises/exercises.json:158` (L1-10); `fy5-14/exercises/solutions.md:164`

**Opiskelija ajattelee:** "Toinen osasävel: onko se toinen yläsävel ($3f_1$) vai $2f_1$? Entä seitsemäs harmoninen?"

**Miksi haittaa:** Teksti määrittelee perustaajuuden, yläsävelen ja harmonisen sarjan, mutta tehtävät kysyvät osasäveliä. Numerointi eroaa yhdellä, joten väärä tulkinta antaa väärän vastauksen.

**Korjaus (lesson.md:319), lisää kappaleen alkuun virkkeen "missä … perustaajuus (Hz)." jälkeen:** "Sarjan jäseniä kutsutaan osasäveliksi eli harmonisiksi: ensimmäinen osasävel on perustaajuus $f_1$, ja toinen osasävel $2f_1$ on ensimmäinen yläsävel."

**Työmäärä:** hyvin pieni.

## 38. (osan kohta 9) Pystyjousen väite ilman perustelua

- `FY5/fy5-9/lesson.md:74`

**Opiskelija ajattelee:** "Miksi paino ei muuta mitään? Painohan vetää koko ajan alaspäin."

**Miksi haittaa:** Lähes kaikki luvun soveltavat tehtävät (auto jousilla, lintu oksalla, punnus jousessa) ovat pystysuoria, ja ne nojaavat tähän yhteen virkkeeseen.

**Korjaus, nyt:** "Kaava pätee myös pystysuoraan riippuvaan jouseen: paino siirtää vain tasapainoasemaa, mutta poikkeama siitä noudattaa samaa lakia."
**Uusi:** "Kaava pätee myös pystysuoraan riippuvaan jouseen. Tasapainossa jousi on venynyt matkan $x_0$, jolla jousivoima kumoaa painon: $kx_0 = mg$. Kun kappale on tästä matkan $x$ alempana, jousi vetää ylös voimalla $k(x_0 + x)$ ja paino alas voimalla $mg$, joten kokonaisvoima on $kx$ ylöspäin. Paino siirtää siis vain tasapainoasemaa, ja poikkeama siitä noudattaa samaa lakia."

**Työmäärä:** hyvin pieni.

## 39. (osan kohta 10) Sähkökenttä viisi lukua ennen kuin se opetetaan

- `FY6/fy6-6/lesson.md:35`; `FY6/fy6-9/lesson.md:103` (kaavan nimi) ja `FY6/fy6-9/exercises/solutions.md:209`

**Opiskelija ajattelee:** "Sähkökenttä? Sitä ei ole vielä ollut." (Se määritellään luvussa Sähkövaraus ja Coulombin laki, fy6-10:71.) Luvussa Akut: "Kaavan nimi on 'sähkökentän tekemä työ', mutta teksti puhuu akun energiasta."

**Korjaus (fy6-6:35), nyt:** "Vastuksessa sähkökenttä kiihdyttää vapaita elektroneja, mutta ne törmäilevät …" → **uusi:** "Vastuksessa jännite panee vapaat elektronit liikkeelle, mutta ne törmäilevät …"

**fy6-9:103, nyt:** `sähkökentän tekemä työ :: W = U Q` → **uusi:** `akun energia :: W = U Q` (jos nimen pitää olla taulukkokirjan nimi, lisää edelle virke: "Taulukkokirjassa kaava on nimellä sähkökentän tekemä työ; sähkökenttä opitaan luvussa *Homogeeninen sähkökenttä*.")

**fy6-9 solutions.md:209, nyt:** "… koska sähkökentän tekemä työ on $W = UQ$, kun varaus $Q$ siirtyy jännitteen $U$ yli." → **uusi:** "… koska jännite kertoo energian varausyksikköä kohti: $W = UQ$."

**Työmäärä:** hyvin pieni.

## 40. (osan kohta 11) P on samassa tehtävässä piste ja teho

- `FY6/fy6-5/exercises/exercises.json:320` (L3-04) ja sen ratkaisu

**Opiskelija ajattelee:** "Virrat kulkevat pisteeseen $P$, ja b-kohdassa 'lähteen teho on $P = UI$'. Kumpi P?"

**Korjaus:** haarautumispisteet $P$ ja $Q$ → $M$ ja $N$ tehtävässä, kuvassa ja ratkaisussa.

**Työmäärä:** hyvin pieni (jos kuvassa on kirjaimet, myös kuva).

## 41. (osan kohta 12) "Maasulku" ja "TN-järjestelmä" ilman selitystä

- `FY6/fy6-15/lesson.md:50` ja `:82`

**Opiskelija ajattelee:** "Mikä on TN-järjestelmä? Mikä on maasulku?"

**Miksi haittaa:** Kumpaakaan ei selitetä eikä käytetä uudelleen. Luku on jo pitkä ja termejä on paljon (vaihe, nolla, PE, suojausluokat, vikavirtasuoja).

**Korjaus (rivi 50), nyt:** "Selitys koskee Suomessa tavallista TN-järjestelmää; muissa maadoitusjärjestelmissä vikavirran reitti voi olla erilainen." → **uusi:** "Selitys koskee Suomessa tavallista maadoitustapaa; muualla vikavirran reitti voi olla erilainen."

**Rivi 82, nyt:** "Ihmistä se suojaa vain yhdessä suojamaadoituksen kanssa, kun vika aiheuttaa maasulun." → **uusi:** "Ihmistä se suojaa vain yhdessä suojamaadoituksen kanssa, kun vikavirta pääsee suojajohdinta pitkin takaisin sähkönsyöttöön."

**Työmäärä:** hyvin pieni.

---


# FY7–FY8

## 42. (osan kohta 1) FY8 Valosähköinen ilmiö ja fotoni: pysäytysjännitettä ei opeteta, mutta tehtävät ja koe käyttävät sitä

**Missä:** `FY8/fy8-1/lesson.md:183` (puuttuva kohta); `FY8/fy8-1/exercises/exercises.json:191`, `:339`, `:424`, `:502`; `FY8/koe/tasks.json:55` (monivalinta b).

**Mitä opiskelija ajattelee:** ”Teksti sanoo, että elektronien liike-energia mitattiin tarkasti. Miten? Kokeessa on kuvaaja, jossa on pysäytysjännite $U_\text{s}$. Mikä se on, ja miten siitä saa irrotustyön? Tehtävissä puhuttiin estojännitteestä. Onko se sama?”

**Miksi haittaa:** Sana jännite esiintyy luvun tekstissä vain elektronivoltin määritelmässä. Mittaustapa, yhtälö $eU_\text{s} = E_\text{k,max}$ ja kuvaaja $(f, U_\text{s})$ ovat vain tehtävissä. Tehtävä L2-05 määrittelee käsitteen tehtävänannossa, L3-04 ja L3-05 käyttävät sitä selittämättä, ja koe käyttää eri nimeä ilman määritelmää. Kaksi nimeä samalle asialle.

**Korjaus:** uusi alaotsikko riville 183 päättyvän kappaleen jälkeen, ennen pysähdyslaatikkoa.

> ### Liike-energian mittaaminen: pysäytysjännite
> Elektronien suurin liike-energia mitataan valokennolla. Valo irrottaa elektroneja kennon metallilevystä, katodista. Elektronit lentävät vastapäiselle levylle, anodille, ja piirissä kulkee virta. Kun levyjen välille kytketään elektroneja hidastava jännite, yhä harvempi elektroni pääsee anodille. **Pysäytysjännite** $U_\text{s}$ on pienin hidastava jännite, jolla virta lakkaa kokonaan. Silloin sähkökentän tekemä työ $eU_\text{s}$ riittää juuri pysäyttämään nopeimmatkin elektronit:
> ```latex
> eU_\text{s} = E_\text{k,max} = hf - W
> ```
> missä $e$ on alkeisvaraus ja $U_\text{s}$ pysäytysjännite ($\text{V}$). Pysäytysjännite voltteina on sama luku kuin suurin liike-energia elektronivoltteina: jos $E_\text{k,max} = 0{,}78\,\text{eV}$, niin $U_\text{s} = 0{,}78\,\text{V}$. Kuvaajassa $(f, U_\text{s})$ pisteet ovat suoralla, jonka kulmakerroin on $\tfrac{h}{e}$ ja joka leikkaa taajuusakselin rajataajuudella $f_0$. Valon kirkastaminen kasvattaa virtaa mutta ei muuta pysäytysjännitettä.

Lisäksi tehtävissä `exercises.json:191`, `:200`, `:339`, `:424`, `:502` ja ratkaisuissa: estojännite → pysäytysjännite. Rivillä 191: ”estojännite $U_\text{s}$ eli pienin vastajännite, joka pysäyttää kaikki irtoavat elektronit” → ”pysäytysjännite $U_\text{s}$”.

**Tarkistus:** esimerkin arvo $0{,}782\,\text{eV}$; $1\,\text{eV} = e \cdot 1\,\text{V}$.

**Työmäärä:** keskikokoinen (teksti, tehtävien sanasto, katselmoinnit).

---

## 43. (osan kohta 2) FY7 Lenzin laki ja pyörrevirrat: virran kiertosuuntaa silmukassa ei näytetä, mutta koe kysyy sen

**Missä:** `FY7/fy7-6/lesson.md:12–40` (vain napapäättely); `FY7/fy7-5/lesson.md:185` (lupaus); `FY7/koe/tasks.json:321` (tehtävä fy7-k3, kohta b, 3 p.).

**Mitä opiskelija ajattelee:** ”Osaan sanoa, hylkiikö rengas magneettia. Mutta tässä ei ole magneettia eikä napoja, on vain tanko kiskoilla ja kenttä paperiin sisään. Mistä tiedän, kulkeeko virta tangossa ylös vai alas?”

**Miksi haittaa:** Luku opettaa Lenzin lain vain lähestyvän ja loittonevan magneetin navoilla. Kokeen malliratkaisu vaatii kolme askelta: vuon suunta ja muutos, induktiovirran kentän suunta, virran kiertosuunta käämin oikean käden säännöllä. Näitä ei näytetä missään. Sanat vastapäivään ja myötäpäivään eivät esiinny lukujen *Sähkömagneettinen induktio* ja *Lenzin laki ja pyörrevirrat* tehtävissä tai ratkaisuissa kertaakaan. Edellinen luku lupaa, että tangon voiman suuntaa tutkitaan tässä luvussa, mutta tankoa ei käsitellä.

**Korjaus:** uusi alaotsikko `fy7-6/lesson.md` rivin 40 jälkeen, ennen otsikkoa ”Lenzin laki on energian säilymistä”.

> ### Induktiovirran suunta kolmessa vaiheessa
> Kun lähellä ei ole magneettia, jonka napoihin voisi verrata, virran suunta päätellään vuosta. Esimerkkinä on luvun *Sähkömagneettinen induktio* tanko, joka liukuu kiskoilla oikealle. Kiskojen vasemmat päät on yhdistetty vastuksella, ja magneettikenttä osoittaa paperiin sisään.
>
> 1. **Vuo ja sen muutos.** Kiskojen, vastuksen ja tangon rajaaman silmukan läpi kulkee vuo paperiin sisään. Silmukan pinta-ala kasvaa, joten vuo kasvaa.
> 2. **Induktiovirran kentän suunta.** Lenzin lain mukaan induktiovirran kenttä vastustaa kasvua, joten se osoittaa silmukan sisällä paperista ulos.
> 3. **Virran suunta.** Luvun *Virtajohtimen ja käämin magneettikenttä* oikean käden sääntö: kun peukalo osoittaa silmukan sisällä kentän suuntaan eli paperista ulos, koukistetut sormet kiertävät virran suuntaan. Virta kiertää silmukassa vastapäivään, eli tangossa se kulkee ylöspäin.
>
> Tulos sopii voimaan: ylöspäin kulkevaan virtaan kohdistuu paperiin sisään osoittavassa kentässä voima vasemmalle (luku *Voima virtajohtimeen: sähkömoottori ja kaiutin*), siis liikettä vastaan. Jos vuo pienenisi, induktiovirran kenttä osoittaisi samaan suuntaan kuin alkuperäinen kenttä, ja virta kiertäisi toiseen suuntaan.

**Tarkistus:** $\overline{v}$ suuntaan $+x$, $\overline{B}$ suuntaan $-z$: positiiviseen varaukseen voima $+y$ eli virta tangossa ylös. Virta $+y$, kenttä $-z$: voima $-x$. Vastapäivään kiertävän virran kenttä on silmukan sisällä $+z$. Sama kuin kokeen malliratkaisussa.

**Työmäärä:** keskikokoinen (teksti; kuva olisi eduksi mutta ei välttämätön).

---

## 44. (osan kohta 3) FY7 Esimerkkikoe, tehtävä 2: virhepalkin pituus neliölle on piilotettu askel

**Missä:** `FY7/koe/tasks.json:208` (fy7-k2 a); pisteytys `:222`; `solutions.md` kohdan a mallivastaus ja yleiset virheet.

**Mitä opiskelija ajattelee:** ”Säteen epävarmuus on $\pm 1\,\text{mm}$. Akselilla on $r^2$. Piirränkö palkiksi yhden millimetrin? Vai neliömillimetrin?”

**Miksi haittaa:** Pisteen saa vain palkista $\pm 2r\,\Delta r$. Sääntöä neliön epävarmuudelle ei ole FY7:n luvuissa; luku *Virtajohtimen ja käämin magneettikenttä* opettaa vain tulon ja osamäärän suhteellisten epävarmuuksien summan. Ratkaisun ”yleisiä virheitä” ennakoi juuri tämän virheen. Kohta c (jyrkin ja loivin suora) rakentuu palkkien varaan, joten virhe kertautuu.

**Korjaus:** tehtävänanto.

Nyt: ”Laske $r^2$ ja piirrä $(U, r^2)$-kuvaaja virhepalkkeineen. Sovita pisteisiin suora.”

Uusi: ”Laske $r^2$ ja piirrä $(U, r^2)$-kuvaaja virhepalkkeineen. Neliön epävarmuus saadaan säteen epävarmuudesta: $\Delta(r^2) \approx 2r\,\Delta r$. Sovita pisteisiin suora.”

**Tarkistus:** $2 \cdot 0{,}038\,\text{m} \cdot 0{,}001\,\text{m} = 7{,}6 \cdot 10^{-5}\,\text{m}^2$, sama kuin ratkaisun $0{,}076 \cdot 10^{-3}\,\text{m}^2$.

**Työmäärä:** pieni.

---

## 45. (osan kohta 4) FY7 Esimerkkikoe, tehtävä 7 c: ratkaisu yhdistää epävarmuudet toisin kuin luvussa opetettiin

**Missä:** `FY7/koe/solutions.md:434–436`; pisteytys `FY7/koe/tasks.json:984`; vertaa `FY7/fy7-3/lesson.md:146`.

**Mitä opiskelija ajattelee:** ”Luvussa suhteelliset epävarmuudet laskettiin yhteen. Sain $2{,}3\,\% + 1{,}2\,\% = 3{,}5\,\%$. Ratkaisussa on neliöjuuri ja $2{,}6\,\%$, ja pisteytys sanoo $2$–$3\,\%$. Menikö minulta piste?”

**Miksi haittaa:** Neliösumman neliöjuurta ei opeteta missään luvussa. Opetetulla tavalla laskeva saa tuloksen, joka ei osu pisteytyksen väliin.

**Korjaus:**

Nyt (`solutions.md:434`): ”suhteellisten epävarmuuksien yhdistelmä $\sqrt{(\Delta T/T)^2 + (\Delta\lambda/\lambda)^2}$”, ja rivillä 436 tulos $0{,}026$, ”eli noin $2$–$3\,\%$”.

Uusi: ”suhteellisten epävarmuuksien summa $\tfrac{\Delta T}{T} + \tfrac{\Delta\lambda}{\lambda}$”, ja sijoitus ”$\tfrac{50\,\text{K}}{2200\,\text{K}} + \tfrac{15\,\text{nm}}{1262\,\text{nm}} = 0{,}023 + 0{,}012 = 0{,}035$, eli noin $3{,}5\,\%$”.

Pisteytys (`tasks.json:984`): ”yhdistelmä on noin $2$–$3\,\%$” → ”summa on noin $3$–$3{,}5\,\%$”.

Johtopäätös ei muutu: poikkeama $4{,}8\,\%$ on yhä suurempi. Sama huomio koskee tehtävää `FY8/koe` fy8-k6 e (`solutions.md:521`), jossa erotuksen epävarmuus on neliösumman neliöjuuri; siellä vaihtoehtoinen tapa jo hyväksytään.

**Tarkistus:** $50/2200 = 0{,}0227$; $15/1262 = 0{,}0119$; suurimmalla lämpötilalla $50/3000 + 15/921 = 0{,}033$.

**Työmäärä:** pieni.

---

## 46. (osan kohta 5) Esimerkkikokeiden sanat poikkeavat lukujen sanoista

**Missä ja korjaus (nyt → uusi):**

| Tiedosto:rivi | Nyt | Uusi | Luvuissa käytetty |
|---|---|---|---|
| `FY7/koe/tasks.json:202`, `:321`, `:502`; `solutions.md:230`, `:235` | vuontiheys | magneettivuon tiheys | kaikki FY7:n luvut |
| `FY7/koe/tasks.json:607`, `:634`, `:644`, `:649`; `solutions.md:265–302` | hilaväli | hilavakio | *Valon interferenssi ja diffraktio* |
| `FY7/koe/tasks.json:154–159`; `solutions.md:42` | vaippa | kuori | *Kokonaisheijastuminen ja valokuitu* |
| `FY8/koe/tasks.json:41` | monokromaattista ultraviolettivaloa | yksiväristä ultraviolettivaloa | sana ei esiinny missään luvussa |
| `FY8/koe/tasks.json:299`; `solutions.md:176` | kaistaväli | energia-aukko | *LEDin valo ja Planckin vakion mittaaminen* |
| `FY8/koe/tasks.json:55` | pysäytysjännite | sama kuin kohdassa 1 valittu | tehtävissä estojännite |

**Mitä opiskelija ajattelee:** ”Hilaväli, onko se hilavakio vai rakojen leveys? Vaippa, onko se kuori vai jokin kolmas kerros?”

**Miksi haittaa:** Kokeessa ei voi kysyä. Viisi sanaa, joita opiskelija ei ole nähnyt, osuvat tehtävänantoihin, joista saa yhteensä kymmeniä pisteitä. Talon sääntö kieltää uudet synonyymit.

**Työmäärä:** pieni.

---

## 47. (osan kohta 6) FY8: lepoenergia on käytössä tason 1 tehtävässä kuusi lukua ennen kuin massan ja energian yhteys opetetaan, eikä sanaa määritellä missään

**Missä:** `FY8/fy8-4/exercises/exercises.json:129–135` (L1-10); myös `fy8-12/exercises/exercises.json:465`, `fy8-15/exercises/exercises.json:31`, `:90`, `:192`, `:384`, `fy8-15/inquiry.json:265`; määritelmän paikka `FY8/fy8-10/lesson.md:79`.

**Mitä opiskelija ajattelee:** ”Elektronin lepomassa energiayksikössä? Massa on kilogrammoja. Ja mikä on lepoenergia?”

**Miksi haittaa:** Sana lepoenergia ei esiinny yhdessäkään FY8:n `lesson.md`-tiedostossa. Luvun *Valo ja elektroni aaltoina ja hiukkasina* perustehtävä pyytää hakemaan sen taulukosta ja vertaamaan fotonin energiaan, vaikka $E = mc^2$ tulee vasta luvussa *Massavaje ja ytimen sidosenergia*.

**Korjaus 1:** `fy8-10/lesson.md:79`, virkkeen ”…muuttaa sen massaa määrällä $\tfrac{\Delta E}{c^2}$, missä $c$ on valon nopeus.” jälkeen:

> Levossa olevan hiukkasen massaa $m$ vastaa energia $E = mc^2$, hiukkasen **lepoenergia**. Elektronin lepoenergia on $m_\text{e}c^2 = 0{,}511\,\text{MeV}$.

**Korjaus 2:** tehtävä L1-10. Nyt: ”Hae elektronin lepomassa energiayksikössä MAFY-taulukosta (mafytaulukot.fi).” Uusi: ”Elektronin massaa vastaa energia $m_\text{e}c^2$, elektronin lepoenergia (tästä lisää luvussa *Massavaje ja ytimen sidosenergia*). Hae sen arvo megaelektronivoltteina MAFY-taulukosta (mafytaulukot.fi).”

**Tarkistus:** $9{,}109 \cdot 10^{-31}\,\text{kg} \cdot (2{,}998 \cdot 10^{8}\,\text{m/s})^2 = 8{,}187 \cdot 10^{-14}\,\text{J} = 0{,}511\,\text{MeV}$; tehtävän vastaus $17{,}44\,\text{keV} : 511\,\text{keV} = 3{,}41\,\%$ pysyy.

**Työmäärä:** pieni.

---

## 48. (osan kohta 7) FY7 Virtajohtimen ja käämin magneettikenttä: kulmakertoimen tunnus on $A$, sama kirjain kuin ampeeri

**Missä:** `FY7/fy7-3/lesson.md:146` ja `:207`; `FY7/fy7-3/inquiry.json:246–295` (mittaus ja epävarmuus: tehtävänanto, vihjeet, palautteet, ratkaisut).

**Mitä opiskelija ajattelee:** ”$A = 2{,}465\,\tfrac{\text{mT}}{\text{A}}$. A on yhtä kuin jotain jaettuna A:lla? Ja $B = A I + B_0$, onko tuo ampeeri kertaa virta?”

**Miksi haittaa:** Puhelimen näytöllä kursiivi-$A$ ja yksikkö $\text{A}$ eivät erotu. Kaksi lukua myöhemmin $A$ on pinta-ala ($\Phi = BA$). Muualla kulmakerroin on $k$ (FY7 *Generaattori ja vaihtovirta* L3-04, FY8 *LEDin valo ja Planckin vakion mittaaminen*, molemmat kokeet).

**Korjaus:** $A \to k$ ja $\Delta A \to \Delta k$ kaikissa yllä mainituissa kohdissa.

Nyt (`lesson.md:146`): ”suora $B = A I + B_0$. Kaavan mukaan kulmakerroin on $A = \mu_0 \tfrac{N}{l}$, joten … $\mu_0 = A l : N$ … $\Delta\mu_0 : \mu_0 = \Delta A : A + \Delta l : l$”.

Uusi: ”suora $B = k I + B_0$. Kaavan mukaan kulmakerroin on $k = \mu_0 \tfrac{N}{l}$, joten … $\mu_0 = k l : N$ … $\Delta\mu_0 : \mu_0 = \Delta k : k + \Delta l : l$”.

Jotta $k$ ei saa samassa luvussa kahta merkitystä, esimerkin suhde (`lesson.md:167` ja `:184`) kirjoitetaan ilman tunnusta: $\tfrac{B}{B_\text{Maa}} = 251{,}3$.

**Työmäärä:** pieni (kaksi tiedostoa, `lesson-answers.py`).

---

## 49. (osan kohta 8) FY8 Esimerkkikoe, tehtävä 6 c: vaimennuskerroin kysytään, vaikka sitä ei ole harjoiteltu kertaakaan

**Missä:** `FY8/koe/tasks.json:793`; opetettu vain `FY8/fy8-12/lesson.md:154–166`.

**Mitä opiskelija ajattelee:** ”Vaimennuskerroin? Tehtävissä laskettiin aina puoliintumispaksuudella ja puolikkaan potenssilla.”

**Miksi haittaa:** Tunnus $\mu$ ja laki $I = I_0 e^{-\mu d}$ ovat luvussa *Ionisoiva säteily ja elimistö* kymmenen rivin mittaisena lisäyksenä. Yksikään FY8:n inquiry-tehtävä, harjoitustehtävä tai Sovella-tehtävä ei käytä niitä; kaikki käyttävät muotoa $\left(\tfrac{1}{2}\right)^{d/d_{1/2}}$. Kokeessa kohta on neljän pisteen arvoinen ja kohta d rakentuu sen varaan.

**Korjaus:** tehtävänanto.

Nyt: ”Määritä kuvaajan avulla lyijyn vaimennuskerroin ja puoliintumispaksuus.”

Uusi: ”Määritä kuvaajan avulla lyijyn vaimennuskerroin $\mu$ ja puoliintumispaksuus. Vaimennuskerroin on heikennyslain $R = R_0 e^{-\mu d}$ vakio (luku *Ionisoiva säteily ja elimistö*).”

**Tarkistus:** $\mu = (4{,}78 - 2{,}05) : 24\,\text{mm} = 0{,}114\,\tfrac{1}{\text{mm}}$; $d_{1/2} = \ln 2 : \mu = 6{,}1\,\text{mm}$.

**Työmäärä:** pieni.

---

## 50. (osan kohta 9) Kaksi tunnusta, jotka vaihtavat merkitystä huomauttamatta

**a) $e$ on samassa ratkaisussa alkeisvaraus ja induktiojännite.** `FY7/fy7-5/exercises/solutions.md:24` (L1-03).

Opiskelija: ”Voima on $evB$ ja kolme riviä alempana $e = vBl$. Sijoitanko jännitteen voimaan?”

Nyt: ”kohdistuu magneettinen voima $evB$ tangon suuntaan”. Uusi: ”kohdistuu magneettinen voima $|q|vB$ tangon suuntaan”. Luvun teksti ja saman ratkaisun Kaava-rivi käyttävät jo merkintää $|q|$.

**b) $W$ on luvussa *Valosähköinen ilmiö ja fotoni* irrotustyö ja luvussa *Ionisoiva säteily ja elimistö* ioniparin energia.** `FY8/fy8-12/lesson.md:61`. Sama luku viittaa valosähköiseen absorptioon (rivi 247), joten tunnukset kohtaavat.

Lisäys rivin 61 virkkeen ”Ilmassa yksi ionipari vie keskimäärin energian $W \approx 34\,\text{eV}$.” jälkeen:

> Tunnus $W$ on tässä luvussa yhden ioniparin vaatima energia, ei irrotustyö kuten luvussa *Valosähköinen ilmiö ja fotoni*.

**Työmäärä:** pieni kumpikin.

---

