VERDICT: FAIL
CONTENT-HASH: 5de23b0ce9f36306

## Blocking
1. **(A, epärealistinen arvoalue, teho-mA/led, fi/en/fi-easy.)** "Koekytkennän LED-valon jännite" on 3,0–9,0 V ja virta 20,0–49,9 mA. Yksittäisen LEDin jännite on noin 1,8–3,5 V, ja tavallisen LEDin suurin sallittu virta on noin 20–30 mA. Paketin 100 led-rivistä noin 85:ssä jännite on yli 3,5 V, ja ylärajalla on 9,0 V ja 49,9 mA. Opiskelija oppii väärän suuruusluokan. Korjaus: U 1,8–3,4 V ja I 10,0–29,9 mA (teho on silloin noin 0,02–0,1 W, ja muunnosvirheet erottuvat silti), tai konteksti "LED-valaisin" nykyisillä arvoilla.
2. **(A, epärealistinen arvoalue, virta/polttimo.)** "Auton polttimon ... käyttöjännite" vaihtelee välillä 6,0–12 V (esimerkiksi 6,9 V, 8,5 V ja 9,7 V). Auton sähköjärjestelmän nimellisjännite on 12 V, vanhoissa autoissa 6 V. Mielivaltainen nimellisjännite, kuten 8,5 V, ei ole todellinen arvo. Korjaus: konteksti "koekytkennän polttimo", tai autossa U = 12 V ja P vaihtelee (esim. 5,0–21 W, vastaus 0,42–1,8 A, alarajaa 0,50 A tarkistettava).

## Polish
- teho/moottori ja virta/moottori: "sähköteho" ja "ottaa tehon" kertovat, että kyse on otetusta sähkötehosta, mikä on oikein. Teho/vastus enintään 36 W pienessä koekytkennässä on suuri mutta mahdollinen.

## Checked
- `rutiini-hash` alussa ja lopussa sama: 5de23b0ce9f36306.
- Laskin itse kaikki 22 käsin laskettua testiä. Esimerkiksi 5,5 · 2,1 = 11,55 → 12; 7,2 · 1,3 = 9,36 → 9,4; 4,5 · 0,250 = 1,125 → 1,1; 9,0 · 0,0499 = 0,449 → 0,45; 6,0 · 0,399 = 2,39 → 2,4; 10/6,0 = 1,67 → 1,7; 9,5/6,0 = 1,58 → 1,6. Kaikki täsmäävät.
- Laskin kaikki 900 riviä ja jokaisen virhearvon omilla kaavoillani. Vastaukset: UI, UI/1000 (mA) ja P/U. Virheet: U/I, U + I, UI, UI/100, 1000UI, PU ja U/P. Poikkeamia 0. Yksikkötaulukon mA-kerroin 10⁻³ on oikea.
- Merkitsevät numerot: teho-mA:n peruste "jännitteessä 2 merkitsevää numeroa" pitää jokaisella rivillä, koska I:ssä on aina 3.
- Vaihteluvälit:
  - vastus 2,0–36 W
  - lamppu 0,60–7,2 W
  - moottori 0,90–24 W
  - taskulampun polttimo 0,25–2,4 W
  - leluauton moottori 0,60–3,6 W
  - virta 0,50–3,5 A
  
  Rajoite 2 Ω ≤ U/I ≤ 25 Ω pitää resistanssit järkevinä. Lukuun ottamatta kohtia 1 ja 2 arvot ovat realistisia.
- Virhepalautteet vastaavat arvojaan, myös "muunnos väärään suuntaan" (×1000) ja "käänteisluku".
- `physics_phrases.py`: 0 osumaa kolmella kielellä.
