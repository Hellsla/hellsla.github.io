VERDICT: FAIL
CONTENT-HASH: 3c9866db92ddb26c

## Blocking
1. **A, ek-kmh, Järkevyys (fi ja fi-easy).** Lause "… antavat ${{a}}\,\text{kJ}$, joka on tämän kokoiselle kulkuneuvolle kilojoulen kokoluokkaa" näkyy joka rivissä. Väite on väärä suurimmassa osassa rivejä: 188 rivissä 300:sta vastaus on vähintään $10\,\text{kJ}$ ja 82 rivissä vähintään $50\,\text{kJ}$. Esimerkiksi moottoripyörän $350\,\text{kg}$ ja $120\,\text{km/h}$ antavat $194\,\text{kJ}$. Luku ei ole kilojoulen kokoluokkaa. Rivi myös sanoo vastauksen olevan oikeaa kokoa riippumatta siitä, mikä luku siihen sijoitetaan. Englanninkielinen rivi ("a few kilojoules or more") on eri väite, joten kielet eivät myöskään ole keskenään johdonmukaisia. Korjausehdotus kaikille kolmelle kielelle on oikea tarkistus, esimerkiksi $2E_\text{k}/v^2\approx m$ muunnetulla nopeudella $v/3{,}6$. Toinen vaihtoehto on kontekstikohtainen kokoluokka.

## Polish
- ek-t, Järkevyys: "noin puolet massasta kertaa nopeuden neliö tuhansina jouleina" on oikein, kun massa on tonneina, mutta se vain toistaa kaavan. Lause "kun nopeus kaksinkertaistuu, liike-energia nelinkertaistuu" (ek-t, ek-kmh) ei tarkista tätä ilmentymää.

## Checked
- `rutiini-hash` alussa ja lopussa sama: 3c9866db92ddb26c.
- Laskin uudelleen kaikki 900 riviä ja kaikki 3300 virhearvoa omilla kaavoillani (Decimal, ROUND_HALF_UP). Kaavat: ek-ms $\tfrac12mv^2$; ek-t $\tfrac12(1000m)v^2/1000$; ek-kmh $\tfrac12m(v/3{,}6)^2/1000$. Virheet raaka-arvoista: $mv^2/2000$ (km/h jätetty muuntamatta), $mv/7200$, $mv^2/12960$ (puolikas puuttuu), $mv^2/25{,}92$ (tulos jouleina), $\tfrac12mv^2/1000$ (tonnit jätetty muuntamatta), $500mv^2$ ja $(\tfrac12mv)^2$. Poikkeamia 0, eikä sn-poikkeamia ole. Jokainen palaute kuvaa juuri sen virheen, joka arvon tuottaa.
- Laskin itse kaikki 16 testiä, esim. 0,5 · 72,4 · 3,35² = 406; 0,5 · 1370 · 17,3² = 205 kJ; 0,5 · 300 · (60/3,6)² = 41,7 kJ. Kaikki täsmäävät.
- Vastausten vaihteluväli: juoksija 90,0–999 J, luistelija 180–999 J, jalkapallo 5,49–202 J (0,40–0,45 kg ja enintään 30 m/s), henkilöauto 28,8–810 kJ, kuorma-auto 96,0–991 kJ, linja-auto 256–999 kJ, pyöräilijä 0,608–8,59 kJ, moottoripyörä 12,3–194 kJ, moottorikelkka 3,86–111 kJ. Massat ja nopeudet ovat realistisia.
- Yksiköt: t = 1e3 kg, km/h = 1000/3600 m/s, kJ etuliitteellä (`yksikot.json`). Kaava ja symboli $E_\text{k}$ ovat oikein.
- `physics_phrases.py` kolmelle kielelle: ei osumia.
