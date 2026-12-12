VERDICT: PASS
CONTENT-HASH: e5d2b6997ba3086d

Kierros 1. Yksikkö fy9-magnetismi-valo, 28 tehtävää, fi, fi-easy ja en; sivua ei ole, joten arvioitiin lähdeteksti ja 18 eri kuvaa (`figcat.py render`/`show`; kuvien aria-kuvaukset, piirtokoodi ja datapisteet tarkistettu, SVG:tä ei katsottu selaimessa KaTeXin kanssa). Skriptillä kaikissa kolmessa kielessä: `$`-parit parilliset, ei `×`-merkkiä, ei `·`-merkkiä `\text{}`:n sisällä, desimaalipilkku fi/fi-easy ja piste en, id, tier, kind, figure, answer, unit, tolerance, oikeat vaihtoehdot ja virhearvot (mistakes) identtiset kolmessa kielessä; `pankki.py check` ok. Kaikki numeeriset vastaukset ja virhearvot laskettu uudelleen (p-10…p-25: 96,1 fN; 0,48 N; 6,0 A; 1,0 V; 12 V; 25 Hz; n = 1,53; 462 THz; 2415 K; 2,01 u; 1,96·10^3 1/m; 58,9 mT; 0,59 T; 2,0 V; 16,5 kW; 420 nm) ja ne täsmäävät, samoin kunkin virhearvon palaute. Valintatehtävien (p-1…p-9, p-26…p-28) fysiikka ja yksi oikea vaihtoehto kunnossa; p-28:n väärät kulmat (34°, 49°, 56°) vastaavat annettuja sinejä. Kuvien luvut täsmäävät kysymyksiin (p-5/p-13 vuo 4,0 mWb, p-12 60 µT / 2 cm, p-15 T = 40 ms, p-16 50°/30°, p-18 huippu 1,2 µm, p-19 r ≈ 10,4 cm, p-21 piste 5,0 A; 1,50 g, p-22 0,22 N kulmalla 30°, p-23 5,0 → −3,0 mWb, p-25 x = 70 cm, p-27 0,15 m/s; 0,24 N) eikä yksikään kuva paljasta vastausta kysymystä enempää (p-9:n ja p-5:n kuvat ovat lukutehtäviä, joissa lukema on tarkoituksella kuvassa).

## Blocking
- Ei ole.

## Polish
- [Minor] p-19 Sijoitus (fi, fi-easy, en) — "$= 3{,}3 \cdot 10^{-27}\,\text{kg} = 2{,}01\,\text{u}$": 3,3/1,661 = 1,99, joten välivaihe ja loppu eivät täsmää; kirjoita "$3{,}33 \cdot 10^{-27}\,\text{kg}$" (en 3.33) tai "$\approx 2{,}0\,\text{u}$".
- [Minor] p-20 Kuvasta (kaikki kielet) — "$\dfrac{6{,}2\,\text{mT}}{2{,}5\,\text{A}} \approx 2{,}47\,\text{mT/A}$": 6,2/2,5 = 2,48; 2,47 on sovitetun suoran kulmakerroin (2,465). Kirjoita "suoran kulmakerroin on noin $2{,}47\,\text{mT/A}$" tai käytä arvoa 2,48 ja vastausta $1{,}97 \cdot 10^{3}$ (toleranssi kattaa kummankin).
- [Minor] p-18 ja p-24 (kaikki kielet) — ohuen välin käyttö epäjohdonmukaista: "$2\,100\,^\circ\text{C}$" on välillä, mutta "$2415\,\text{K}$" ja "$5000\,\text{kW}$" ilman; yhtenäistä (esim. "$2\,415\,\text{K}$" tai "$2100\,^\circ\text{C}$").
- [Minor] p-25 virhepalaute fi "Kulma on kookas ($30^\circ$)" — "Kulma on suuri" (fi-easy on jo näin).
- [Minor] p-20 Järkevyys fi — "ohuella käämilangalla kerrostetulle käämille" kömpelö; "käämille, jossa on ohutta lankaa useassa kerroksessa" (kuten fi-easy).
- [Minor] p-3 ja p-6 — kysymysteksti kertoo jo kuvan sisällön (viivat kaartuvat poispäin; violetti sisällä), joten kuva on tekstin toisto; toimii saavutettavuuden kannalta, mutta kuvan hyöty on vähäinen.
- [Minor] p-6, p-7, p-27, p-26 — oikea vaihtoehto on ensimmäisenä lähdetiedostossa; varmista, että sivu sekoittaa järjestyksen (muuten oikea vastaus on ennustettavasti kohdassa 1).
- [Minor] p-5 fi — väärä vaihtoehto "Jännite on negatiivinen, koska vuo on pysynyt suurena" on keinotekoinen; kelpaa, mutta "Jännite on vakio ja eri kuin nolla, koska vuo on suuri" olisi uskottavampi harhakäsitys.

Kierros 2. Delta-tarkistus komennolla git diff HEAD -- content ja vertailu git show HEAD:-versioihin: sisältö muuttuu vain kolmessa tiedostossa (fi, fi-easy, en), kussakin yksi rivi, tehtävän p-18 viimeinen ratkaisuaskel, jossa "$2\,100\,^\circ\text{C}$" on nyt "$2100\,{}^{\circ}\text{C}$"; ympäröivä teksti on ennallaan eikä muita sisältörivejä ole muutettu. Lasku 2,898e-3 / 1,2e-6 = 2415 K, 2415 - 273,15 = 2141,85 degC, joten "noin 2100 °C" on oikein. Uusi kaava on kelvollista LaTeXia ({}^{\circ} on KaTeXin astemerkki, \, ohut väli, \text{C} tekstitila) ja piirtyy visuaalisesti samoin kuin vanha, ilman tyhjän aliindeksin ongelmaa; kuvat ja pisteet eivät muutu. Tuomio pysyy PASS.

Scores: illustrations 4 · typography 3 · Finnish 4 · accessibility 4
