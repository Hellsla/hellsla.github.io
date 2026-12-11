VERDICT: PASS
CONTENT-HASH: 9f773cc1fdc3b44d

Visuaalinen ja toimituksellinen katselmointi, yksikkö fy9-liike (28 tehtävää, fi, fi-easy ja en). `pankki.py check` on kunnossa; JSON jäsentyy ja tehtävä-id:t, tier, figure-kentät, vastaukset, valintojen määrä ja oikeat vastaukset sekä ratkaisuaskeleiden määrä vastaavat toisiaan kaikissa kolmessa kielessä. Kuvia on 15/28 (54 %), selvästi yli 25 %:n rajan. Kaikki 11 eri kuvaa (fy1-5/line-read, fy1-6/two-planets, fy4-1/ex-kolme-osaa, ex-kaksi-kappaletta, jogger-graph, fy4-2/ex-tv, check-tv, ex-tangent, fall-points, fy4-12/kaksi-karrya, ei-kohtaa) löytyvät kuvakatalogista, ja en ja fi-easy ovat valmiina. Skriptillä tarkistettu: `$`-merkit parilliset, ei paljaita yksiköitä tekstissä, ei merkkiä ×, desimaalipilkku fi ja fi-easy, desimaalipiste en (myös LaTeXin sisällä). Kuvien luvut vastaavat tehtäviä kuvien alt-kuvausten mukaan: 2,5 m/s (10 m / 4 s), a = 1,0 m/s² (2,0→7,0 m/s / 5,0 s), kärry 16 m / 8 m ja matka 20 m, planeetta B 40 m/s / 5 s, juoksija x0 = 20 m ja 120 m / 40 s, tangentti (2,0 s; 0)–(6,0 s; 16 m), kärryt 0→60 m ja 40→20 m (kohtaaminen 5,0 s), fall-points 0,128 m ja 0,646 m. Rajoitus: kuvia ei renderöity, vaan ne arvioitiin alt-kuvausten ja nimiöiden perusteella; kuvat ovat jo hyväksyttyjä oppitunneissa.

## Blocking
Ei ole.

## Polish
- [Minor] Kuvien ulkoasua ei tarkistettu renderöitynä; katso ne 390 px:n leveydellä, kun pankki avautuu ensi kertaa.

Kierros 2: git diff osoittaa, että vain p-13:n `tolerance` muuttui 0,01 → 0,02 (fi, fi-easy, en). Teksti, LaTeX, yksiköt ja kuvaviitteet ovat ennallaan; edellinen arvio pätee. PASS.
