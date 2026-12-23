VERDICT: PASS
CONTENT-HASH: c8ebef502c1b7cf6

## Blocking
None.

## Polish
- Rajoite `vastaus <= 2400` ei vaikuta: generaattori pudottaa jo arvot ≥ 1000 monitulkintaisina. Raja 1000 vastaisi järkevyyslausetta (metallit 100–1000), eikä metallille tulisi mahdottomia arvoja, jos pudotussääntö muuttuu.
- Teho-variantin alarivit (14 W) ovat hyvin pieniä "pienen sähkölämmittimen" tehoksi.

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 8/8 testiä ja 600 riviä (1200 virhearvoa) täsmäävät, 0 poikkeamaa.
- Kuva: (0 s; 20 °C) → (180 s; 60 °C), joten ΔT = 40 K; sama kaavoissa ja teksteissä.
- c 128–999 J/(kg·K) kaikilla riveillä: metalleille mahdollinen. P 50–435 W (c) ja 14,2–444 W (teho).
- Virheet: loppulämpötila 60 muutoksen paikalla ja puuttuva aika vastaavat palautteita. Häviöttömyys sanotaan tehtävässä.
