VERDICT: FAIL
CONTENT-HASH: 45015eceb9a26a91

# Tiedeauditointi: fy14-fotoni (en), täysi

Huom. Sovella-tehtäväsarjaa ei ole: `content/en/units/fy14-fotoni/sovella/tasks.json` puuttuu (paketin deterministinen tarkistus). Auditoitu unit.md, inquiry.json ja teacher.md.

## Critical
Ei yhtään.

## Major
1. **check-3, oikea vaihtoehto (B, sisäinen ristiriita + arviointi).** Oikea vaihtoehto on "${(405 \pm 16)}$ counts in $10\ \text{s}$, the mean". Siinä puolet vaihteluvälistä annetaan keskiarvon epävarmuutena. Yksikön oma teksti (*Planning*) sanoo kuitenkin: "use it as $\Delta x$ of one reading. It is not the uncertainty of the mean, which is smaller", ja sama lukee vocabulary-tehtävässä ja guardrailissa ("Never call it the uncertainty of the mean"). Laskin uudelleen: yksittäisen lukeman hajonta s = 12,3 ja $\sqrt{N} \approx 20$, kun taas keskiarvon epävarmuus on s/√5 ≈ 5,5 (Poisson: √(405/5) ≈ 9). Ehdotus: oikeaksi vaihtoehdoksi "mean $405$ counts; single counts spread by about $\pm 16$", ja palautteeseen lause, että keskiarvon epävarmuus on pienempi (noin 16/√5 ≈ 7). Toinen mahdollisuus on muuttaa kysymys niin, että se kysyy yhden laskennan hajontaa.

## Minor
2. **Helmholtz-kentän ehto (B).** Unit.md:n lause "${B = (4/5)^{3/2}\,\mu_0 N I / R}$" pätee vain kelojen keskipisteessä, kun kelojen etäisyys on R. Ehto mainitaan vain lähdeluettelossa. Ehdotus: lisätään "at the centre of a coil pair one radius apart".
3. **pred-current, distraktori 3.** Palautteessa lukee "they carry no current in the opposite direction". Todellisessa fotokennossa anodin valosähköinen emissio ja vuotovirta antavat usein pienen käänteisen virran, ja se tekee nollakohdan lukemisesta vaikeaa. Ehdotus: "ideally they carry no current…" ja maininta teacher.md:hen.
4. **report-write, mallivastaus.** Mallivastaus luokittelee kokonaan satunnaiseksi virheeksi lauseen "deciding when the current was exactly zero … this is a random error". Nollakohdan arviointi voi olla myös systemaattisesti myöhässä. Ehdotus: "mostly a random error, and it can also be systematic if we always judge zero too late".

## Checked
- Laskin kaiken uudelleen omalla skriptillä (`recompute_fy14.py`):
  - taajuudet c/λ: 4,797; 5,081; 5,710; 6,379 ja 7,402 → taulukko oikein
  - sovite: k = 3,9644·10⁻¹⁵ V·s ja b = −1,341 V → h = 6,351·10⁻³⁴ J·s
  - k_max = 4,192·10⁻¹⁵ V·s, k_min = 3,885·10⁻¹⁵ V·s ja Δh = 0,246·10⁻³⁴ J·s, poikkeama −4,15 %
  - pyöristys (6,4 ± 0,3) oikein, ja 6,626 osuu välille
  - W ≈ 1,34 eV
  - kuvan pisteet ja sovitesuoran päätepisteet (0,32 V ja 1,79 V) täsmäävät pikseleihin
- e/m-tehtävä:
  - (4/5)^{3/2} = 0,7155, B = 1,1689·10⁻³ T, B²r² = 2,297·10⁻⁹ T²m² ja e/m = 1,741·10¹¹ C/kg (−0,99 %)
  - virhevastaukset 0,435 ja 0,871 oikein
  - 1 mm:n virhe r:ssä muuttaa tulosta 4,9 %
- Kaksoisrako: Δy = 0,7579 mm ja kulma 0,0015.
- Wien: 700 nm vastaa lämpötilaa 4140 K.
- Lukeman epävarmuus 0,005 V.
- e/m-kuvan voiman suunta on oikein (−e v×B osoittaa keskipisteeseen, kun B on ulos sivulta).
- Jokaisessa monivalinnassa on täsmälleen yksi oikea vaihtoehto, ja distraktorien palaute on oikein. check-2:n akselit ovat oikein.

## Scores
- 1 Fysiikan ja matematiikan oikeellisuus: **3** (check-3:n ristiriita teorian kanssa; kaikki luvut toistuvat).
- 6 Kokeellinen päättely, mallit ja epävarmuus (fysiikka): **4** (huolellinen sovite- ja epävarmuuskäsittely; keskiarvon epävarmuus sekoittuu kerran).

Konteksti: noin 95 k tokenia.
