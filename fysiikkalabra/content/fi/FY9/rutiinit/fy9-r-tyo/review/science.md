VERDICT: PASS
CONTENT-HASH: b47b4158590a4b00

## Blocking
None.

## Polish
- tyo-cm, konteksti laatikko: työpöydän vetolaatikon matka on enintään $95\,\text{cm}$. 43 rivissä 300:sta laatikko liikkuu yli $60\,\text{cm}$, mikä on pitkä matka työpöydän laatikolle. Yläraja $50$–$60\,\text{cm}$ olisi uskottavampi.
- Testi tyo-m F = 15,0 N, s = 1,52 m: syöte ei ole minkään kontekstin alueella (kelkalla s ≥ 10 m, köydellä F ≥ 50 N, laatikolla F ≥ 20 N). Laskusta testi on oikein, mutta oppilas ei koskaan näe tällaista riviä.
- Järkevyys (kaikki variantit ja kielet): $W/s\approx F$ toistaa vain sijoituksen takaperin. Ei väärin. Tarkistus kokoluokasta olisi vahvempi, esimerkiksi "noin $F$ newtonia $s$ metrin matkalla".

## Checked
- `rutiini-hash` alussa ja lopussa sama: b47b4158590a4b00.
- Laskin uudelleen kaikki 600 riviä ja kaikki 1800 virhearvoa omilla kaavoillani (Decimal, ROUND_HALF_UP, pienimmän annetun luvun merkitsevät numerot). Kaavat: tyo-m $Fs$; tyo-cm $Fs/100$. Virheet laskettu raaka-arvoista: $F/s$, $F+s$, $Fs$, $100Fs$, $Fs/10$. Poikkeamia 0, eikä yhdessäkään rivissä ole poikkeavaa sn-arvoa.
- Laskin itse kaikki 10 käsin laskettua testiä, esim. 33,3 · 4,01 = 134; 33,3 · 0,451 = 15,0; 12,7 · 0,883 = 11,2. Kaikki täsmäävät.
- Vastausten vaihteluväli kontekstiaan kohti: laatikko 40,0–900 J, kelkka 150–999 J, köysi 75,0–900 J; vetolaatikko 0,800–28,5 J, kassi 8,00–76,0 J, kärry 5,00–49,5 J. Voimat ja matkat ovat realistisia, ja nostot ovat tasaisia, joten köyden voima on painon suuruinen.
- Virhepalautteet vastaavat sitä, mikä arvon tuottaa: cm jätetty muuntamatta ($100\times$), muunnos kerrottu ($10^4\times$), kerroin 0,1 ($10\times$), jakolasku. Väärää fysiikkaa niissä ei ole.
- Ehto "vakiovoima, liikkeen suuntainen" sanotaan sekä tilanteessa että periaatteessa (fi, en, fi-easy). Kaava $W=Fs$ ja yksikkömuunnos cm → m ovat oikein (`yksikot.json`: etuliite c = 1e-2).
- `physics_phrases.py` kolmelle kielitiedostolle: ei osumia.
