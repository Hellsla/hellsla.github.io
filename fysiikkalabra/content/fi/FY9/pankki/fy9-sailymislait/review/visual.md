VERDICT: PASS
CONTENT-HASH: 1966ac360e936130

Visuaalinen ja toimituksellinen katselmointi, yksikkö fy9-sailymislait (28 tehtävää, fi, fi-easy ja en). Tehtävä-id:t, tier, kind, vastaukset, yksiköt, toleranssit, figure-kentät, vaihtoehtojen oikeellisuusliput sekä ratkaisu- ja mistakes-askelten määrät vastaavat toisiaan kaikissa kolmessa kielessä. Skriptillä tarkistettu: `$`-merkit parilliset, ei paljaita lukuja yksiköineen tekstissä (kaikki `\,\text{...}`), ei merkkiä ×, ei \vec/\mathbf, desimaalipilkku fi ja fi-easy, desimaalipiste en matemaattisissa lausekkeissa. Kuvaosuus 12/28 (43 %), yli 25 % (`valmentaja.py report`). Kaikki 12 kuvaviitettä (p-3, 5, 6, 8, 14, 16, 17, 19, 20, 21, 22, 24) löytyvät kuvakatalogista ja ovat valmiina en- ja fi-easy-kielillä. Kuvien luvut tarkistettu kuvauksista ja tehtävien vastauksia vasten: p-3 190 J, p-5 (4,0 m/s; 4,0 J) → 0,50 kg, p-6 (1,0 m; 20 J) → 2,04 kg, p-8 40 J → 25 J → −15 J, p-14 ½·12 ms·900 N = 5,4 N·s, p-16 ja p-17 (ex-tv-tyyny: 15 m/s, A nollaan 0,060 s:ssa, B 0,150 s:ssa; 75 kg · 15 m/s / 0,060 s = 18 750 N; p-17:n väite sopii kuvaan), p-19 impulssi 48 N·s → 3,0 m/s, p-20 0,30 kg, p-21 0,80 kg, p-22 240 kJ, p-24 1285 kW / 3,17 MW = 40,55 %. Ei ristiriitoja. Rajoitus: kuvia ei renderöity; ulkoasu arvioitu katalogin kuvausten ja nimiöiden perusteella, kuvat ovat jo hyväksyttyjä FY3/FY4-oppitunneissa.

Kierros 2: vain LaTeX-merkintä muuttui (`\text{kg·m/s}` → `\text{kg}\cdot\text{m/s}`, `\text{N·s}` → `\text{N}\cdot\text{s}`, 10 riviä kielessä); git diff vahvistettu, `check_latex.py` 2264 fragmenttia ok. Muuta ei muuttunut, verdict PASS.

## Blocking
Ei ole.

## Polish
- [Minor] p-16 ja p-17 jakavat kuvan fy4-11/ex-tv-tyyny; p-17:n kysymys ei toista, että B:n pysäytysaika on pidempi, vaan nojaa kuvaan ja sanaan "nopeammin". Toimii, mutta tehtävät voi halutessaan erottaa toisistaan.
- [Minor] p-6: kuvaajan piste (2,0 m; 39 J) ja tehtävän piste (1,0 m; 20 J) antavat hieman eri massan (≈2,0 kg vs 2,04 kg); pyöristysero, toleranssi kattaa.
- [Minor] Kuvia ei katsottu renderöitynä; tarkista 390 px:n leveydellä pankkisivun avautuessa.
