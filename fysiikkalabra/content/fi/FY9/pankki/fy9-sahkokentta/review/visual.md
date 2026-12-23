VERDICT: PASS
CONTENT-HASH: 62e845ff956f6783

Kierros 1. Yksikkö fy9-sahkokentta, 28 tehtävää, fi, fi-easy ja en; sivua ei ole, joten arvioitiin lähdeteksti ja 15 viitattua kuvaa (13 eri kuvaa; renderöity `figcat.py render`, katsottu Chromella ilman sivuston CSS:ää ja KaTeXia, joten kaavioiden johdot ja LaTeX-nimiöt eivät näy oikein, ja ne arvioitiin kuvausten perusteella). Skriptillä kaikissa kolmessa kielessä: `$`-parit parilliset, ei ohjausmerkkejä, `\text` ehjä, ei paljaita yksiköitä, ei `×`, desimaalipilkku fi/fi-easy ja piste en. Luvut, vastaukset, oikeat vaihtoehdot ja virhearvot täsmäävät kolmen kielen välillä. Kuvien luvut täsmäävät kysymyksiin (p-3, p-6, p-8, p-11, p-14, p-18, p-22, p-23, p-24, p-25, p-26), eikä yksikään kuva paljasta vastausta.

## Blocking
- [Major] p-21 (fi, fi-easy, en) — Sijoitus: $C = \ldots = 2{,}1 \cdot 10^{-9}\,\text{F}$ ja seuraavassa rivissä $Q = 2{,}125 \cdot 10^{-9}\,\text{F} \cdot 12\,\text{V} = 2{,}55 \cdot 10^{-8}\,\text{C} = 25\,\text{nC}$ — kapasitanssi pyöristyy kesken ketjun eri arvoon kuin jatkossa käytetty, ja lopputulos "25 nC" on ristiriidassa vastauksen $25{,}5\,\text{nC}$ ja omien välivaiheiden $2{,}55 \cdot 10^{-8}\,\text{C}$ kanssa — oppilas näkee, että tulos ei vastaa palautetta — korjaus: "$C = \ldots = 2{,}125 \cdot 10^{-9}\,\text{F}$ ja $Q = 2{,}125 \cdot 10^{-9}\,\text{F} \cdot 12\,\text{V} = 2{,}55 \cdot 10^{-8}\,\text{C} \approx 26\,\text{nC}$" tai pidä $25{,}5\,\text{nC}$ (en: 2.125, 25.5 nC).
- [Major] p-27 Päätelmä (fi, fi-easy, en) — "uusi kapasitanssi on $3{,}0\,C$" ja "$\dfrac{Q}{3{,}0\,C}$": ohut väli ja pystykirjain C näyttävät luvulta 3,0 coulombia, vaikka C on kapasitanssi — yksikön ja suureen sekaannus tehtävässä, jossa kysytään juuri jännitettä ja varausta — korjaus: "$3{,}0 \cdot C$" ja "$\dfrac{Q}{3{,}0 \cdot C}$" (en "$3.0 \cdot C$").

## Polish
- [Minor] p-9 fi — "Laske sähkökentän tekemä työ joulea." — "jouleina" (fi-easy on oikein).
- [Minor] p-19 Sijoitus (kaikki kielet) — `\text{N·m}^2` sisältää merkin ·; käytä `\text{N}\cdot\text{m}^2/\text{C}^2`. Järkevyys-rivin tarkistuslaskussa ei ole yksiköitä ($8{,}99 \cdot 10^{9} \cdot (30 \cdot 10^{-9})^2 / 0{,}090^2$); lisää $\text{N}\cdot\text{m}^2/\text{C}^2$, $\text{C}$ ja $\text{m}$.
- [Minor] p-18, p-25 (fi, fi-easy) — välit "$4\ldots 16\,\text{min}$"; suomalainen kirjoitustapa on "$4$–$16\,\text{min}$" (en käyttää jo sanoja).
- [Minor] p-21 Järkevyys fi — "Eriste kolminkertaistaa kapasitanssin ja saman jännitteen varauksen" on epäselvä; "…ja samalla jännitteellä myös varauksen".
- [Minor] p-6 Järkevyys fi — "koska kenttä on joka kohdassa sama" sekoittaa: "koska kenttä pallon kohdalla on sama ja voima on suoraan verrannollinen varaukseen". Sama tehtävässä p-13 palaute "verrannollinen luvun $1/d$ … kanssa": "kääntäen verrannollinen etäisyyteen $d$, ei sen neliöön".

Kierros 2. Tarkistettu diff `HEAD~1` kaikissa kolmessa kielessä ja skriptillä uudelleen (JSON ehjä, `$`-parit parilliset, ei `×`). Blocking-kohdat korjattu: p-21 `C = 2{,}125 \cdot 10^{-9}\,\text{F}` ja `Q \approx 25{,}5\,\text{nC}` (fi, fi-easy, en) täsmäävät vastaukseen; p-27 `3{,}0 \cdot C` ja `\dfrac{Q}{3{,}0 \cdot C}` (kaikki kielet). Lisäksi p-21 fi Järkevyys ja p-27:n täyttää-välin-kokonaan -lisäys sekä protoni-feedback ovat sujuvia. Blocking: ei ole. Jäljellä Polish-kohdat kierrokselta 1 (mm. p-19 `\text{N·m}^2` on yhä, vain Minor); kuvia ei tarvinnut katsoa uudelleen, koska diff ei muuta kuvia.

Kierros 3. Diff HEAD~1 on vain p-19:n ratkaisun `\text{N·m}^2` -> `\text{N} \cdot \text{m}^2` (fi, fi-easy, en); mikään muu ei muuttunut. Kaikki 854 `$...$`-lauseketta kolmessa kielessä renderöityvät sivuston omalla KaTeXilla (strict, throwOnError) ilman virheitä. Blocking: ei ole; p-19:n Minor on korjattu.

Scores: illustrations 4 · typography 4 · Finnish 4 · accessibility 4

Delta 2026-12-23 (S1/F1). Tarkistettu `git diff origin/main -- content`: vain fi p-24:n ratkaisun viimeinen virke. "Pudonneen johdon luota poistutaan pienin askelin tai tasajalkaa hyppien, jalat yhdessä" on kieliopillisesti ja välimerkeiltään kunnossa, ja "poistutaan" korjaa aiemman "lähestytään". Termit ovat luontevia, `$`-parit parilliset, $50\,\text{mA}$ oikein ladottu, JSON ehjä, eikä muutaman sanan lisäys tekstikappaleessa vaikuta asetteluun (kuvia, kaavoja ja asetteluelementtejä ei muutettu). Blocking: ei ole. Minor: "tasajalkaa" sisältää jo sen, että jalat ovat yhdessä; loppu voisi olla "pienin askelin jalat yhdessä tai tasajalkaa hyppien". Kuvakaappauksia ei otettu (pelkkä tekstimuutos, sivua ei rakennettu).
