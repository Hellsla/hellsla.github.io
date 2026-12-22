VERDICT: PASS
CONTENT-HASH: 9d79209e497bd7e5

## Blocking
None.

## Polish
1. (Kierrokselta 1, ennallaan, ei estä.) Juoksijan ja pyöräilijän arvot kuten $t=50\,\text{s}$, $s=300\,\text{m}$: talon säännön (NOTES §2 b) mukaan loppunolla on merkitsevä, mutta opiskelija voi lukea $50\,\text{s}$ yhden numeron arvoksi. Yksi lause ratkaisuun auttaisi.

## Checked
Kierros 2, delta. Tämä raportti ylikirjoittaa kierroksen 1 raportin (FAIL, hash `730ce4b24a881528`).
- Hash alussa ja lopussa `9d79209e497bd7e5`.
- Diff `HEAD~1` pohjaan ja kolmeen kielitiedostoon: vain paketissa luetellut viisi muutosta.
- (1) Juoksija: $t$ nyt $50\ldots99\,\text{s}$; oma skripti laski kaikki 100 juoksijariviä: suurin nopeus $7{,}98\,\text{m/s}$ (alle 400 m:n ennätysvauhdin $9{,}3\,\text{m/s}$). Testi $399\,\text{m}/50\,\text{s}=7{,}98\to 8{,}0$ (2 sn, loppunolla merkitsevä) oikein. Kierroksen 1 Blocking korjattu.
- (2) Rata: $l$ pienin $30{,}015$, suurin vastaus $99{,}9\,\text{m}$; ei vastausta $100$ eikä alle $30\,\text{m}$ ratoja.
- (3) "Pidetään kolme/kaksi ensimmäistä" fi ja fi-easy; en ennallaan oikein.
- (4) Vastaus-vaihe: "loppunolla, jos sellainen tulee, kuuluu vastaukseen" (fi, fi-easy; en "if there is one"): totta jokaisella rivillä, kierroksen 1 Polish 1 korjattu.
- (5) Periaate "epätarkimmassa luvussa" / "least precise number": oikein osamäärälle.
- Kaikki 1200 riviä laskettu uudelleen (Decimal, ROUND_HALF_UP, min-sn-sääntö, kymmenpotenssin raja): 0 poikkeamaa; osamäärän virhearvot $s\cdot t$ ja $t/s$ täsmäävät kaikilla riveillä. Muuttuneet ja muut osamäärätestit ($99{,}9/50$, $87{,}5/61$, $600/50$, $345/73$) laskettu itse: täsmäävät.
- Kävelijä enintään $1{,}96\,\text{m/s}$, pyöräilijä enintään $11{,}5\,\text{m/s}$: järkeviä. Ei uusia ongelmia.
