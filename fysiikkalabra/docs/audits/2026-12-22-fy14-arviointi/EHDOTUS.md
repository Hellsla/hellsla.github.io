# FY14 Road to Fusion: arvioinnin työversio (ehdotus, ei julkaista)

Työjono 97, brief `docs/briefs/fy14-road-to-fusion-2026-12-16.md` §12. Vain docs: mikään sivu, sisältö tai jaettu tiedosto ei muutu.
Ei arvosana-asteikkoa, pisteitä, painokertoimia, poissaolorajoja eikä aikatauluja. Ne ovat opettajan päätöksiä.

**Numerointi.** Jonon rivi 97 puhuu kohdista 97.8–97.9. Ehdotuksessa #1680 arviointi on 97.12, ja B 528 kutsuu numerolla 97.9 projektia. Tämä asiakirja käsittelee **arviointia (brief §12)**. Riippumaton arviointi (brief §15) ei kuulu tähän.

Lähteet luettu 2026-12-22: brief, inventaario `2026-12-16-fy14-inventaario`, ehdotus `2026-12-21-ehdotukset/fy14-97-ehdotus.md` (PR #1680, ei mainissa), `local-courses.json` `FY14`, yksiköiden `teacher.md`, `unit.md` ja `inquiry.json` PR #1795:n haarasta (sisältää #1746:n), hyvaksynnat B 523, B 528, B 542.

## 1. Mitä briefi vaatii ja mitä puuttuu

| Vaatimus | Nyt kurssilla | Puuttuu |
|---|---|---|
| §12 yhtenäinen, opiskelijalle ymmärrettävä työversio | yksiköiden tehtäväkohtaiset kriteerit (itsearviointi mallivastauksen jälkeen) | kurssitason arviointi kokonaan |
| §12 kahdeksan osa-aluetta ja laadulliset osaamiskuvaukset | kriteerit hajallaan | kuvaukset osa-alueittain ja tasoittain |
| §12 henkilökohtainen ja ryhmätyö | ryhmäkriteerit vain valinnaisissa yksiköissä (`fusion-debate`, `iter-media` vertaisarvio) | yksilön ja ryhmän näytön ero |
| §12 fysiikka erillään englannin sujuvuudesta | useissa `teacher.md`:issä erillinen "Language"-rivi | kurssitason periaate |
| §12 olemassa oleva itsearviointi | kriteerilista tehtävän jälkeen; asteikko "Still practising … I can teach it" vain FY1–FY9:ssä (`SELF_ASSESS_COURSES`), ei FY14:ssä | kurssitason itsearviointi |
| §5 projektin tuotokset ja arviointikriteerit | ei projektia (97.9, B 528: osio kurssisivulle, 6–8 ryhmää, kahdeksan aihetta) | projektin tehtävänanto |
| §6 yhtenäinen selitys lopussa | 97.7: "Why is fusion still so difficult?" joka kerralla ja "Put it together." (`fusion-society`) | kytkentä arviointiin |
| §2 "miten omaa osaamista osoitetaan" | ei kurssisivulla | osio |

**Huomioitavaa nykyisessä:**

1. `teacher.md` näkyy vain esikatselussa, joten sen "For a grade" -ohjeet eivät näy opiskelijalle.
2. `fusion-debate` (sivulla) ja `iter-media` (`teacher.md`) käyttävät pisteitä 0–3, ja `iter-media` 0–2. Molemmat yksiköt ovat valinnaisia (★). Kurssitason työversio ei saa vaatia niitä.
3. Kurssin tavoite 2 (massavaje ja sidosenergia) tulee ydinpolulle `fusion-reactions`in "Essential background" -kappaleesta. `binding-energy` on valinnainen. Arviointi saa siksi nojata vain kappaleen tasoon.

## 2. Ehdotettu arviointi

### 2.1 Tuotokset

Uusia tehtäviä ei tule. Projektin rivit ovat briefin §5 mukaisia ja tarkentuvat kohdassa 97.9.

| # | Tuotos | Kuka | Mistä | Osa-alueet (2.2) |
|---|---|---|---|---|
| T1 | Vihkon virkkeet "Why is fusion still so difficult?" ja loppuvastaus "Put it together." | yksin | 97.7, kerrat 1–8 (hyväksytty B 542) | 1, 3, 8 |
| T2 | Ydinyksiköiden laskut ja selitykset, itsearvioitu kriteereillä | yksin | 11 ydinyksikköä; esim. Planckin vakio (`photoelectric`), "Evidence or circumstance?" (`iron-curtain`) | 1, 2, 3, 4 |
| T3 | Fotoni: työlomake ja englanninkielinen raportti | opettajan päätös (kysymys 5) | `fotoni` | 2, 5 |
| T4 | Projekti 1: tutkimuskysymys, työnjako, lähteet, alustava kanta, kysymykset tutkijoille | ryhmä | §5 | 4, 6 |
| T5 | Projekti 2: yksi määrällinen tarkastelu, yksi kuvaaja tai aineisto, epävarmuudet, vastakkainen näkökulma | ryhmä; jokainen selittää yhden kohdan | §5 | 1, 2, 3, 4 |
| T6 | Projekti 3, Fusion Summit: lyhyt esitys, vastaus kysymykseen, suositus, päätöslauselma | ryhmä; oma puheosuus yksin | §5 | 3, 5, 6 |
| T7 | Henkilökohtainen loppureflektio | yksin | §5 | 8 |
| T8 | Ranska: roolipeli parin kanssa ja lyhyt kirjoitus | pari ja yksin | `fr-bonjour`, `fr-nombres`, `fr-cafe`, `fr-cadarache`, `fr-lire` | 7 |

Jos opiskelija jää pois Fotonista, osa-alueen 2 näyttö saadaan `photoelectric`in esimerkkiaineistosta (kerran 1 tehtävä).

### 2.2 Osa-alueet ja tasot (opiskelijan teksti, en)

Tasojen nimet ovat Ruukkilabran nykyiset itsearvioinnin nimet. Ne eivät ole arvosanoja. Väliin jäävät "Partly" ja "Not yet" ilman omaa kuvausta.

| Area | Still practising | I can do this | I can teach it |
|---|---|---|---|
| **1 Understanding physics** | I can name the main ideas, but I need help to explain how they are connected. | I can explain in my own words why fusion releases energy, why it needs extreme conditions and how a plasma is confined. I use the right quantities and units. | I can also use these ideas in a new situation and say where a simple model stops working. |
| **2 Experiments and data** | I can read values from a table or a graph with help. | I can analyse data, draw or read a graph with units, and say what limits the accuracy of the result. | I can also compare the result with a reference value and suggest a change that targets the biggest source of uncertainty. |
| **3 Scientific reasoning** | I give an opinion or an answer, but the reason is missing or unclear. | I make a claim, support it with evidence and explain why the evidence supports it. | I also answer the strongest argument against my claim and say what would change my mind. |
| **4 Using sources critically** | I find information, but I do not yet check where it comes from. | I name my sources and dates, and I keep established results, official targets, scientific projections and commercial claims apart. | I also compare sources that disagree and explain why one is more reliable for this question. |
| **5 Communicating science in English** | I can get my main point across with a word bank or sentence starters. | I can explain a result or an argument clearly in speech and in writing, use the key terms and answer a question. Small language mistakes do not matter. | I can also adapt my explanation to my listener and help the discussion forward with questions. |
| **6 Taking part and working together** | I join in when someone asks me to. | I do my share of the work, listen to others and give feedback that is specific and polite. | I also help the group solve problems and make sure everyone gets to speak. |
| **7 Practical French** | I can say some words and phrases with support. | I can greet, introduce myself, order or ask for directions, use *vous* politely and ask someone to repeat. | I can also keep the conversation going when something unexpected happens. |
| **8 Reflecting on my learning** | I can say what we did. | I can say what I learned, what is still difficult and what I will do next, with an example. | I can also show how my answer to the question of the course changed and why. |

Alueet 1–5 ja 7–8 merkitään henkilökohtaisen näytön perusteella. Alueella 6 katsotaan omaa toimintaa ryhmässä. Ryhmän tuote on näyttöä, mutta merkintä perustuu siihen, mitä opiskelija itse tekee tai selittää.

### 2.3 Itse- ja vertaisarviointi

| Milloin | Itsearviointi | Vertaisarviointi |
|---|---|---|
| Jokaisessa yksikössä | nykyinen: vastaus, mallivastaus, kriteerit | nykyiset paritehtävät |
| Projektin 1 jälkeen | alueet 4 ja 6 | – |
| Projektin 2 jälkeen | alueet 1–4 | toinen ryhmä: yksi vahvuus ja yksi ehdotus |
| Projektin 3 lopussa | kaikki kahdeksan ja loppureflektio | kuuntelijakortti (alla) |

Ajankohdat ovat projektikertoihin sidottuja, eivät päivämääriä. Minuutteja ei ole mitattu.

Merkinnät pysyvät vihkossa. Sivu ei tallenna mitään uutta eikä kerää nimiä.

### 2.4 Kurssisivun teksti (en)

Yksi suljettu laatikko kurssisivulla projektiosion jälkeen. Taulukko 2.2 tulee sen sisään.

> **How your work is assessed** (working version)
>
> You show what you know through your notebook, the tasks in the lessons, the European Fusion Challenge and the French dialogues. Your teachers tell you which marks and requirements the school uses.
>
> Physics and English are looked at separately. You can show that you understand the physics even if your English is not yet fluent.
>
> A group product is evidence, but your assessment is about what you can do and explain yourself.
>
> Optional lessons (★) are not needed for any area.

> **Check yourself**
>
> For each area, choose: Not yet · Still practising · Partly · I can do this · I can teach it. Write one example from your own work and one next step.

> **Give feedback to another group**
>
> 1. One claim that was well supported: …
> 2. The evidence they used: …
> 3. One question or suggestion: …

> **Your final reflection**
>
> Read your first and last answer to the question of the course. What changed? Which piece of evidence changed it? What would you like to find out next?

### 2.5 Sivun muut kielet

Sivun runko on suomeksi ja sisältö englanniksi (B 523), joten laatikko merkitään `lang="en"`. Jos otsikko halutaan rungon kielellä:

| fi | fi-easy | en |
|---|---|---|
| Näin osaamistasi arvioidaan (työversio) | Näin opettaja arvioi sinun osaamistasi (luonnos) | How your work is assessed (working version) |

Ranskan alueen 7 kuvaukset ja sanamuodot tarkistaa Marjo Inkala (B 528 nimeää Inkalan ranskan tarkistajaksi).

## 3. Kytkentä kurssin tavoitteisiin

Tavoitteet: `local-courses.json` → `FY14.goals` (sanatarkasti). Ne eivät ole valtakunnallisia opetussuunnitelman tavoitteita.

| # | Tavoite | Alueet | Näyttö |
|---|---|---|---|
| 1 | selittämään, miksi klassinen fysiikka ei riittänyt ja miten kvanttifysiikka syntyi | 1, 3 | T1 (kerta 1), T2 `photoelectric` |
| 2 | laskemaan ydinreaktioiden energioita massavajeen ja sidosenergian avulla | 1 | T2 `fusion-reactions` |
| 3 | selittämään, miksi fuusio vaatii äärimmäisiä lämpötiloja ja miten plasmaa hallitaan magneettikentillä | 1, 3 | T1, T2 `plasma`, `tokamak-stellarator` |
| 4 | arvioimaan, miten politiikka, yhteistyö ja tekniikka ovat ohjanneet fuusiotutkimusta | 3, 4 | T2 `iron-curtain`, `iter-project`, T6 |
| 5 | erottamaan todennetut tutkimustulokset ennusteista ja kaupallisista lupauksista | 4 | T2 `fusion-society`, T5 |
| 6 | keskustelemaan ja kirjoittamaan tieteestä englanniksi ja selviytymään arkitilanteista ranskaksi | 5, 7 | T1, T6, T8 |

Alueet 2, 6 ja 8 tulevat briefistä (§12). Niillä ei ole omaa tavoitetta rekisterissä. Tavoitteita ei muuteta.

## 4. PR-jako

Sama kurssi peräkkäin, yksi tekijä kerrallaan.

| Järj. | PR | Sisältö | Tyyppi | Edellyttää |
|---|---|---|---|---|
| 1 | tämä | ehdotus | docs | – |
| 2 | 97.9 osio | keino näyttää suljettu tekstiosio kurssisivulla (`scripts/local_courses.py`, `local-courses.json`, testi); sama palvelee projektia ja arviointia | jaettu, yksin ja ensin | projektin suunnitelma |
| 3 | 97.9 projekti | projektin tehtävänanto ja tuotokset (tarkistaa T4–T7) | jaettu (`local-courses.json`), yksin | 2, tekstien hyväksyntä |
| 4 | arviointi | kohdat 2.2–2.4 kurssisivulle | jaettu (`local-courses.json`), yksin | 3, kysymykset 1–8, tekstien hyväksyntä |
| 5 | opettajan ohje | yksiköiden `teacher.md`:n "Assessment" viittaamaan alueisiin, vain jos halutaan | kurssi; kolme katselmointia | 4, kysymys 7 |

PR 2:n voi tehdä yhdellä kertaa molemmille. Nykyiset kentät `modes` ja `report` näyttävät listoja, mutta niiden otsikot ovat kiinteitä, joten ne eivät kelpaa sellaisinaan.

## 5. Avoimet kysymykset opettajalle

Vastaukseksi riittää "suositusten mukaan" tai numerot.

1. **Osa-alueet:** briefin kahdeksan sellaisinaan? *Suositus: kyllä. Jos merkintätyö on 30 opiskelijalle liikaa, yhdistetään 3+4 ja 6+8.*
2. **Tasot:** kolme kuvattua tasoa Ruukkilabran itsearvioinnin nimillä, ei pisteitä eikä painoja? *Suositus: kyllä.*
3. **Arvosana tai suoritusmerkintä, läsnäolo, aikataulu:** näitä ei löydy lähteistä. Päätättekö ne koulussa, ja jääkö sivulle vain virke "Your teachers tell you …"? *Suositus: kyllä.*
4. **Fysiikan näyttö suomeksi:** saako alueen 1 osoittaa myös suullisesti suomeksi? *Suositus: kyllä (sama linja kuin TSC:n työversiossa, B 542).*
5. **Fotoni:** kuuluuko työlomake ja raportti kaikille, ja palautetaanko raportti yksin vai parina? *Suositus: työlomake parina, lyhyt raportti yksin; poissaolija käyttää esimerkkiaineistoa.*
6. **Itsearviointi:** riittääkö vihko, vai lisätäänkö FY14:n yksiköihin FY1–FY8:n itsearviointiasteikko (jaettu muutos, selaintallennus)? *Suositus: vihko riittää.*
7. **Valinnaisten yksiköiden pisteet** (`fusion-debate`, `iter-media`): jätetäänkö ennalleen? *Suositus: kyllä, ne ovat palautetta eivätkä kurssin arvosana.*
8. **Uusi otsikko ja sijainti:** "How your work is assessed", suljettu laatikko kurssisivulla? *Suositus: kyllä, englanniksi ilman käännösotsikkoa.*

## 6. Mitä ei tarkistettu

- Koulun tai opetussuunnitelman arviointimääräyksiä ei ole lähteissä, eikä niitä ole haettu muualta.
- Tekstejä ei ole katselmoitu eikä koekäytetty opiskelijoilla. Ranskaa ei ole tarkistanut ranskan opettaja.
- Sivua ei ole rakennettu eikä katsottu, koska sivu ei muutu.
