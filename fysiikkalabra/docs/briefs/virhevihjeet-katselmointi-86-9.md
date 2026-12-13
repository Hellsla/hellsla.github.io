# Virhevihjeiden katselmointi (86.9, B 411 ehto: pedagoginen + tieteellinen)

Tekstit ovat `lang/{fi,en,fi-easy}.json`-tiedostoissa avaimilla `virhe_<perhe>_<1-3>` sellaisina kuin opettaja ne hyväksyi (B 411). **Katselmointi löysi
korjattavaa; B 411:n mukaan muuttuvat sanamuodot palaavat opettajalle. PR #1413 ei saa mennä mainiin ennen kuin opettaja on hyväksynyt alla olevat muutokset.**

## Löydökset, jotka muuttavat tekstiä (odottavat opettajaa)
1. **Osioiden nimet (kaikki perheet, porras 3, kaikki kielet; pedagoginen + tieteellinen):** oppilas näkee osiot *Teoria* ja *Esimerkit*; "Selitä" ja "Sovella" ovat sisäisiä avaimia, ja "Sovella" on myös moduulin *Sovella itsenäisesti*. Korvataan: "Teoria-osasta", "Esimerkit-osan esimerkkiin" (en: "Theory section", "Examples section").
2. **kerto-jako 2:** "osoittajassa/nimittäjässä" ei sovi tulokaavaan (W = Fs). fi: "Kirjoita ensin kaava symboleilla ja katso, mitkä suureet kerrotaan keskenään ja mitkä jaetaan. Sijoita luvut vasta sen jälkeen. Vastaus ja ratkaisu löytyvät alta." (en: "…which quantities are multiplied together and which are divided. Substitute the numbers only after that…"; fi-easy: "Kirjoita ensin kaava kirjaimilla. Katso, millä kirjaimilla kerrotaan ja millä jaetaan. Laske luvuilla vasta sitten. Vastaus ja ratkaisu ovat alla.")
3. **kerto-jako 3:** "miten haettu suure määritellään" ei aina pidä; fi: "Katso luvun Teoria-osasta, mistä kaavasta haettu suure lasketaan, ja vertaa omaa laskuasi Esimerkit-osan malliesimerkkiin."
4. **kaanteinen 1 (fi):** "osa" on harhaanjohtava; fi: "Mieti, kumpi suure jaetaan kummalla. Mitä yksikköä haettu suure käyttää?"
5. **kaanteinen 2 (kaikki kielet; väite on epätosi, kun suureilla on sama yksikkö, esim. hyötysuhde, taitekerroin):** fi: "Kirjoita laskuun yksiköt mukaan ja tarkista, tuleeko tulokselle haetun suureen yksikkö. Jos suureilla on sama yksikkö, palaa suureen määritelmään: mikä jaetaan millä? Vastaus ja ratkaisu löytyvät alta." en: "Keep the units in your calculation and check that the result gets the unit you are looking for. If both quantities have the same unit, go back to the definition: what is divided by what? The answer and the solution are below." fi-easy: "Kirjoita yksiköt laskuun mukaan. Tuleeko tulokselle oikea yksikkö? Jos luvuilla on sama yksikkö, katso suureen määritelmästä, mikä jaetaan millä. Vastaus ja ratkaisu ovat alla."
6. **potenssi 1 (fi):** "neliöjuuren sisällä" → "alla"; fi-easy: "kirjain" eikä "luku": "Onko kaavassa jokin kirjain potenssissa (esimerkiksi merkki ²) tai neliöjuuren alla (√)? Mitä tulokselle tapahtuu, kun se kaksinkertaistuu?"
7. **potenssi 3:** "miksi suure esiintyy potenssina" → fi: "Katso luvun Teoria-osasta, miten suure esiintyy kaavassa (potenssissa tai juuren alla), ja vertaa Esimerkit-osan mallitehtävään."
8. en: "put in the numbers" → "substitute the numbers" (kerto-jako 2, potenssi 2). Pedagoginen vaihtoehto: "Jos tarvitset, vastaus ja ratkaisu löytyvät alta." (valinnainen, opettajan päätös).

## Moottorikorjaukset tehty tässä PR:ssä (tieteellinen katselmointi)
- potenssi vain eksponenteille 2, −2 ja ½ (ei T⁴, ei kuutiota); aina kaksi samaa virhettä (otsikko ja koodi samat).
- Negatiivinen potenssi ei ole "unohtunut neliö" (`x**-1` ei tuota potenssi-ehdokasta).
- Pelkkä luku (2, ½, 10^k, 3,6, 60, 3600) ei ole suure: ei kerto-jako- eikä kaanteinen-ehdokasta (`x/60`, `E/2`).
- Dokumentoitu: kerto-jako vaihtaa yhden tekijän kerrallaan (a/(b·c) → a·b/c, a·c/b), ei a·b·c.
- Seuraus kattavuuteen: 668 tehtävää 2278:sta (29 %) saa ehdokkaan (ennen 747); 648 yhden yrityksen, loput kaksi.

## Hyväksyttävissä sellaisenaan
kerto-jako 1 (kaikki kielet), kaanteinen 1 (en, fi-easy), potenssi 2 (fi, fi-easy), ±5 %/±2 % -kaistat, kahden perheen törmäyssääntö, merkki/10^k/aika-pudotus; mikään teksti ei sisällä lukua, vastausta tai lauseketta.

## Uusintakatselmointi (B 412:n muutosten jälkeen)
- Pedagoginen: kaikki hyväksyttävissä. Tieteellinen: tekstit hyväksyttävissä; yksi **valinnainen** fi-easy-ehdotus opettajalle, `virhe_kaanteinen_2`: "Jos luvuilla on sama yksikkö" → "Jos molemmilla on sama yksikkö, katso suureen määritelmästä, mikä jaetaan millä." (ei sovellettu, odottaa opettajaa).
- Moottorikorjaukset uusinnasta tehty: eksponentin on oltava kirjoitettu (2, −2, ½), ei datasta laskettu (`0.5 ** (t/T)`); π ja √2, √3 ovat kertoimia eikä suureita. Kattavuus nyt 664/2278 (29 %), 646 yhden yrityksen.
