VERDICT: PASS
CONTENT-HASH: 378391e32b0c757f

## Blocking
None.

## Polish
- teho-min-palautteet (ennallaan): "$60\,\Delta t$", "$P=\Delta E/(60\,\Delta t)$", "$1000\,\Delta E$" käyttävät symbolia lukuarvona. "Kerro minuuttien luku 60:llä" olisi selvempi.

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: 378391e32b0c757f.
- Kierroksen 1 Polish (kolme testiä kontekstien ulkopuolella) on korjattu. Laskin itse: teho-w $777\,\text{J}/23{,}7\,\text{s}=32{,}8\,\text{W}$ (lamppu); teho-min $537\,000\,\text{J}/(17{,}4\cdot60\,\text{s})=514\,\text{W}$ (pölynimuri); $84\,000\,\text{J}/(41{,}0\cdot60\,\text{s})=34{,}1\,\text{W}$ (kannettava). Kaikki vastaukset täsmäävät, ja syötteet ovat kontekstien alueilla.
- Tekstimuutokset: "watteina" (fi, fi-easy) ja fi-easy-otsikko; fysiikka ei muuttunut.
- Laskin uudelleen kaikki 20 testiä ja, tuoreena otoksena, kaikki 1200 riviä omilla kaavoillani ($E/t$; $1000E/(60t)$; $60E/t$ kWh → kW): poikkeamia 0.
- `physics_phrases.py` kolmelle kielelle: ei osumia.
