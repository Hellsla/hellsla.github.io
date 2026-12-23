VERDICT: FAIL
CONTENT-HASH: 9e118e26ade38404

## Blocking
- content/fi/FY1/fy1-1/exercises/solutions.md:227 (fy1-1-L1-10, Järkevyys) — A, error (older text in a solution the diff changes): "Suuruusluokat ovat $10^{5}\,\text{km}$ ja $10^{3}\,\text{km}$". The radii are $6{,}957\cdot10^{5}\,\text{km}$ and $6{,}378\cdot10^{3}\,\text{km}$; both factors are over 3, so by the rule this diff states in L2-06 the orders are $10^{6}$ and $10^{4}$. The line teaches the very mistake L2-06 asks the student to explain. — Fix: "Säteiden suuruusluokat ovat $10^{6}\,\text{km}$ ja $10^{4}\,\text{km}$, koska kertoimet $6{,}957$ ja $6{,}378$ ovat yli $3$, joten suhde on noin $10^{2}$." The rest of the line stays.
- content/fi/FY1/fy1-1/exercises/solutions.md:80 (fy1-1-L2-03, Järkevyys) — A, the same error (older text, outside the changed solutions): "ympärysmitta noin $10^{7}\,\text{m}$, joten ero on seitsemän suuruusluokkaa". The circumference is $4{,}0\cdot10^{7}\,\text{m}$ and $4{,}0 > 3$, so its order is $10^{8}\,\text{m}$ and the difference is eight. — Fix, without orders of magnitude: "Jos ihminen olisi $2\,\text{m}$ pitkä, jonoon mahtuisi $4{,}0\cdot10^{7}\,\text{m} : 2\,\text{m} = 2{,}0\cdot10^{7}$ ihmistä. Todellinen pituus on vähän pienempi, joten ihmisiä mahtuu vähän enemmän. Tulos $2{,}4\cdot10^{7}$ sopii tähän."

## Polish
None

## Checked
- Delta review: L2-06 and L1-10, with their tasks, and the orders of magnitude the other solutions state.
- L2-06: the new reason (factor 9,46 is over 3) is right and agrees with the solution's Periaate and Sijoitus and with the glossary. Recomputed: exponents 0, 7, 9, 21; difference 21.
- L1-10: $695\,700 : 6\,378 = 109{,}08$, answer 109. The new rounding reason is right: the table values have four figures or more, so the old "kuten taulukon arvoissa" was wrong.
- Orders of magnitude in the other solutions (L1-05, L2-01, L2-06, L3-02, L3-04, L1-11) follow the limit of 3; L1-10 and L2-03 do not.
