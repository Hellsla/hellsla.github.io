VERDICT: PASS
CONTENT-HASH: 4c7fdc07e24e62a4

## Blocking
None.

## Polish
- Järkevyys "noin 10 kPa metriä kohti" on glyserolille karkea: 12,4 kPa/m, eli 10 kPa vastaa 0,81 m (kolmannes riveistä). Esim. "noin 10–12 kPa".
- Glyserolisäiliön syvyys ulottuu 40 metriin; 26 rivillä sadasta se on yli 15 m. Kontekstille sopisi raja noin 2–15 m.
- Pienillä syvyyksillä p − p₀ on noin 20 kPa kokonaisina kilopascaleina, joten h:n kolmas numero on epävarma.

## Checked
- `rutiini-hash` alussa ja lopussa sama. Tuore `rutiini.py review` -paketti on sama kuin annettu.
- Oma skripti, omat SI-kaavat ja omat kuvasta luetut arvot: 8/8 testiä ja 600 riviä (1200 virhearvoa) täsmäävät, 0 poikkeamaa.
- Vaihteluvälit: p 118–597 kPa, h 2,00–40,9 m, p₀ 98,0–103 kPa; tiheydet 1000, 1030 ja 1260 kg/m³.
- Virheet: ρgh yksin, Pa + kPa ilman muunnosta, p₀ vähentämättä ja p₀ lisättynä vastaavat palautteita. Kolme kieltä sanovat saman.
