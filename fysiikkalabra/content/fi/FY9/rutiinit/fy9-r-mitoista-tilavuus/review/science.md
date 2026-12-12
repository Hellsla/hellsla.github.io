VERDICT: PASS
CONTENT-HASH: db1807618d73953b

## Blocking
- Ei estäviä. Kierroksen 1 kohta 1 on korjattu kaikilla kolmella kielellä. Vastaus-vaiheen `\text{cm^3}` ja `\text{cm^2}` ovat nyt `\text{cm}^{3}` ja `\text{cm}^{2}`. Sivuston oma `templates/vendor/katex/katex.min.js` renderöi ne virheittä (`throwOnError`).

## Polish
- Ei muuta. fi-easyn otsikko "Onko järkevä?" (aiemmin "Onko järkevä?.") on korjattu.

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: db1807618d73953b.
- Muuttuneet kohdat: vain Vastaus-rivit ja fi-easyn otsikot. Pohja (alueet, kaavat, testit) ei ole muuttunut kierroksen 1 jälkeen.
- Varmistukseksi rakensin taulukon uudelleen ja laskin kaikki 600 riviä kaavoilla $lwh$ ja $lw$ (Decimal, ROUND_HALF_UP, 3 merkitsevää numeroa). Poikkeamia 0.
- Laskin kaikki 24 testiä. Poikkeamia 0.
