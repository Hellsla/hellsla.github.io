VERDICT: PASS
CONTENT-HASH: 84ddf2c22ef57eed

## Blocking
None.

## Polish
- fi-easy: Periaate "U-arvo kertoo, kuinka paljon lämpöä menee rakenteen läpi" jättää pois "neliömetriä ja astetta kohti"; juuri se selittää kaavan ja palautteen `ilman-alaa`.
- Ensimmäisen testin pinta-ala (12,0 m²) ei kuulu ikkunan alueeseen 1,00–5,00 m². Laskuun se ei vaikuta.

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 4/4 testiä ja 300 riviä (600 virhearvoa) täsmäävät, 0 poikkeamaa.
- U: seinä 0,170, ikkuna 0,800–1,40, ovi 1,00–1,40, yläpohja 0,100–0,150 W/(m²·K); alat sopivat rakenteisiin. Teho 19,2–582 W.
- ΔT = sisä − (−ulko) lasketaan oikein. Virhe `erotus` on positiivinen joka rivillä, ja `ilman-alaa` vastaa palautetta.
