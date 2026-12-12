VERDICT: FAIL
CONTENT-HASH: ed7508cca52dcec7

## Blocking
1. **A, vastauksen yksikkö ei näy. Vastaus-vaihe molemmissa varianteissa, fi, en ja fi-easy.** Vastausrivillä on `$V={{a}}\,\text{cm^3}$` ja `$A={{a}}\,\text{cm^2}$`. KaTeX ei hyväksy merkkiä `^` `\text`-komennon sisällä. Kokeilin sivuston omalla `templates/vendor/katex/katex.min.js`:llä: "KaTeX parse error: Expected 'EOF', got '^'". Auto-render jättää kaavan raakatekstiksi, joten ratkaisun vastausrivi ja sen yksikkö näkyvät oppilaalle rikki. Muualla samoissa teksteissä on oikea muoto `\text{cm}^{3}`. Korjaus: `\text{cm}^{3}` ja `\text{cm}^{2}` näihin kuuteen riviin (2 per kieli).

## Polish
- Ei muuta.

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: ed7508cca52dcec7.
- Laskin uudelleen kaikki 600 riviä ja jokaisen virhearvon omilla kaavoillani: $lwh$ ja $lw$, virheinä $l+w+h$, $lw$, $l+w$ ja $2(l+w)$ (Decimal, ROUND_HALF_UP, 3 merkitsevää numeroa). Poikkeamia 0.
- Laskin itse kaikki 24 käsin laskettua testiä, esim. $5{,}20\cdot3{,}30\cdot1{,}70=29{,}172\to29{,}2$, $14{,}5\cdot9{,}20\cdot2{,}80=373{,}5\to374$ ja $33{,}4\cdot17{,}6=587{,}84\to588$. Kaikki täsmäävät.
- Merkitsevät numerot: tulossa on lähtöarvojen pienin `sn` eli 3. Sääntö on oikein ja sama kuin yksikön teoriassa.
- Vastausten vaihteluvälit ovat realistisia:
  - tulitikkuaski $18$–$68\,\text{cm}^3$ (noin $5\times3{,}5\times1{,}5\,\text{cm}$)
  - suklaarasia $192$–$864\,\text{cm}^3$
  - puupala $96$–$360\,\text{cm}^3$
  - paperiarkki $475$–$655\,\text{cm}^2$ (A4 $29{,}7\times21{,}0=624$)
  - käyntikortti $40$–$54\,\text{cm}^2$
  - vanerilevy $450$–$994\,\text{cm}^2$
- Rajoitteet (alle $1000$ ja tilavuus vähintään $10$) estävät vastauksia, joiden merkitsevät numerot olisivat kaksitulkintaisia.
- Järkevyys-vaiheet pitävät paikkansa koko alueella: $h\ge1{,}50\,\text{cm}$, joten $V>lw$ lukuarvona, ja kumpikin sivu on yli $1\,\text{cm}$, joten $A>l$ ja $A>w$. Virhepalautteet ovat oikein.
