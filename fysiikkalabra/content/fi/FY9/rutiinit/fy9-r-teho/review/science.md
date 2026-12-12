VERDICT: PASS
CONTENT-HASH: 14958d5d42286b44

## Blocking
None.

## Polish
- Kolme testiä ei ole minkään kontekstin alueella. teho-w E = 777 J, t = 13,7 s: lampulla t ≥ 20 s, moottorilla t ≤ 10 s, laturilla t ≥ 50 s. teho-min E = 123 kJ, t = 17,4 min: imurilla E ≥ 300 kJ, kannettavalla t ≥ 30 min. teho-min E = 47,0 kJ, t = 41,0 min: kannettavalla E ≥ 50 kJ, valaisimella E ≤ 30 kJ. Kaikki kolme ovat laskusta oikein, mutta oppilas ei koskaan näe tällaista riviä.
- teho-min-ei-minuutteja ja teho-min-60-vaarin: "jakajassa on $60\,\Delta t$" ja "$P=\Delta E/(60\,\Delta t)$" käyttävät symbolia $\Delta t$ minuuttien lukuarvona, vaikka $\Delta t$ on ratkaisussa suure, jolla on yksikkö. Selvempää olisi kirjoittaa "kerro minuuttien luku 60:llä". Sama koskee palautteiden $1000\,\Delta E$ ja $\Delta t/60$ muotoja.

## Checked
- `rutiini-hash` alussa ja lopussa sama: 14958d5d42286b44.
- Laskin uudelleen kaikki 1200 riviä ja kaikki 3300 virhearvoa omilla kaavoillani (Decimal, ROUND_HALF_UP). Kaavat: $E/t$ (W, kW), $1000E/(60t)$ ja $60E/t$ (kWh, min → kW). Virheet raaka-arvoista: $Et$, $t/E$, $1000E/t$, $E/(60t)$, $60000E/t$ ja $E/t$. Poikkeamia 0. Palautteet kuvaavat oikean syyn: minuutit jätetty muuntamatta, kilo jätetty muuntamatta, 60 väärällä puolella, tulo tai käänteisluku. "teho-kw-ei-kilo" $=1000E/t$ on teho watteina, kuten palaute sanoo.
- Laskin itse kaikki 20 testiä, esim. 777/13,7 = 56,7; 237/113 = 2,10; 123 000/(60 · 17,4) = 118; 0,0730 · 60/2,60 = 1,68. Kaikki täsmäävät.
- Vastausten vaihteluväli ja uskottavuus: LED-lamppu 2,03–49,4 W, pieni moottori 30,1–329 W, laturi 5,01–19,8 W, vedenkeitin 1,33–3,00 kW, hissi 3,75–19,9 kW, liesilevy 1,03–2,50 kW, ledivalaisin 2,78–16,7 W, kannettava 13,9–82,5 W, pölynimuri 254–999 W, keitin 0,868–2,99 kW, uuni 0,501–3,00 kW, kiuas 4,00–9,00 kW. Kaikki ovat todellisten laitteiden tehoja.
- Yksiköt: min = 60 s, kW·h = 1e3 · 3600 J (`yksikot.json`), kJ/s = kW, kWh/h = kW. Teksti "LED-lamppu muuttaa sähköenergiaa valoksi ja sisäenergiaksi" noudattaa P1-sääntöä. Periaate "energian muutos jaettuna ajalla" antaa keskimääräisen tehon, mikä sopii näihin tilanteisiin.
- `physics_phrases.py` kolmelle kielelle: ei osumia.
