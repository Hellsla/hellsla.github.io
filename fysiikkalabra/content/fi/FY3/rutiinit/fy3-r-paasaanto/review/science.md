VERDICT: FAIL
CONTENT-HASH: c7ea2f41a0a04b77

## Blocking
1. **A, mahdoton prosessi** (`kuva`, q 1,00–5,00 kJ): kuvan prosessi on isobaarinen, pΔV = 750 J. Ideaalikaasulle ΔU ≥ (3/2)pΔV = 1,125 kJ, joten Q on vähintään 1,875 kJ. 62 rivillä 300:sta Q on pienempi (esim. Q = 1,00 kJ → ΔU = 0,250 kJ), mitä mikään ideaalikaasu ei toteuta. Korjaus: q:n alaraja 1,90 kJ (myös testi q = 1.00).
2. **A, sama vika** (`laajenee`, `ilmapallo`): pallo laajenee lähes vakiopaineessa, joten W/Q on enintään 0,40. 50 rivillä 100:sta suhde on suurempi. Lisäksi 3,00 kJ:n työ vaatisi noin 30 litran laajenemisen. Korjaus: vaihda konteksti (esim. höyrykoneen sylinteri).
3. **A, suuruusluokka** (`puristus`, `pumppu`): polkupyörän pumpussa kaasuun tehtäisiin yhdellä puristuksella työ 0,50–5,0 kJ. Todellinen työ on kymmeniä jouleja. Korjaus: vaihda konteksti.
4. **A, merkitsevät numerot** (`laajenee`, `puristus`): 50 rivillä vastaus on alle 0,1 kJ, esim. 0,619 − 0,618 = "0,00100 kJ (kolme merkitsevää numeroa)". Lähtöarvot antavat siinä yhden numeron. Korjaus: rajoite, esim. `vastaus >= 0.200`, ja lause, joka pitää joka rivillä.

## Polish
- Erotuksen tarkkuus on muuallakin joskus lähtöarvojen desimaaleja hienompi (esim. 1,25 − 0,500).

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 12/12 testiä ja 900 riviä (1800 virhearvoa) täsmäävät laskennallisesti.
- Kuva: 250 kPa, 1,0 → 4,0 l; kaasun työ 750 J ja W = −0,750 kJ oikein.
- Merkkisääntö ΔU = Q + W (W kaasuun tehty työ) on sama kolmessa variantissa ja kolmella kielellä. Merkkivirhe, pelkkä työ ja pelkkä lämpö vastaavat palautteita.
