VERDICT: PASS
CONTENT-HASH: 0ae0240a57cb3a5d

## Blocking
None.

## Polish
- Aiemmasta raportista, muutoksen ulkopuolella: pienillä erotuksilla (esim. 1,25 − 1,05 = 0,200) kolmas numero on lähtöarvoja tarkempi.

## Checked
- Delta edellisestä PASSista (77647a2627897a3c). Ainoa muutos on variantin `kuva` rivi Muunnokset: kaasun tekemälle työlle on annettu tunnus (fi ja fi-easy W_k, en W_g), ja kaasuun tehty työ on W = −W_k. Luettu kaikilla kolmella kielellä.
- Laskettu uudelleen: W_k = 250 kPa · 3,0 l = 750 J, joten W = −0,750 kJ. Paine on vakio, joten W_k = pΔV pätee. Kaasu laajenee, joten W_k on positiivinen ja W negatiivinen.
- Tunnus on nimetty rivillä ("Kaasun tekemä työ on", "Kaasu tekee työn", "The work done by the gas is"). Se on sama kuin FY3:n luvuissa: W_k = pΔV luvussa fy3-11 ja W_g englanniksi. Kaavassa ΔU = Q + W tunnus W on edelleen kaasuun tehty työ, joten tunnukset eivät sekoitu.
- Kaava, sijoitus, vastaus ja järkevyys sopivat uuteen riviin. 12 testiä täsmää omiin kaavoihini.
- `rutiini.py check`: ok, 3 varianttia, 900 ilmentymää. Malli, lukuarvot ja virhepalautteet eivät muuttuneet.
