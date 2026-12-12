VERDICT: PASS
CONTENT-HASH: 5de23b0ce9f36306

## Blocking
None.

## Polish
- [Minor] fi, teho Järkevyys: "$P/U\approx I$" on kehäpäätelmä (kaava takaperin). Parempi suuruusluokkatarkistus kuten teho-mA:ssa.
- [Minor] fi, teho-mA Vastaus: "jännitteessä on 2 merkitsevää numeroa" on kovakoodattu, kun muissa muuttujissa on {{sn}}. Paketin arvoilla se pitää (U aina 2 sn), mutta I=100 mA on epäselvä sn:n kannalta; mainitse "virran tarkkuus ei rajoita" tai jätä.
- [Minor] fi, teho-mA Muunnokset: "$I={{I}}\cdot0{,}001\,\text{A}$" on hyvä; kovakoodattu desimaalipilkku fi:ssä ja pistejono en:ssä on oikein kielen mukaan.
- [Minor] fi, virta-tilanne "Pieni sähkömoottori ottaa tehon ..." kuulostaa teknisesti kömpelöltä; "Moottorin teho on ... ja jännite ..." sujuvampi.

## Checked
- Luettu fi, en ja fi-easy sekä paketti (teho, teho-mA, virta). Ei kuvia; sivua ei renderöity.
- LaTeX: \text{V}\cdot\text{A}, \text{mA}, \Rightarrow, \dfrac, ohut väli; tilanne ensin, kysymys viimeisenä; ratkaisun järjestys oikea. Desimaalipilkku fi/fi-easy ($0{,}001$) ja piste en ($0.001$) oikein. Virheselitykset selkeitä.
- Hash alussa ja lopussa sama.
