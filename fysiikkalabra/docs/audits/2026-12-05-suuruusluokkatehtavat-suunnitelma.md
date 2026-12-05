# Suuruusluokkatehtävät — suunnitelma

Tila: **suunnitelma, odottaa opettajan päätöksiä (osa 10).** Tämä PR on vain suunnitelma: ei sisältöä, koodia, käyttöliittymätekstiä eikä sääntötiedostojen muutoksia. `docs/tyojono.md`:ää ei muokata tässä PR:ssä; valmis työjonokohta on osassa 12.
Laatija: suunnittelija-istunto, 2026-12-05. Luettu: juuren ja `fysiikkalabra/CLAUDE.md`, `docs/exercise-types.md`, README "Exercise schema", `docs/mafy-arvot.tsv`, `scripts/lint_lesson.py` (`exercise_choice_errors`), `scripts/check_solutions.py`, `scripts/build.py` (`core_ids`), `docs/tyojono.md`, FY1:n `fy1-1` ja `fy1-6` tehtävätiedostot ja `answers.py`, aiempi suunnitelma `2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md` (rakenteen malli).
Lähtötieto: opettajan toimeksianto 2026-12-05 (päätökset B 248). **B 248 ei ole vielä `docs/hyvaksynnat.md`:ssä mainilla** (viimeisin rivi on B 242; B 243–247 ovat avoimissa PR:issä #1106 ja #1107), joten päätökset on otettu toimeksiannosta; koordinaattori kirjaa B 248:n sanatarkasti ennen kuin sisältötyö alkaa.

## 0. Tiivistelmä: viisi tärkeintä kohtaa

1. **Ei uutta koodia.** Suuruusluokkatehtävä on nykyinen tyyppi 5 (`choices`, valinnaisesti `reasons`): vaihtoehdot ovat kymmenpotensseja, väärän vaihtoehdon palaute kertoo virheellisen päättelyn. Kirjoitus kulkee `/exercises`-putken läpi (exercises.json + solutions.md + answers.py). Jaettuja tiedostoja ei muuteta; tämän suunnitelman päätökset eivät vaadi `scripts/`-, `templates/`- tai `lang/`-muutosta.
2. **Kaksi turvasääntöä estää kiistanalaiset ja rajalle osuvat vastaukset, ja `answers.py` valvoo ne** (osa 5): R1 viitearvion kerroin ei ole välillä 2,5…3,5 (sama kuin B 230:n päätös 4 ja FY1-luvun sääntö "kerroin alle noin 3"); R2 kaikki oletusten *puolustettavat ääripäät* pyöristyvät samaan kymmenpotenssiin kuin viitearvio. Vartija on tehtävän omassa `answers.py`:ssä (`assert`), joten lint pysäyttää rajatapauksen ilman uutta tarkistuskoodia.
3. **Arvio ennen laskua mahtuu yhteen korttiin.** Oppilas valitsee suuruusluokan ensin (ennuste); "Olen tehnyt ratkaisun" avaa mallivastauksen, joka näyttää oletukset ja arvot (MAFY tai perusteltu arkikokemus), kaavan symbolein, päässälaskun, tarkan laskun MAFY-arvolla ja järkevyyden. Ensimmäinen vaihe on siis lukijan, ei mallivastauksen.
4. **Kolme valmista esimerkkiä (osa 3):** FY1 (ilmamäärä luokassa, taso 1), FY3 (ilmanpaineen voima kämmenelle, taso 2, kaksivaiheinen), FY6 (kipinän jännite, taso 1). Numerot on laskettu ja R1/R2-tarkistettu irrallisella laskulla (ei repoon).
5. **Pilotti FY1 yhdellä PR:llä, kuusi tehtävää** (fy1-4 ja fy1-8 pois, osa 6), sitten opettajan hyväksyntä ennen muita kursseja. Koko laajuus noin 80 tehtävää (osa 6). **Sivullinen löydös, joka vaikuttaa päätökseen 1:** `build.py` `core_ids` laskee ydintehtäviksi vain ne, joissa on `"core": true`, jos tasolla on yksikin merkintä; FY1:n tasoilla on kaksi merkintää, joten uusi tehtävä ei ole ydintehtävä, ellei sille aseteta lippua (osa 4).

## 1. Lähtötilanne (luettu tiedostoista)

- `docs/exercise-types.md` tyyppi 5 "Suuruusluokka": `choices`, joiden arvot ovat 10–100 kertaa toisistaan; väärien vaihtoehtojen palaute kertoo päättelyn, joka antaa kyseisen suuruusluokan. Tyyppi 1 (`choices` + `reasons`) on valmis kaksivaiheinen muoto. Pilotti FY1 "yksi tyyppi per luku" (2026-11-05) on jo olemassa; tämä lisää tyypin 5 sisältöä, ei uutta tyyppiä.
- `lint_lesson.py` `exercise_choice_errors`: 3–5 vaihtoehtoa, tasan yksi `correct`, jokaisella oma palaute, `unit` tyhjä, `answer` = oikean vaihtoehdon teksti sana sanalta; `reasons` samoin; `reason_prompt` vain `reasons`in kanssa. `check_solutions.py`: tehtävä, jonka `answer` on merkkijono, tarvitsee `**Kysytty:**`, `**Periaate:**` ja `**Mallivastaus:**`; muita lihavoituja otsikoita saa lisätä (esim. `**Kuvaajan lukeminen:**` on jo käytössä).
- `answers.py`: valintatehtävillä ei ole lukuarvoa (`fy1-6`: "L1-06, L1-07 are multiple choice (no number)"). `check_answers_py` käy läpi vain exercises.json:n tehtävät, joilla on numeerinen `answer`, ja lisäavaimet tulosteessa eivät riko tarkistusta; **tämä pitää todeta PR 1:ssä ajamalla lint**, ei oleteta (jos lisäavain kaatuu, vartija kirjoitetaan pelkkänä `assert`ina ilman tulostetta, mikä riittää).
- FY1:n opetettu sääntö (`fy1-1/lesson.md`, "Suuruusluokka kertoo karkean koon"): kerroin alle noin 3 → $10^{n}$, yli noin 3 → $10^{n+1}$. Tehtävät noudattavat samaa sääntöä.
- Ydintehtävät: `core_ids` (`build.py`): tasolla, jolla on yksikin `"core"`-merkintä, ydintehtäviä ovat vain merkityt; FY1:n tasoilla 1 ja 2 on kaksi merkintää kummallakin (fy1-1: L1-02, L1-04; L2-01, L2-06).
- `docs/mafy-arvot.tsv`: 72 riviä, kaikki `VERIFIED`; rivit on avainnettu lukuun, mutta arvo on käytettävissä missä tahansa tehtävässä (esim. ilman tiheys on rivillä fy4-15, ei fy1-7:ssä). Tässä suunnitelmassa käytetyt rivit: ilman tiheys $1{,}29\,\text{kg/m}^3$ ($0\,^\circ\text{C}$; vaihtoehto $1{,}226\,\text{kg/m}^3$, $15\,^\circ\text{C}$), normaali-ilmanpaine $101\,325\,\text{Pa}$, meriveden tiheys, ilman läpilyöntikestävyys $3{,}0\,\text{kV/mm}$.
- Kaikissa kursseissa on jo vähintään 20 tehtävää per luku (`exercise_bank.py FY1`), joten lisäys ei muuta tehtäväpankin hälytysrajoja.

## 2. Rajaukset

- Ei palvelinta, ei tietojen keruuta, ei kirjautumista (`CLAUDE.md` "Never"): tarkistus on selaimessa valintana, kuten kaikki `choices`-tehtävät; mitään ei tallenneta.
- **Ei uutta käyttöliittymätekstiä.** Tehtävä on sisältöä (tehtävän teksti, vaihtoehdot, palautteet, mallivastaus); sivun otsikot, tunnisteet ja painikkeet ovat ennallaan. Mitään uutta merkintää ("Arvio", "Fermi") ei lisätä ilman opettajan lupaa (päätös 8).
- Ei kopioida YTL:n tai oppikirjojen tehtäviä; tehtävät ovat alkuperäisiä.
- Jokainen tehtävä katselmoidaan: fysiikka, pedagogiikka, ulkoasu, ja kaikki kolme kieltä (fi, en, fi-easy). Katselmoinnit kulkevat `/exercises`-putken omien sääntöjen mukaan.
- Numerot ja yksiköt LaTeXina myös tehtävän ja vaihtoehtojen proosassa; merkinnät MAFYn mukaan ($p$, $A$, $F$, $\rho$, $m$, $V$, $U$, $E$, $d$). Vaihtoehtojen luvut ovat samat kaikilla kielillä (`check_i18n.py`: en ja fi-easy -luvut identtiset fi:n kanssa), joten vaihtoehdot kirjoitetaan kymmenpotensseina $10^{n}\,\text{yksikkö}$ ilman desimaaleja.
- 360 px: vaihtoehdot ovat lyhyitä (yksi LaTeX-lauseke), `reasons`-vaihtoehto enintään noin 110 merkkiä (kaksi riviä puhelimella), `check_layout.py` tarkistaa sivun kuten ennenkin.

## 3. Tehtävän rakenne tyyppinä 5

### 3.1 Kenttäesimerkki `exercises.json` (taso 1, yksivaiheinen)

```json
{
  "id": "fy1-7-L1-10",
  "level": 1,
  "text": "Koulun tavallisen luokkahuoneen lattia-ala on noin $60\\,\\text{m}^2$. Arvioi ensin päässä, minkä suuruusluokan massa huoneen ilmalla on.",
  "kind": ["model", "reasoning"],
  "core": true,
  "answer": "$10^{2}\\,\\text{kg}$",
  "unit": "",
  "tolerance": 0.02,
  "choices": [
    { "text": "$10^{1}\\,\\text{kg}$", "feedback": "Tämä vaatisi, että ilman tiheys olisi vain noin $0{,}06\\,\\text{kg/m}^3$, eli parikymmentä kertaa pienempi kuin MAFYn arvo $1{,}29\\,\\text{kg/m}^3$. Ilma on ohutta, mutta sillä on massaa: $1\\,\\text{m}^3$ painaa jo yli kilon." },
    { "text": "$10^{2}\\,\\text{kg}$", "feedback": "Oikein: tilavuus on noin $60\\,\\text{m}^2 \\cdot 3\\,\\text{m} = 180\\,\\text{m}^3$ ja ilman tiheys noin $1\\,\\text{kg/m}^3$, joten massa on satoja kiloja.", "correct": true },
    { "text": "$10^{3}\\,\\text{kg}$", "feedback": "Tämä vaatisi tiheyden noin $5{,}6\\,\\text{kg/m}^3$, nelinkertaisen MAFYn arvoon nähden. Tarkista, ettei tilavuus tai tiheys ole kymmenkertaistunut." },
    { "text": "$10^{5}\\,\\text{kg}$", "feedback": "Tämä on massa, jos huoneen täyttäisi vesi ($1000\\,\\text{kg/m}^3 \\cdot 180\\,\\text{m}^3 = 1{,}8\\cdot10^{5}\\,\\text{kg}$). Ilman tiheys on tuhannesosa veden tiheydestä." }
  ]
}
```

Valinnat: `"core": true` (päätös 1); `kind` käyttää nykyisiä arvoja `model` ja `reasoning` (ei uutta `EXERCISE_KINDS`-arvoa, päätös 11); `unit` tyhjä, `tolerance` vain skeeman vuoksi.

### 3.2 Kaksivaiheinen muoto (`reasons`, taso 2)

Kenttämuoto on tyypin 1 (`reasons` + `reason_prompt`, ks. `fy1-6-L2-08`). Vaihe 1 valitsee suuruusluokan, vaihe 2 päättelyn, joka tuottaa sen; väärät päättelyt ovat tyypillisiä virhekäsityksiä. Esimerkki osassa 3.4.

### 3.3 Vaihtoehtojen suunnittelusääntö

- 4 vaihtoehtoa, väli 10–100 kertaa (esim. $10^{1}, 10^{2}, 10^{3}, 10^{5}$). Oikea vaihtoehto ei ole aina toiseksi pienin eikä toiseksi suurin.
- Jokainen väärä vaihtoehto vastaa nimettävää päättelyvirhettä (yksikkö- tai kymmenpotenssivirhe, väärä kaava, virheellinen oletus, "ilma ei paina mitään") ja palaute **laskee virheen seurauksen**: "tämä vaatisi tiheyden $5{,}6\,\text{kg/m}^3$". Silloin palaute on tarkistuskeino, ei pelkkä "väärin".
- Ei "en osaa sanoa" -vaihtoehtoa; ei vaihtoehtoa, joka vain rajaa lukua ("yli $10^{3}$").

### 3.4 Kolme kokonaista esimerkkiä

Kaikki kolme noudattavat R1/R2:ta (osa 5); luvut tarkistettu laskemalla.

#### Esimerkki A. FY1, *Tiheys* ($m = \rho V$), taso 1

Tehtävä ja vaihtoehdot: osan 3.1 JSON. Viitearvio: $V = A\,h = 60\,\text{m}^2 \cdot 3\,\text{m} = 180\,\text{m}^3$, $m = \rho V = 1{,}29\,\text{kg/m}^3 \cdot 180\,\text{m}^3 = 232\,\text{kg} = 2{,}3\cdot10^{2}\,\text{kg}$. Puolustettava vaihteluväli: $h = 2{,}5\ldots3{,}5\,\text{m}$, $\rho = 1{,}2\ldots1{,}29\,\text{kg/m}^3$ → $180\ldots271\,\text{kg}$; kaikki alle 300, siis $10^{2}\,\text{kg}$. R1: kerroin 2,32 ei ole välillä 2,5…3,5.

`solutions.md`:

```markdown
## fy1-7-L1-10
**Kysytty:** ilmamassan $m$ suuruusluokka luokkahuoneessa.
**Periaate:** Ilmalla on tiheys, joten ilmamäärän massa on tiheys kertaa tilavuus, $m = \rho V$. Suuruusluokan arvioimiseen ei tarvita tarkkoja mittoja: riittää, että tilavuus ja tiheys ovat oikeaa kymmenpotenssia.
**Mallivastaus:**
**Oletukset.** Lattia-ala $A = 60\,\text{m}^2$ (annettu). Huoneen korkeus $h \approx 3\,\text{m}$ (arkikokemus: oven korkeus on noin $2\,\text{m}$ ja katto on oven yläpuolella lähes puolitoista oven korkeutta; järkevä väli $2{,}5\ldots3{,}5\,\text{m}$). Ilman tiheys $\rho = 1{,}29\,\text{kg/m}^3$ (MAFY, normaalipaine ja $0\,^\circ\text{C}$; huoneessa lämpimämpää, $15\,^\circ\text{C}$:ssa MAFY antaa $1{,}226\,\text{kg/m}^3$).
**Kaava symbolein.** $V = A\,h$ ja $m = \rho V = \rho A h$.
**Arvio päässä.** $\rho \approx 1\,\text{kg/m}^3$ ja $V \approx 200\,\text{m}^3$ antavat $m \approx 2\cdot10^{2}\,\text{kg}$, siis noin $10^{2}\,\text{kg}$.
**Tarkempi lasku.** $V = 60\,\text{m}^2 \cdot 3\,\text{m} = 180\,\text{m}^3$ ja $m = 1{,}29\,\text{kg/m}^3 \cdot 180\,\text{m}^3 = 232\,\text{kg} = 2{,}3\cdot10^{2}\,\text{kg}$. Kerroin 2,3 on alle 3, joten suuruusluokka on $10^{2}\,\text{kg}$.
**Vastaus:** $10^{2}\,\text{kg}$.
**Järkevyys:** Eri oletuksilla ($h = 2{,}5\ldots3{,}5\,\text{m}$, $\rho = 1{,}2\ldots1{,}29\,\text{kg/m}^3$) tulos on $180\ldots270\,\text{kg}$ eli aina sama suuruusluokka. Luku on järkevä: pienen auton massa on noin $10^{3}\,\text{kg}$, ja luokan ilma painaa kymmenesosan siitä, koska ilma on tuhat kertaa vettä ohuempaa mutta huone on iso.
```

`answers.py` (vain lintin vartija; ei lisää tulostettavaa):

```python
# fy1-7-L1-10 (suuruusluokkatehtävä): viitearvio ja puolustettavat ääripäät (R1, R2)
ref = 1.29 * 60 * 3.0;  lo = 1.2 * 60 * 2.5;  hi = 1.29 * 60 * 3.5
assert decade(lo) == decade(ref) == decade(hi) == 2 and not 2.5 <= mant(ref) < 3.5
```

(`mant` ja `decade` ovat tehtävän omat kaksi apufunktiota `answers.py`:n alussa; katso osa 5.)

#### Esimerkki B. FY3, *Paine ja hydrostaattinen paine*, taso 2, kaksivaiheinen

```json
{
  "id": "fy3-4-L2-12",
  "level": 2,
  "text": "Pidät kämmentäsi vaakasuorassa. Ilmakehän paine on noin $10^{5}\\,\\text{Pa}$. Arvioi ensin päässä, minkä suuruusluokan voima ilmakehästä painaa kämmenesi yläpintaa.",
  "kind": ["model", "reasoning"],
  "answer": "$10^{3}\\,\\text{N}$",
  "unit": "",
  "tolerance": 0.02,
  "choices": [
    { "text": "$10^{1}\\,\\text{N}$", "feedback": "Tulos syntyy, jos kämmenen alaksi $100\\,\\text{cm}^2$ muuntaa väärin: $1\\,\\text{cm}^2 = 10^{-4}\\,\\text{m}^2$, ei $10^{-6}\\,\\text{m}^2$ (se on $1\\,\\text{mm}^2$). Silloin ala olisi $10^{-4}\\,\\text{m}^2$ ja voima vain noin $10\\,\\text{N}$." },
    { "text": "$10^{3}\\,\\text{N}$", "feedback": "Oikein: kämmenen ala on noin $100\\,\\text{cm}^2 = 10^{-2}\\,\\text{m}^2$, joten $F = pA \\approx 10^{5}\\,\\text{Pa} \\cdot 10^{-2}\\,\\text{m}^2 = 10^{3}\\,\\text{N}$ (noin sadan kilon paino).", "correct": true },
    { "text": "$10^{5}\\,\\text{N}$", "feedback": "Tämä syntyy, jos $100\\,\\text{cm}^2$ muuntaa $1\\,\\text{m}^2$:ksi (väärä kerroin $10^{-2}$ eikä $10^{-4}$). Ala $1\\,\\text{m}^2$ on $10\\,000\\,\\text{cm}^2$, ison pöydän kokoinen, ei kämmen." },
    { "text": "$10^{7}\\,\\text{N}$", "feedback": "Tässä paine on jaettu alalla: $10^{5}/10^{-2}$. Yksikkö paljastaa virheen: $\\text{Pa}/\\text{m}^2$ ei ole newton. Voima on paine kertaa ala." }
  ],
  "reason_prompt": "Mikä päättely tuottaa vastauksesi?",
  "reasons": [
    { "text": "Ilmanpaine on niin pieni, ettei se aiheuta merkittävää voimaa.", "feedback": "Voimaa ei tunne, koska ilma painaa kämmenen alapintaa yhtä paljon ylöspäin ja voimat kumoavat toisensa. Yksin yläpinnalle voima on silti noin tuhat newtonia." },
    { "text": "Paine $10^{5}\\,\\text{Pa}$ tarkoittaa, että voima on $10^{5}\\,\\text{N}$ millä tahansa pinnalla.", "feedback": "Paine on voima pinta-alaa kohti, joten voima riippuu alasta: $F = pA$. Pienellä alalla voima on pieni." },
    { "text": "Voima on paine kertaa ala, $F = pA$, ja kämmenen ala on noin $100\\,\\text{cm}^2 = 10^{-2}\\,\\text{m}^2$.", "feedback": "Oikein: kaava $F = pA$ ja ala oikein neliömetreiksi muunnettuna antavat suuruusluokan $10^{3}\\,\\text{N}$.", "correct": true },
    { "text": "Voima on paine jaettuna pinta-alalla, $F = p/A$.", "feedback": "Paine määritellään $p = F/A$, josta $F = pA$. Jakolasku antaisi yksikön $\\text{N/m}^4$." }
  ]
}
```

Viitearvio: $F = pA = 101\,325\,\text{Pa} \cdot 0{,}010\,\text{m}^2 = 1{,}01\cdot10^{3}\,\text{N}$ (MAFY: normaali-ilmanpaine $101\,325\,\text{Pa}$). Vaihteluväli ala $60\ldots120\,\text{cm}^2$ → $608\ldots1216\,\text{N}$, kaikki $10^{3}\,\text{N}$. R1: kerroin 1,01 kunnossa.

`solutions.md`:

```markdown
## fy3-4-L2-12
**Kysytty:** ilmakehän kämmenen yläpintaan kohdistaman voiman $F$ suuruusluokka.
**Periaate:** Paine on voima pinta-alaa kohti, $p = F/A$, joten pintaan kohdistuva voima on $F = pA$. Ilma painaa joka suunnasta, ja tässä kysytään vain yläpinnan voimaa.
**Mallivastaus:**
**Oletukset.** Ilmanpaine $p = 101\,325\,\text{Pa}$ (MAFY, normaali-ilmanpaine; tehtävässä pyöristetty $10^{5}\,\text{Pa}$). Kämmenen ala: leveys noin $9\,\text{cm}$ ja pituus noin $11\,\text{cm}$, eli $A \approx 100\,\text{cm}^2$ (arkikokemus: oma kämmen paperin päällä; järkevä väli $60\ldots120\,\text{cm}^2$).
**Muunnos.** $1\,\text{cm} = 10^{-2}\,\text{m}$, joten $1\,\text{cm}^2 = 10^{-4}\,\text{m}^2$ ja $100\,\text{cm}^2 = 10^{-2}\,\text{m}^2$.
**Kaava symbolein.** $F = pA$.
**Arvio päässä.** $F \approx 10^{5}\,\text{Pa} \cdot 10^{-2}\,\text{m}^2 = 10^{3}\,\text{N}$.
**Tarkempi lasku.** $F = 101\,325\,\text{Pa} \cdot 0{,}010\,\text{m}^2 = 1{,}01\cdot10^{3}\,\text{N}$.
**Vastaus:** $10^{3}\,\text{N}$; perustelu $F = pA$ ja ala neliömetreinä.
**Järkevyys:** Ala $60\ldots120\,\text{cm}^2$ antaa $0{,}6\ldots1{,}2\,\text{kN}$, aina sama suuruusluokka. Voima vastaa noin sadan kilon painoa, mutta kämmentä ei litistä, koska ilma painaa myös alapintaa yhtä paljon ylöspäin ja nettovoima on lähes nolla.
```

`answers.py`: `ref = 101325*0.010; lo = 101325*0.006; hi = 101325*0.012; assert decade(lo)==decade(ref)==decade(hi)==3 and not 2.5 <= mant(ref) < 3.5`.

#### Esimerkki C. FY6, *Homogeeninen sähkökenttä*, taso 1

```json
{
  "id": "fy6-11-L1-12",
  "level": 1,
  "text": "Kun riisut villapaidan pimeässä, kipinä hyppää ilman läpi noin $5\\,\\text{mm}$:n matkan. Arvioi ensin päässä, minkä suuruusluokan jännite kipinään tarvitaan.",
  "kind": ["model", "reasoning"],
  "answer": "$10^{4}\\,\\text{V}$",
  "unit": "",
  "tolerance": 0.02,
  "choices": [
    { "text": "$10^{2}\\,\\text{V}$", "feedback": "Tämä on kodin pistorasian jännite ($230\\,\\text{V}$), joka ei hyppää ilman läpi. Jännite $230\\,\\text{V}$ viiden millimetrin raossa tekisi kentän $230\\,\\text{V}/5\\,\\text{mm} = 0{,}046\\,\\text{kV/mm}$, kun ilma pettää vasta noin $3{,}0\\,\\text{kV/mm}$." },
    { "text": "$10^{3}\\,\\text{V}$", "feedback": "Tämä vaatisi, että ilma pettäisi jo kentällä $0{,}2\\,\\text{kV/mm}$, noin viisitoista kertaa heikommalla kuin MAFYn läpilyöntikestävyys $3{,}0\\,\\text{kV/mm}$." },
    { "text": "$10^{4}\\,\\text{V}$", "feedback": "Oikein: ilma pettää kentällä noin $E = 3{,}0\\,\\text{kV/mm}$, joten $U = Ed = 3{,}0\\,\\text{kV/mm} \\cdot 5\\,\\text{mm} = 15\\,\\text{kV}$, noin kymmeniä tuhansia voltteja.", "correct": true },
    { "text": "$10^{7}\\,\\text{V}$", "feedback": "Tässä millimetrit ovat muuttuneet metreiksi: $3{,}0\\,\\text{MV/m} \\cdot 5\\,\\text{m} = 1{,}5\\cdot10^{7}\\,\\text{V}$ olisi salaman kokoluokkaa. Matka on $5\\,\\text{mm} = 5\\cdot10^{-3}\\,\\text{m}$." }
  ]
}
```

Viitearvio $U = Ed = 3{,}0\cdot10^{6}\,\text{V/m} \cdot 5{,}0\cdot10^{-3}\,\text{m} = 1{,}5\cdot10^{4}\,\text{V}$; matka $4\ldots6\,\text{mm}$ → $12\ldots18\,\text{kV}$, kaikki $10^{4}\,\text{V}$. R1 kunnossa (1,5). Mallivastauksen **Järkevyys** sanoo, että taulukkoarvo on tasaiselle kentälle ja terävien kohtien lähellä kipinä syntyy pienemmällä jännitteellä, joten luku on yläraja-arvio; fysiikkakatselmointi päättää, riittääkö se vai vaihdetaanko tilanne. Mallivastaus noudattaa samaa rakennetta kuin A ja B (Oletukset · Kaava symbolein · Arvio päässä · Tarkempi lasku · Vastaus · Järkevyys).

## 4. Tehtävien paikka luvussa

- Tehtävä on luvun *Tehtävät*-vaiheen **tason 1 tai 2 ensimmäinen tehtävä** ja ydintehtävä (`core: true`). Sivupohja näyttää ydintehtävät avoimessa kortissa ennen muita, joten arvio tulee ennen luvun laskutehtäviä ("ensin arvio, sitten lasku"). Muuta paikkaa tai tunnistetta ei tarvita eikä lisätä.
- **Ydintehtävälaskuri**: tasolla, jolla on `core`-merkintä, vain merkityt ovat ydintehtäviä (`core_ids`). Suositus: uusi tehtävä saa `"core": true` ja yksi nykyisistä kahdesta ydinmerkinnästä siirretään pois (ydintehtäviä pysyy kaksi); siirrettävä on se, jonka ydintehtäväarvo on heikompi (kirjoittaja perustelee PR:ssä). Vaihtoehto: kolme ydintehtävää tasolla.
- Tehtävä ei saa toistaa saman luvun jo olemassa olevaa laskutehtävää samalla luvulla (esim. fy1-1:n L2-04 "montako Maata mahtuu Aurinkoon" on jo suhdetehtävä); kirjoittaja tarkistaa tehtäväluettelon ennen kirjoittamista.
- Pohdinta- ja Ennusta-vaiheet (inquiry.json) eivät muutu: ne ovat eri putki (`/lesson`), eikä suuruusluokkatehtävä korvaa luvun ennustetta.

## 5. Vaihtoehtoiset vastaukset ja oletukset

### 5.1 Kaksi sääntöä, jotka vartioidaan `answers.py`:ssä

- **R1 (raja):** viitearvion kerroin $a$ ($1 \le a < 10$) ei ole välillä $2{,}5 \le a < 3{,}5$. Perustelu: FY1-luvun sääntö "alle noin 3 → $10^{n}$" ja B 230 päätös 4 (suuruusluokan väli 2,5…3,5 pois pohjasta). Näin raja ei ole lähellä, vaikka oppilas pyöristäisi vähän eri tavoin.
- **R2 (puolustettavat ääripäät):** kirjoittaja listaa jokaisen oletuksen järkevän vaihteluvälin (ala $60\ldots120\,\text{cm}^2$, korkeus $2{,}5\ldots3{,}5\,\text{m}$, tiheys $1{,}2\ldots1{,}29\,\text{kg/m}^3$) ja laskee pienimmän ja suurimman tuloksen; molemmat pyöristyvät samaan kymmenpotenssiin kuin viitearvio (kerroin $<3$ → $10^{n}$, muuten $10^{n+1}$). Jos ei, tehtävä kirjoitetaan uudelleen (oletus annetaan tehtävässä, vaihteluväli kavennetaan tai tilanne vaihdetaan).

Apufunktiot (kopioidaan jokaisen tehtävän `answers.py`:n alkuun, ei jaettua koodia):

```python
import math
def mant(x): return x / 10 ** math.floor(math.log10(x))
def decade(x): n = math.floor(math.log10(x)); return n if mant(x) < 3 else n + 1
```

`lint_lesson.py` ajaa `answers.py`:n, joten rikkoutunut vartija näkyy punaisena lintissä ja CI:ssä; lisäkoodia ei tarvita.

### 5.2 Oletusten lähde

- **MAFY-arvot:** vain `docs/mafy-arvot.tsv`:n `VERIFIED`-rivit, merkintänä MAFYn nimi ja arvo yksiköineen, ja mallivastauksessa maininta "MAFY". Uusi arvo, jota taulukossa ei ole, lisätään tsv:hen samassa PR:ssä vasta, kun kirjoittaja on lukenut sen MAFY-sivulta ja fysiikkakatselmoija on vahvistanut; muuten käytetään arkikokemusta tai arvo annetaan tehtävässä (päätös 5).
- **Arkikokemus:** jokainen muu oletus on perusteltu mallivastauksessa yhdellä lauseella tavalla, jonka oppilas voi itse tehdä ilman hakua (oven korkeus $2\,\text{m}$, oma kämmen, askelpituus). Arvo, joka vaatii hakua verkosta, annetaan tehtävässä, ei oleteta oppilaalta.
- **Kiistanalaiset oletukset pois:** ei tehtäviä, joissa vastaus riippuu mielipiteestä (suomalaisen sähkönkulutus, ihmisten tavat) eikä luvusta, jonka vaihteluväli ylittää R2:n. **Hylätty esimerkki:** "suomalaisen kerrostalokodin vuorokausikulutus joulena": $7\,\text{kWh} \approx 2{,}5\cdot10^{7}\,\text{J}$ osuu R1:n rajalle ja vaihteluväli (4…10 kWh) ylittää rajan. Toinen hylätty: "kipinän jännite $1\,\text{cm}$:n raossa" antaa kertoimen 3,0 → R1 kaatuu; sama tehtävä toimii $5\,\text{mm}$:llä (esimerkki C).
- **Mallivastaukseen kuuluu vaihteluväli:** viimeinen virke Järkevyys-kohdassa ("eri oletuksilla $180\ldots270\,\text{kg}$, sama suuruusluokka"), jotta oppilas näkee, ettei oikea vastaus riipu oletuksen tarkasta arvosta, ja jotta usea puolustettava arvio ei näytä virheeltä.

### 5.3 Muut tunnetut riskit

- **Kaksi suuruusluokkaa mahdollista:** vaihtoehdot ovat kymmenpotensseja, mutta oppilas voi päätyä kahden vaihtoehdon välille. R2 estää rajalle osuvat oletukset; lisäksi väärä vaihtoehto on aina vähintään yhden askeleen oikeasta, ja sen palaute laskee, mitä se vaatisi (osa 3.3).
- **en/fi-easy identtiset luvut:** vaihtoehdot ovat LaTeX-kymmenpotensseja yksiköineen, joten käännös ei muuta lukuja; `check_i18n.py` valvoo. Selkeän suomen versiossa oletukset ja kaava selitetään lyhyemmin, ei lisäaskelia.
- **Fermi-tehtävä on "arvaus":** oppilas voi arvata. Siksi `reasons`-muoto tasolla 2 (päättely valitaan erikseen) ja palaute, joka käyttää oppilaan vaihtoehtoa (osa 3.3). Tasolla 1 arvaus on sallittu, mutta mallivastaus näyttää, miten arvion voi tehdä.
- **Mallivastaus on liian pitkä puhelimessa:** Oletukset ja Arvio päässä ovat lyhyitä rivejä; tarkka lasku on yksi kaavaketju (mathlayout.py rivittää). 360 px:n tarkistus `check_layout.py`:llä PR:n omassa CI:ssä.

## 6. Määrä ja pilotti

### 6.1 Määrä per kurssi (arvio, kirjoittaja päättää luvuittain)

Periaate: yksi tehtävä per luku, ei väkisin luvuissa, joissa ei ole kestävää arviota (mittaus- ja kokeellisuusluvut, kokoavat luvut). Arvio ilman tehtäviä: FY1 6/8, FY2 6/8, FY3 12/16, FY4 12/16, FY5 13/17, FY6 12/16, FY7 11/16 (valon ja hiukkasten mittakaava on luonteva), FY8 11/16; **yhteensä noin 83** (±10). Taso 1 ja 2 jakautuvat noin puoliksi: yksi askel lukuarvoista = taso 1, kaksi askelta tai yksikkömuunnos = taso 2 (päätös 4).

### 6.2 Pilotti FY1: kuusi tehtävää yhdessä PR:ssä

| Luku | Aihe (ehdotus, kirjoittaja tarkistaa R1/R2) | Lähtöarvo | Taso |
|---|---|---|---|
| fy1-1 | montako vetyatomia mahtuu rinnakkain hiuksen paksuudelle ($7\cdot10^{-5}\,\text{m}$ / $10^{-10}\,\text{m}$ → $10^{6}$) | luvun oma data | 1 |
| fy1-2 | valon kulkuaika Kuuhun | MAFY: Kuun keskietäisyys $384\,400\,\text{km}$, $c$ | 2 |
| fy1-3 | veden massa täydessä kylpyammeessa | MAFY: veden tiheys; ammeen tilavuus arkikokemuksesta | 1 |
| fy1-5 | kävelyyn kuluva aika Helsingistä Tampereelle ($10^{5}\,\text{s}$) | arkikokemus: kävelyvauhti, matka annettu | 2 |
| fy1-6 | nopeus putoamisen jälkeen (aika valitaan niin, ettei kerroin osu rajalle) | MAFY: putoamiskiihtyvyys | 1 |
| fy1-7 | ilman massa luokkahuoneessa (esimerkki A) | MAFY: ilman tiheys | 1 |

**Pois pilotista:** fy1-4 (suoran sovitus, kuvaajalukutaito) ja fy1-8 (oma tutkimus): luvun sisältö ei tue Fermi-arviota. Pilotissa vähintään yksi `reasons`-tehtävä (fy1-2), jotta kaksivaiheinen muoto saa katselmoinnin.

### 6.3 Katselmointikuorma

Jokaisella tehtävällä kolme katselmointia (fysiikka, pedagogiikka, ulkoasu) ja kolme kieltä. Pilotin kuusi tehtävää kuuteen lukuun: kolme katselmoijaa per luku → noin 18 katselmointia (jos paketit voi koota yhteen luvuittain, alle puolet). Kustannus ja katselmointien tarkka määrä mitataan pilotissa ja kirjataan PR:ään; suunnitelma ei arvaile lukua. Kolme kieltä: en ja fi-easy käännetään fi:stä, ulkoasu tarkistetaan kolmella kielellä 360 px:llä. Katselmointipaketti kertoo kullekin katselmoijalle R1/R2-säännöt ja pyytää tarkistamaan, onko vaihteluväli puolustettava (fysiikka), tuottaako väärä vaihtoehto nimettävän päättelyn (pedagogiikka) ja mahtuuko vaihtoehto ja `reasons`-teksti 360 px:lle (ulkoasu).

## 7. Mitä EI tehdä

- Ei uutta tarkistuskoodia eikä uutta tehtävätyyppiä; ei numeerista syöttökenttää suuruusluokan kirjoittamiseen (oppilas valitsee, ei kirjoita).
- Ei "Arvio"- tai "Fermi"-tunnistetta kortissa eikä uutta otsikkoa (päätös 8).
- Ei vaikeustasoa 3.
- Ei pistemäärää tai tallennusta; ei ennustemuistia seuraavaan sivukäyntiin.
- Ei kahta tehtävää samassa luvussa pilotin aikana.

## 8. Toteutus pull requesteina

Jaettuja tiedostoja ei muuteta, joten kaikki PR:t ovat sisältöä ja saavat kulkea rinnakkain eri kursseilla (juuren `CLAUDE.md` sääntö 3, enintään viisi työntekijää).

| PR | Sisältö | Ehto |
|---|---|---|
| 0 | tämä suunnitelma (luonnos) | — |
| 1 | FY1-pilotti: kuusi tehtävää `exercises.json`, `solutions.md`, `answers.py` (R1/R2-vartijat); `docs/exercise-types.md` tyypin 5 rivi lyhyellä viitteellä tähän suunnitelmaan ja R1/R2:een; kolme kieltä; `/exercises`-putken katselmoinnit | opettaja hyväksyy päätökset 1–11 |
| 2 | FY2 (kuusi tehtävää) | PR 1 yhdistetty ja opettaja hyväksynyt pilotin sivut |
| 3–7 | FY3, FY4, FY5, FY6, FY7–FY8 (yksi PR per kurssi, FY7 ja FY8 erikseen jos kuorma kasvaa) | PR 2 yhdistetty; kurssit eri työntekijöille rinnakkain |

Jokainen PR poistaa oman osansa työjonosta samassa PR:ssä (`tyojono.md`-sääntö). Kunkin kurssin PR:ssä yksi läpikäynti per kurssi (työjono 0f): jos kurssilla on muita avoimia mekaanisia kohtia, ne tehdään samassa PR:ssä.

## 9. Mitä tämä suunnitelma ei ratkaise

- Onko tehtävä riittävän vaikea tasolle 2 vai tarvitaanko myöhemmin tason 3 -variantti (Fermi-ketju, kaksi tuntematonta): ei tässä.
- Kuuluuko suuruusluokan arviointi myös YO-kokeen taitoihin (tyyppi 5 on `docs/exercise-types.md`:ssä YO-taitoja varten); tässä käsitellään vain kirjan tehtäviä.
- Sivullinen havainto: `docs/hyvaksynnat.md` ei vielä sisällä B 248:aa, ja PR:t #1106 ja #1107 ovat avoimia; päätökset viittaavat nimeen "B 248" vasta, kun koordinaattori on kirjannut sen.

## 10. Päätettävät asiat (numeroituna, suositus ensin)

| # | Kysymys | Vaihtoehdot | Suositus |
|---|---|---|---|
| 1 | Onko tehtävä ydintehtävä? | (a) `core: true`, yksi nykyinen merkintä siirtyy pois, ydintehtäviä kaksi tasolla; (b) kolmas ydintehtävä; (c) ei ydintehtävä (ensimmäinen avoin kortti ei ole se) | **(a)**: arvio on luvun ensimmäinen avoin kortti, kuten "ensin arvio, sitten lasku" vaatii; (b) lisää avointen korttien määrää puhelimella |
| 2 | Yksi- vai kaksivaiheinen? | (a) taso 1 yksivaiheinen, taso 2 `reasons`; (b) aina yksivaiheinen; (c) aina kaksivaiheinen | **(a)**: tasolla 2 oletusten päättely on pointti, ja `reasons` vähentää arvauksen; tasolla 1 teksti pysyy lyhyenä |
| 3 | Vaihtoehtojen muoto | (a) pelkät kymmenpotenssit $10^{n}$ yksiköineen, viitearvion kerroin ei välillä 2,5…3,5; (b) vaihtoehdot keskitetty vastaukseen ($3\cdot10^{4}$, $3\cdot10^{5}$) | **(a)**: sama kuin FY1-luvun sääntö; (b) paljastaa kertoimen ja kuulostaa tarkkuudelta, jota tehtävä ei halua |
| 4 | Tasot | (a) kirjoittaja valitsee askelmäärän mukaan, noin puoliksi tasot 1 ja 2; (b) FY1–FY2 taso 1, FY3– taso 2 | **(a)** |
| 5 | Uusi MAFY-arvo | (a) uusi tsv-rivi vain luetusta ja fysiikkakatselmoijan vahvistamasta arvosta, muuten arkikokemus tai arvo annetaan; (b) vain nykyiset 72 riviä | **(a)** |
| 6 | Arkikokemuksen oletus | (a) sallittu, kun perustelu ja vaihteluväli on mallivastauksessa ja R2 täyttyy; (b) vain annetut arvot | **(a)**: ilman omia oletuksia tehtävä ei ole arvio |
| 7 | Puolustettavat vaihtoehtoiset vastaukset | (a) R1 + R2 `answers.py`:n `assert`eina, vaihteluväli mallivastauksessa; (b) vain katselmoijan tarkistus | **(a)**: sama vartija toimii jokaisessa kurssissa ilman jaettua koodia |
| 8 | Näkyvä merkintä kortissa | (a) ei mitään, "Arvioi" on tehtävätekstin verbi; (b) tunniste "Arvio" | **(a)**: yleinen UI-linja (ei uutta tekstiä); (b) vaatii opettajan luvan ja `lang/`-muutoksen |
| 9 | PR-jako | (a) yksi PR per kurssi, FY1 pilottina; (b) yksi PR per luku | **(a)**: sama kuin työjono 0f (yksi läpikäynti per kurssi); (b) nostaisi katselmoinnit |
| 10 | Pilotin portti | (a) opettaja hyväksyy FY1-sivut (kolme kieltä, 360 px) ennen muita kursseja; (b) FY2 alkaa heti rinnakkain | **(a)**: ensimmäinen mittaus kustannuksesta ja palautteen laadusta |
| 11 | `kind`-arvo ja dokumentointi | (a) nykyiset `model` ja `reasoning`, `exercise-types.md`:n rivi 5 saa viitteen tähän; (b) uusi `kind` "estimate" | **(a)**: (b) vaatisi `courses.py`:n muutoksen (jaettu, yksin) |

## 11. Riskit ja avoimet kohdat

- **R1/R2 eivät takaa fysiikkaa:** ne estävät vain rajatapaukset; oletusten järkevyyden tarkistaa fysiikkakatselmoija. Esimerkki C:n läpilyöntijännite on karkea (taulukkoarvo tasaiselle kentälle), joten fysiikkakatselmointi voi vaatia tilanteen vaihtoa.
- **Kuvitteelliset arkiarvot:** "kämmenen ala $100\,\text{cm}^2$" ja "huoneen korkeus $3\,\text{m}$" ovat tässä suunnitelmassa laskettuja esimerkkejä, eivät mitattuja; kirjoittaja ja katselmoija tarkistavat ne ennen kuin ne menevät sivulle.
- **`answers.py`-lisäavaimet:** oletus siitä, että lint ei kaadu lisätulosteeseen, on todettava PR 1:ssä; siksi vartijat ovat `assert`eja, eivät tulostetta.
- **Kuormaero:** `reasons` pidentää korttia 360 px:llä; mitataan pilotissa `check_layout.py`:llä ja katselmoinnilla.
- **Päällekkäisyys olemassa olevien tehtävien kanssa:** kirjoittaja tarkistaa luvun nykyisen tehtäväluettelon.
- **Ei tehty tässä PR:ssä:** ei repoon prototyyppiä; esimerkkien R1/R2-luvut on laskettu irrallisella lyhyellä Python-laskulla, joka ei kuulu PR:ään.

## 12. Työjonokohta (koordinaattori vie `docs/tyojono.md`:ään; ei muokata tässä PR:ssä)

```markdown
## 50. Suuruusluokkatehtävät, pilotti FY1 (opettaja 2026-12-05, B 248; suunnitelma `docs/audits/2026-12-05-suuruusluokkatehtavat-suunnitelma.md`)
Päätökset B 248 (nykyinen tyyppi 5, `reasons` mahdollinen, ei uutta tarkistuskoodia; tasot 1 ja 2; yksi per luku; pilotti FY1; MAFY `VERIFIED` ja perusteltu arkikokemus) ja suunnitelman päätökset 1–11 odottavat opettajaa. PR-jako suunnitelman osassa 8: ei jaettuja tiedostoja, kaikki PR:t ovat sisältöä.
50.1 FY1-pilotti: kuusi tehtävää (fy1-1, 2, 3, 5, 6, 7), `exercises.json`, `solutions.md`, `answers.py` (R1/R2-vartijat), `docs/exercise-types.md` tyypin 5 viite; kolme kieltä, kolme katselmointia; luonnos-PR (`/exercises`).
50.2 FY2 (kuusi tehtävää), vasta kun 50.1 on yhdistetty ja opettaja on hyväksynyt pilotin sivut.
50.3–50.7 FY3, FY4, FY5, FY6, FY7–FY8: yksi PR per kurssi, eri kurssit rinnakkain.
Reunaehdot: ei palvelinta eikä tietojen keruuta; ei uutta käyttöliittymätekstiä; mallivastaus näyttää oletukset, arvot ja järkevyyden; merkintä MAFY; 360 px; R1/R2 vartioidaan `answers.py`:ssä.
```
