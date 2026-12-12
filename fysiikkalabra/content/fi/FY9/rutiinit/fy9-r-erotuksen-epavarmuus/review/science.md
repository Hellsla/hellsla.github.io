VERDICT: FAIL
CONTENT-HASH: 7b837b237ca41b10

## Blocking
1. **(A, pyöristyksen peruste, kaikki neljä varianttia, fi/en/fi-easy.)** Vastausvaiheessa lukee: "Annetuissa epävarmuuksissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}." Tämä on kerto- ja jakolaskun sääntö. Tässä tehtävässä lasketaan kuitenkin summa u₁ + u₂, ja yhteenlaskussa tarkkuuden ratkaisevat desimaalit (0,020 + 0,090 = 0,110; 0,52 + 0,52 = 1,04). Annetut luvut (0,11 ja 1,0) ovat hyväksyttäviä, mutta vain siksi, että epävarmuus ilmoitetaan yleensä yhdellä tai kahdella merkitsevällä numerolla. Nyt jokainen ilmentymä opettaa summalle väärän säännön. Korjaus: perusteeksi esimerkiksi "Epävarmuus ilmoitetaan kahdella merkitsevällä numerolla, kuten annetut epävarmuudet."
2. **(A, mittausdata ei ole realistista, aika/kasikello.)** Seinäkellosta "käsin merkiten" luetaan hetket t₁ = 10,0–10,9 s ja t₂ = 40,0–40,9 s, siis sekunnin kymmenesosina. Seinäkello ei näytä kymmenesosia. Lisäksi lopun epävarmuus on 0,30–0,50 s ja alun 0,10–0,20 s, eikä tekstissä ole syytä tälle erolle (rajoite u₂ ≥ 1,5 u₁). Korjaus: vaihda mittalaite sekuntikelloksi tai videoksi, tai anna lukemat kokonaisina sekunteina, joiden epävarmuus on noin 0,5–1 s. Epäsymmetria tarvitsee lyhyen syyn (esim. "loppuhetki on vaikea havaita").

## Polish
- aika/kytkin: tiedonkeruulaitteen epävarmuus on 0,040–0,090 s sulkeutumiselle ja 0,010–0,030 s aukeamiselle. Ero on suuri ilman syytä, ja laite mittaa yleensä millisekunnin tarkkuudella. Syyksi sopisi esimerkiksi "kosketin kimpoilee".
- Useiden testien syötteet ovat kontekstien arvoalueiden ulkopuolella, mutta vastaus ei riipu niistä: x₂ = 230 mm, m₁ = 200/190 g, 60,0/58,0 g ja 6,00/5,80 g.

## Checked
- `rutiini-hash` alussa ja lopussa sama: 7b837b237ca41b10.
- Laskin itse kaikki 27 käsin laskettua testiä. Esimerkiksi 0,73 + 0,73 = 1,46 → 1,5; 0,53 + 0,53 = 1,06 → 1,1; 0,0087 + 0,0087 = 0,0174 → 0,017; 0,021 + 0,034 = 0,055; 0,17 + 0,38 = 0,55. Kaikki täsmäävät.
- Laskin kaikki 1200 riviä ja jokaisen virhearvon omilla kaavoillani. Vastaukset: 2u ja u₁ + u₂. Virheet: u, u₁, u₂, x₂ − x₁, m₁ − m₂ ja t₂ − t₁. Poikkeamia 0.
- Vastausten vaihteluvälit:
  - mm 1,0–2,0
  - cm 0,10–0,20
  - keittiö 1,0–2,0 g
  - koulu 0,10–0,20 g
  - tarkka 0,010–0,020 g
  - video 0,070–0,13 s
  - käsikello 0,40–0,70 s
  - kytkin 0,050–0,12 s
  
  Lukemien epävarmuus on puolesta yhteen asteikkoväliin, mikä sopii guardrailsin asteikkosääntöön.
- Periaate on oikea ja sama kuin FY9-pankissa: summasääntö u₁ + u₂ ja "pahimmassa tapauksessa virheet vastakkaiset". Virhepalautteet vastaavat arvojaan.
- `physics_phrases.py`: 0 osumaa kolmella kielellä.
