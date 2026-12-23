VERDICT: FAIL
CONTENT-HASH: 21998c23efb515b7

## Blocking
- mp-m: kumpaakaan yksikköä muuntamaton opiskelija saa Δp·A/g (esim. 2,03 kPa, 36,2 cm²: 7,49). Se on alle 2 %:n päässä mp-m-ei-g-arvosta (Δp·A/10 = 7,35), joten sivu näyttää väärän palautteen "g puuttuu". Ennen muutosta opiskelija sai muunnospalautteen. Korjaus (fi, vastaavasti en ja fi-easy), mp-m-ei-g:
  NOW: "$g$ puuttuu: paino on $mg$, joten $m=\Delta p\,A/g$."
  NEW: "Tarkista $g$ ja yksiköt: $m=\Delta p\,A/g$, missä $\Delta p$ on pascaleina ja $A$ neliömetreinä."

## Polish
- mp-m-ei-muunnosta (dp·1000·A/g) vastaa vain cm²-muunnoksen unohtamista; palautteen voisi kohdistaa siihen.

## Checked
Delta-katselmointi: mp-m-ei-muunnosta-kaava, rutiini.js:n 2 %:n virhearvon tunnistus ja mp-m-rivien virhearvot.
