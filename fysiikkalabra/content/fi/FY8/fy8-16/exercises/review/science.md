VERDICT: FAIL
CONTENT-HASH: 325bdeeda95fd06a

## Blocking
- exercises/solutions.md:253 (fy8-16-L3-02, Vastaus) — A: the rounding reason is wrong: "kolme merkitsevää numeroa, koska muuntoluku $931{,}5$ … on pyöristetty arvo". A value rounded to four figures supports four, and the mass difference 0,007809 u also has four. fy8-10 gives four figures "kuten muuntoluvussa 931,5" for the same calculation. — Either restore "$7{,}274\,\text{MeV}$, neljä merkitsevää numeroa kuten massojen erotuksessa ja muuntoluvussa" or keep 7,27 and write "kolme merkitsevää numeroa riittää; lähtöarvojen tarkkuus riittäisi neljäänkin".

## Polish

## Checked
- Hash 325bdeeda95fd06a at the start and the end. The delta is L3-02.
- Own recompute: 3 · 4,002603 − 12 = 0,007809 u and Q = 7,2741 MeV. The stored 7,27 with tolerance 2 % accepts both 7,27 and 7,274, and answers.py agrees.
- Järkevyys: 7,27/12 = 0,61 MeV per nucleon, equal to 7,68 − 7,07 MeV.
