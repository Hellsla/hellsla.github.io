# Avaa isoksi -kuvake ei peitä tehtävätekstiä (2026-12-01)

Ongelma (auditoinnit FY1 #997/#1004, FY6, FY7 #992): tehtäväkortin oikean yläkulman kuvake (`button.ex-big`, "Avaa isoksi")
on sijoitettu `.ex-head`-rivin oikeaan päähän (`position:absolute`), mutta rivi oli vain numeron korkuinen, joten 40 px:n
kuvake ulottui rivin alle ja peitti tehtävätekstin ensimmäisen rivin lopun.

Korjaus (jaettu, `templates/site.css`): `.ex-head:has(>.ex-big)` ja `.practice-task>:is(h2,h3):has(>.ex-big)` saavat
`min-height:40px`, joten rivi on yhtä korkea kuin kuvake. Ei uusia näkyviä tekstejä, ei sisältömuutoksia.

Tarkistus: `scripts/check_layout.py` tarkistus `bigbtn` (kuvakkeen laatikko ei leikkaa saman kortin tekstirivejä; kaikissa
tiloissa ja tehtävien sivupaneelissa). `scripts/test_check_layout.py` ajaa sen vanhalla CSS:llä (epäonnistuu) ja
korjatulla (läpi) 390 ja 1280 px:llä.

Kuvat (sama tehtävä ennen ja jälkeen; vanha CSS = korjaussääntö poistettu):

| sivu | leveys | tila | tehtävä |
|---|---|---|---|
| fy1-3 | 390 px | normaali | `ennen/fy1-3-390px-normaali.png`, `jalkeen/…` |
| fy1-3 | 1280 px | normaali, sivupaneeli | `…-1280px-normaali.png`, `…-1280px-sivupaneeli.png` |
| fy7-5 (FY7) | 390 px, 1280 px | normaali; 1280 px myös sivupaneeli | samoin |

Kuvat hyväksyy opettaja erikseen ennen yhdistämistä.
