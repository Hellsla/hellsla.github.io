VERDICT: PASS
CONTENT-HASH: 85eb12c35e3d2f72

## Blocking
None.

## Polish
- Sivun `flJudge` ei lue vastausta "0,000012 1/K", vaikka kysymys pyytää yksikköä 1/K (pyytää luvun, ei laske yritystä). Pelkkä luku toimii. Jaettu korjaus, ei pohjan vika.
- fi-easy: Periaate "Kun lämpötila nousee, pituus kasvaa" jättää pois alkupituuden.

## Checked
- Kierros 2 (delta kierroksesta 1). `rutiini-hash` alussa ja lopussa sama; tuore paketti on sama kuin annettu.
- Taulukon rivit eivät muuttuneet. Kaikki 8 testiä ja 600 riviä (1200 virhearvoa, kahteen numeroon pyöristettyinä) täsmäävät omiin kaavoihini.
- Uusi Annettu-rivi luettelee lämpötilan muutoksen, α:n ja l₀:n oikein kolmella kielellä.
- Kuvat (fi ja en): 20 → 70 °C, 3,0 mm.
