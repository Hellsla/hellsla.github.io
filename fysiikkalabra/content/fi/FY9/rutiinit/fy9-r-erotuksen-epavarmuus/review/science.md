VERDICT: PASS
CONTENT-HASH: a35b789521b9d492

## Blocking
None.

## Polish
- Useiden testien syötteet ovat kontekstien arvoalueiden ulkopuolella (x₂ = 230 mm, m₁ = 200/190 g, 60,0/58,0 g, 6,00/5,80 g). Vastaus ei riipu niistä. (Ennallaan kierroksesta 1.)

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: a35b789521b9d492.
- Kierroksen 1 Blocking 1 (pyöristyksen peruste) on korjattu kaikissa neljässä variantissa ja kolmella kielellä. Perusteena on nyt käytäntö: "Epävarmuus ilmoitetaan yleensä yhdellä tai kahdella merkitsevällä numerolla", ja vasta sen jälkeen viitataan annettujen epävarmuuksien numeroihin. Kerto- ja jakolaskun sääntöä ei enää esitetä summan perusteena. Tuoreen paketin kaikilla 1200 rivillä sn = 2, joten lause pitää jokaisessa ilmentymässä.
- Kierroksen 1 Blocking 2 (käsikello) on korjattu. Mittalaite on nyt puhelimen sekuntikello, jonka lukemat kymmenesosina (10,0–10,9 s ja 40,0–40,9 s) ovat mahdollisia. Epäsymmetria u₂ > u₁ perustellaan: "lopetushetken ajoittaminen on vaikeampaa". Epävarmuudet 0,10–0,20 s ja 0,30–0,50 s ovat käsiajanotolle realistisia (guardrails: noin 0,2 s).
- Polish (kytkin) korjattu: "koska kosketin kimpoilee sulkeutuessaan" selittää suuremman sulkeutumisen epävarmuuden.
- Pohja (arvoalueet, kaavat, testit) ei muuttunut. Tuore paketti: laskin kaikki 1200 riviä ja jokaisen virhearvon omilla kaavoillani (2u, u₁ + u₂; virheet u, u₁, u₂, |x₂ − x₁|, |m₁ − m₂|, t₂ − t₁). Poikkeamia 0. Kaikki 27 testiä täsmäävät.
- Vaihteluvälit: mm 1,0–2,0; cm 0,10–0,20; massa 0,010–2,0 g; video 0,070–0,13 s; sekuntikello 0,40–0,70 s; kytkin 0,050–0,12 s.
- `physics_phrases.py`: 0 osumaa kolmella kielellä.
