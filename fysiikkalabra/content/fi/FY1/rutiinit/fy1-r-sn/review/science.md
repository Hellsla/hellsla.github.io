VERDICT: FAIL
CONTENT-HASH: 730ce4b24a881528

## Blocking
1. **A, arvoalue (osamaara/juoksija).** Rivi `fy1-r-sn#osamaara#0198`: juoksija kulkee $399\,\text{m}$ ajassa $40\,\text{s}$, $v\approx 10\,\text{m/s}$. Se on nopeampi kuin 400 metrin maailmanennätys ($43{,}03\,\text{s}$, noin $9{,}3\,\text{m/s}$), eli ihmiselle mahdoton. Myös käsin laskettu testi `s=399, t=40 → 10` on tämä tapaus. Korjaus: juoksijan ajan alaraja ylös (esim. $t\ge 50\,\text{s}$, jolloin $v\le 8{,}0\,\text{m/s}$) tai lisärajoite juoksijalle; vaihda testi. Muut juoksijarivit ovat alle $9\,\text{m/s}$.

## Polish
1. Pyöristysvarianttien Vastaus-vaihe sanoo aina "myös loppunolla kuuluu vastaukseen" (en "a trailing zero belongs to the answer", fi-easy sama), vaikka vastauksessa ei ole loppunollaa (kaappaus: $44{,}8\,\text{m}$). Lause on totta vain riveillä kuten $1{,}00$, $10{,}0$, $3{,}0$, $100$; muualla se hämmentää. Ehdollinen teksti tai muotoilu "jos vastaus päättyy nollaan, se nolla on merkitsevä".
2. `osamaara` Periaate: "epätarkimmassa tekijässä" (en "least precise factor") osamäärästä; jaettava ja jakaja eivät ole tekijöitä. Vastaus-vaihe sanoo jo oikein "luvussa"; fi-easy "annettu luku" on hyvä malli.
3. `rata`-konteksti $10{,}000\ldots 99{,}999\,\text{m}$ "juoksuradan pituus": $12\,\text{m}$ juoksurata on outo; "juoksusuoran osuus" tai alaraja ~$30\,\text{m}$ olisi luontevampi.
4. Juoksijan ja pyöräilijän $s$-arvot kuten $300$, $400$, $600\,\text{m}$ ja $t=50, 60, 90\,\text{s}$: talon säännön (NOTES §2 b) mukaan loppunollat ovat merkitseviä, mutta opiskelija voi lukea $50\,\text{s}$ yhden numeron arvoksi. Ei virhe, koska sääntö on opetettu luvussa fy1-2; harkitse yksi lause ratkaisuun ("$50\,\text{s}$:ssa on kaksi merkitsevää numeroa").

## Checked
- Hash alussa ja lopussa `730ce4b24a881528`.
- Kaikki 19 käsin laskettua testiä laskettu itse (Decimal, ROUND_HALF_UP): täsmäävät.
- Oma skripti laski kaikki 1200 ilmentymäriviä uudelleen (pyöristys 3/2 sn, tulo ja osamäärä min-sn-säännöllä): 0 poikkeamaa; kymmenpotenssin rajat ($9{,}9999\to10{,}0$, $99{,}999\to100$, $9{,}999\to10$) oikein NOTES §2:n mukaan.
- Virhearvot (kaikki 300 osamäärärivia): $s\cdot t$ ja $t/s$ tuottavat täsmälleen taulukon arvot; palautteet kuvaavat juuri sen laskun eivätkä väitä muuta.
- Arvoalueet: kävelijä $1{,}1\ldots2{,}0\,\text{m/s}$, pyöräilijä $3\ldots12\,\text{m/s}$, huone/parveke $1{,}1\ldots99\,\text{m}^2$, massat järkeviä; juoksijasta yllä.
- Yksikkötaulukon käytetyt rivit m, kg (g·10³), s; ei muunnoksia; etuliitteet MAOL.
- `physics_phrases.py` kolmelle kielelle: 0 osumaa. en- ja fi-easy-ratkaisut vastaavat fi:tä.
- Kaappaus fi-1280: seitsemän vaihetta, luku ja yksikkö LaTeXissa, desimaalipilkku, ei leikkautumista.
