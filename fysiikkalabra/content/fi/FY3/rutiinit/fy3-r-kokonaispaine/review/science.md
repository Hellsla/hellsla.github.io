VERDICT: PASS
CONTENT-HASH: 25a444e96b3da196

## Blocking
None.

## Polish
- `syvyys`, Järkevyys: "noin 10 kPa vastaa noin metriä" on glyserolille karkea (0,81 m). Suuruusluokan tarkistuksena riittää.

## Checked
- Kierros 2 (delta kierroksesta 1). `rutiini-hash` alussa ja lopussa sama; tuore paketti on sama kuin annettu.
- Uudet rivit laskettu: 8 testiä ja 600 riviä (1200 virhearvoa) täsmäävät omiin kaavoihini.
- Säiliön syvyys on nyt enintään 15,0 m ja paine 125–280 kPa: realistinen. Koko pohjassa p 118–507 kPa, h 2,02–40,9 m.
- `paine`: "10–12 kPa metriä kohti" pitää (9,8; 10,1; 12,4 kPa/m).
- Uusi virhe `koko-paine` = p/(ρg): palaute (koko paine nesteen paineena, vähennä ilmanpaine) kuvaa juuri tämän arvon kolmella kielellä. `ilman-p0` jäi oikeaan varianttiin.
