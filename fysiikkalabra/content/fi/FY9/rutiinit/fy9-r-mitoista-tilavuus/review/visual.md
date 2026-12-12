VERDICT: FAIL
CONTENT-HASH: ed7508cca52dcec7

## Blocking
- [Critical] fi, en, fi-easy, "Vastaus"-vaihe (tilavuus ja ala) — "$V={{a}}\,\text{cm^3}$" ja "\text{cm^2}": \text{}-tilassa "^" on KaTeX-jäsennysvirhe ("Expected 'EOF', got '^'", varmistettu templates/vendor/katex:lla) — vastaus, ratkaisun tärkein rivi, ei renderöidy — kirjoita $V={{a}}\,\text{cm}^{3}$ ja $A={{a}}\,\text{cm}^{2}$ (kuten muissa vaiheissa).
- [Major] fi-easy, kaikki variantit, otsikko "**Onko järkevä?.**" — ylimääräinen piste kysymysmerkin perässä näkyy jokaisessa fi-easy-ratkaisussa (FY1:n fi-easy-rutiineissa "Onko järkevä?") — selvä kirjoitusvirhe — poista piste: "**Onko järkevä?**".

## Polish
- [Minor] fi/fi-easy, Järkevyys — "tilavuuden luvun pitää olla suurempi kuin pohjan ala l w" vertaa lukuja eri yksiköissä; selvempi: "luku $\,\text{cm}^{3}$-yksikössä on suurempi kuin pohjan ala lukuna $\text{cm}^{2}$-yksikössä".
- [Minor] fi, tilanne — "särmät" tulitikkuaskille ok, mutta Q-lause "Laske tilavuus" voisi mainita särmiön ("Laske särmiön tilavuus").

## Checked
- Lähdeteksti kolmelta kieliltä, variantit tilavuus ja ala; KaTeX-testi virheelliselle ja oikealle muodolle; \cdot ja \, kunnossa. Paketti luettu. Ei renderöityä sivua.
- Hash alussa ja lopussa sama.
