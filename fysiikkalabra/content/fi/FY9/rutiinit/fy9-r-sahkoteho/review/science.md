VERDICT: PASS
CONTENT-HASH: 33f3fcd8107c1adf

## Blocking
None.

## Polish
- virta/moottori: tilanne muuttui muodosta "ottaa tehon" muotoon "Pienen sähkömoottorin teho on P". Moottorin teho voi tarkoittaa mekaanista antotehoa, ja I = P/U pätee vain otetulle sähköteholle. Sähköenergiapohjassa sama kohta korjattiin muotoon "sähköteho". Sama sana tähän (fi, fi-easy, en) poistaisi tulkinnan ja pitäisi pohjat yhtenäisinä. Tasolle sopiva yksinkertaistus, ei estä.
- virta/polttimo: tehot 6,0–20 W 12 V:lla ovat oikeaa suuruusluokkaa (auton polttimot 5–21 W), mutta välit kuten 7,3 W tai 8,6 W eivät ole tavallisia nimellistehoja. Ei väärää kuvaa.

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: 33f3fcd8107c1adf.
- Kierroksen 1 Blocking 1 (LED) on korjattu. Arvoalue on nyt U 1,8–3,4 V ja I 10,0–29,9 mA. Tämä vastaa yksittäistä LEDiä, ja teho on 0,018–0,10 W. Uudet testit: 3,4 · 29,9 mA = 0,1017 W → 0,10; 1,8 · 10,0 mA = 0,0180 W → 0,018. Peruste "jännitteessä 2 merkitsevää numeroa" pitää, koska I:ssä on aina 3.
- Kierroksen 1 Blocking 2 (auton polttimo) on korjattu. U on aina 12 V, ja rajoite I ≥ 0,50 A rajaa tehon välille 6,0–20 W. Virta on 0,50–1,7 A.
- Tuore paketti: laskin kaikki 842 riviä ja jokaisen virhearvon omilla kaavoillani (UI, UI/1000, P/U; virheet U/I, U + I, UI, UI/100, 1000UI, PU, U/P). Poikkeamia 0. Kaikki 23 testiä täsmäävät.
- Muut vaihteluvälit ennallaan: vastus 2,0–36 W, lamppu 0,60–7,2 W, moottori 0,90–24 W, taskulamppu 0,25–2,4 W, leluauto 0,60–3,6 W.
- `physics_phrases.py`: 0 osumaa kolmella kielellä.
