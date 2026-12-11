VERDICT: PASS
CONTENT-HASH: b93ec473febb9522

Kierros 1. Yksikkö fy9-ympyraliike, 28 tehtävää, fi, en ja fi-easy; sivua ei ole, joten arvioitiin lähdeteksti ja viitatut kuvat. `pankki.py check` on kunnossa. Skriptillä tarkistettu kaikissa kolmessa kielessä: `$`-merkit parilliset, ei paljaita yksiköitä tekstissä, ei merkkiä ×, ei `·`-merkkiä `\text`:n sisällä, desimaalipilkku fi ja fi-easy, piste en (myös LaTeXissa), vektorit `\overline`. Ratkaisun askelnimet ovat yhtenäiset (Kuvasta / Kuvaajan lukeminen, Annettu ja kysytty, Periaate, Sijoitus, Järkevyys tai Päätelmä; tier 2:ssa "Periaate ja ratkaisu symbolisesti"), kappaleet lyhyitä. Kuvia 14/28 (50 %), kaikki 14 id:tä löytyvät katalogista ja kuvausten luvut vastaavat tehtäviä (p-1: 4 ruutua ja 3 ruutua, 0,10 m; p-6: B 1,80 m; p-19: 4,00 m ja 1,50 m; p-20: 1,20 m ja 30,0°; p-21: d 0,400 m, h 1,80 m; p-22: 20 m/s ja 8,0 kN; p-23: ISS 7,65 km/s). Mikään kuva ei toistu. Renderöitynä katsoin vain kuvaajan fy5-4/kuvaaja-b (390 px): käyrä, akselit ja merkitty piste (20 m/s; 8,0 kN) mahtuvat, käyrä ei leikkaudu; muut kuvat (ruutu, virhe, lauta) renderöityivät ilman sivuston CSS:ää ja KaTeXia, joten niiden ulkoasua en voinut arvioida, vain kuvaukset ja nimiöt. Ne ovat jo hyväksyttyjä oppitunneissa.

## Blocking
- [Major] fi p-24, ratkaisun viimeinen askel (Järkevyys) — "Kolmen sekunnin kierros kolmen metrin säteellä" ristiriidassa tehtävän kanssa (säde $2{,}5\,\text{m}$; en ja fi-easy ovat oikein) — oppilas näkee ratkaisussa väärän luvun — korjaus: "Kolmen sekunnin kierros $2{,}5\,\text{m}$:n säteellä on melko nopea, joten tulos täsmää."

## Polish
- [Minor] p-3 ja p-19 (Periaate) — `N = \dfrac{G_\text{l} \cdot 2{,}00 + G_\text{h} \cdot 4{,}00}{1{,}50}\,\text{m}` näyttää tuloksen yksiköksi metrin; kirjoita yksiköt osoittajaan ja nimittäjään: `\dfrac{G_\text{l} \cdot 2{,}00\,\text{m} + \dots}{1{,}50\,\text{m}}`.
- [Minor] p-1 — `\text{Nm}` (kaksi kertaa); muualla `\text{N}\cdot\text{m}`. Yhdenmukaista muotoon `12\,\text{N}\cdot\text{m}`.
- [Minor] p-15 Järkevyys — "noin $3{,}9\,\text{kN}$" ja vastaus $3600\,\text{N}$ eivät täsmää sanotulla tavalla; kirjoita: "$a_\text{n} \approx 0{,}31\,g$, joten voima on noin $0{,}31 \cdot 11\,800\,\text{N} \approx 3{,}6\,\text{kN}$."
- [Minor] p-18 — `g = \gamma M / r^2` kauttaviivalla; käytä `\dfrac{\gamma M}{r^2}`. p-26 kysymys: "Kaksi laatikkoa, joilla on … ja kitka estää liukumisen" on kömpelö; jaa kahdeksi lauseeksi.
- [Minor] p-27 — oikea vaihtoehto on selvästi pisin; lyhennä tai pidennä muita.

Kierros 2. Korjaus tarkistettu fi, en, fi-easy: p-24 säde on nyt $2{,}5\,\text{m}$ (fi, fi-easy); en ei mainitse sädettä. p-2, p-15 ja p-19 muutokset oikein (yksiköt LaTeXissa, desimaalipilkku, ei `·` \text-ympäristössä, `$`-parit täsmäävät). `pankki.py check` ok, kuvatunnukset ennallaan. Ei uusia Blocking-kohtia.
