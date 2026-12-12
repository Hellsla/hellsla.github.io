VERDICT: PASS
CONTENT-HASH: c3e414218ad8df24

## Blocking
None.

## Polish
- jakso10/jakso20, kysymys: jousen ja viivaimen konteksteissa kysytään "yhden heilahduksen jaksonaika", vaikka tilanne puhuu värähdyksistä. Fysiikka on oikein; "yhden värähdyksen" sopisi paremmin. (Ennallaan kierroksesta 1.)
- jakso20/heiluri: "pitkän heilurin" jaksonaika 1,40–2,50 s vastaa noin 0,5–1,6 m:n heiluria, joka on tavallinen eikä erityisen pitkä. (Ennallaan.)

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: c3e414218ad8df24.
- Muutos edellisen raportin jälkeen: vain fi-easy-tekstin kirjoitusvirhe "Kun ajan otetaan" → "Kun aika otetaan" (kaksi Periaate-vaihetta). Fysiikka ei muuttunut. Pohja ja testit ennallaan.
- Tuore paketti: laskin kaikki 691 riviä ja jokaisen virhearvon omilla kaavoillani (t/10, t/20, u/10; virheet t, t/9, 10t, t/10, u, 10u), Decimal ja ROUND_HALF_UP. Poikkeamia 0. Kaikki 16 testiä täsmäävät.
- Vaihteluvälit ennallaan: heiluri 1,40–2,50 s, jousi 0,500–1,30 s, keinu 3,00–4,50 s, viivain 0,200–0,499 s, u(T) 0,010–0,049 s.
- `physics_phrases.py`: 0 osumaa kolmella kielellä.
