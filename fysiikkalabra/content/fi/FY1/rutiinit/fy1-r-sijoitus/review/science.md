VERDICT: PASS
CONTENT-HASH: e14c450628554625

## Blocking
None.

## Polish
- massa-litra, Järkevyys (fi, fi-easy, en; aiemmalta kierrokselta, sisältö ennallaan): rivi on heikko tarkistus. "Paljon pienempi kuin ρ" pätee myös virhearvoon ρV/100, joten rivi ei paljasta tavallista muunnosvirhettä. Kevyt-kontekstissa V on enintään 99,9 L, jolloin massa on suurimmillaan noin kymmenesosa ρ:n lukuarvosta. Tarkempi muoto olisi: "1 L on 1/1000 m³, joten m ≈ ρ/1000 · V".
- nopeus-min, Järkevyys (ennallaan): ehdotus $v\cdot(60\,t)\,\text{s}$ on tekemättä.

## Checked
- Delta: kielimuokkaus hyväksytyn version 3b73ee68a713c346 jälkeen (origin/mainin tiiviste, laskettu uudelleen). Koko muutos on suomenkielisen tekstin massa-litra-variantin Järkevyys-rivi, joka alkaa nyt "Jos ainetta olisi yksi kuutiometri, sen massa olisi {{r}} kg".
- Väite on oikein: tiheys ρ kg/m³ tarkoittaa, että yhden kuutiometrin massa on ρ kg. Ehtomuoto tekee selväksi, ettei ainetta tehtävässä ole kuutiometriä.
- "Paljon pienempi" pitää molemmissa konteksteissa. Mallin arvoalueista laskettuna massan lukuarvo on neste-kontekstissa enintään 0,00999 · ρ ja kevyt-kontekstissa enintään 0,0999 · ρ; suurin massa on 69,8 kg.
- Merkitys on sama kuin muuttumattomissa en- ja fi-easy-riveissä. Paikkamerkit {{r}} ja {{a}} ja yksiköt ovat ennallaan, ja JSON jäsentyy.
- Ei katettu: generoituja rivejä ja käsin laskettuja testejä ei laskettu uudelleen (kierroksella 2 poikkeamia oli 0), eikä sivua avattu.
- Hash sama ennen raportin kirjoittamista ja sen jälkeen.
