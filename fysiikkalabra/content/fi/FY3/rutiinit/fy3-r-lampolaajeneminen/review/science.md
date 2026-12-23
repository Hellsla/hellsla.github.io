VERDICT: PASS
CONTENT-HASH: e2516353d15d76b5

## Blocking
None.

## Polish
- Kysymys pyytää yksikköä 1/K, mutta sivun `flJudge` ei lue vastausta "0,000012 1/K" tai "1,2·10^-5 1/K" (palauttaa null, pyyntö kirjoittaa luku; yritystä ei lasketa). Pelkkä luku ja "K^-1" toimivat. Jaettu korjaus, ei pohjan vika.
- fi-easy: Periaate "Kun lämpötila nousee, pituus kasvaa" jättää pois verrannollisuuden alkupituuteen.

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 8/8 testiä ja 600 riviä (1200 virhearvoa) täsmäävät; virhearvot on pyöristetty kahteen numeroon.
- Kuva (fi ja en): (20 °C; 0 mm) → (70 °C; 3,0 mm), joten ΔT = 50 K ja Δl = 3,0 mm; sama teksteissä.
- α 6,0·10⁻⁶–3,0·10⁻⁵ 1/K on metalleille mahdollinen. Teräs 12 (MAFY), alumiini 23, kupari 17 · 10⁻⁶ 1/K. Pidentymä 0,62–79 mm.
- Virheet: ΔT = 70 K, millimetrit muuntamatta, erotus itseisarvoista ja muutos nollasta vastaavat palautteita. Kahden numeron peruste on oikea.
