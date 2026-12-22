VERDICT: PASS
CONTENT-HASH: 83efc417651dd783

## Blocking

## Polish
- lesson.md "Kaava" (`tehonkulutus johtimessa :: P = UI`) — otsikko rajaa kaavan johtimeen, vaikka teksti sanoo sen pätevän kaikille komponenteille — kirjoita "sähköteho komponentissa :: P = UI".
- inquiry.json "simulaatio"/koe-1, koe-2 — lämpötilat nousevat normaalinopeudella vain noin 0,6 °C ja 1,2 °C minuutissa (capture #4), joten lasien ero näkyy huonosti — maininta kokeen intron alussa: "valitse nopeus *nopea*" tai lukemista P-palkeista.
- inquiry.json "koe-1" johtopäätöksen malli — "P₂ ei kasvanut koko ajan" jää ilman perustetta, jos opiskelija ei kokeile R₂ < 4 Ω tai R₂ > 4 Ω riittävän pitkälle — lisää esimerkkiarvoihin 2 Ω tai selitä lause (teho on suurin, kun R₂ = R₁).
- lesson.md "Paahdin ja sen johto" — lause "Tämä teho jakautuu koko johdon pituudelle" tulee ennen kuin sen merkitys (pieni teho metriä kohti) selitetään — siirrä perään: "joten johto lämpenee vain vähän".
- lesson.md "jako"-kuva on Ydinajatuksessa ennen kokeita — kuva antaa vastauksen vasta teoriavaiheessa, joten sallittu, mutta varmista, ettei se näy ennen Tutki-vaihetta.

## Checked
- Oppimispolku: kertaus (Ohmin laki) → ennusteet sarja/rinnan → sim → johtopäätös → teoria → esimerkki; alun paahdinkysymys vastataan kohdissa "Paahdin ja sen johto", pohdi ja tarkistus-3.
- Ennusteet voi kumota: kokeet sarja ja rinnan antavat vastakkaiset tulokset; jokaisen väärän vaihtoehdon palaute korjaa väärinkäsityksen mallin luvuilla.
- Muuttujien hallinta: U, R₁ ja kytkentä lukittu, vain R₂ vaihtelee; mittaussarakkeet sopivat kysymykseen (P₁+P₂ vs. P).
- Mallin arvot on nimetty malliarvoiksi ja yksinkertaistukset sanottu (ideaalilähde, ei häviöitä).
- Esimerkki on porrastettu 7 vaiheeseen (tunnetut, periaate, kaava, yksiköt, sijoitus, tulos, järkevyys); laskut tarkistettu (9,6 W, 4,8 W, 4320 J).
- Siirtotehtävä: vastaus 37,2 min oikein; vihjeet kolmiportaiset, virhearvot (2235, 77,6, 447) vastaavat todellisia virheitä.
- Etsi virhe ja tarkistus 1: virheelliset vaihtoehdot perustuvat todellisiin väärinkäsityksiin, palaute selittää.
- Paahdin-laskut (59 Ω, 3,9 A, 0,8 W, suhde ≈1200) täsmäävät.
- Kuvat (kaaviot, pylväät, kuvaaja, T(t)) ovat selkeitä ja tekstiä lyhyt; sim 390 px:llä ja 1280 px:llä käyttökelpoinen, ei leikkautumia.
- Suomi: selkeä, helppo taso, kaavat kaksoispisteellä; ei korjattavaa virhettä; lähtölipun kysymykset testaavat P = UI ja RI².
