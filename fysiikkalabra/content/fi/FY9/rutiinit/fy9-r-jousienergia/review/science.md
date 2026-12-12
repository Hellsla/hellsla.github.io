VERDICT: FAIL
CONTENT-HASH: b5ffbf8a46451f37

## Blocking
1. **A, määritelmä: jousi-m ja jousi-cm, konteksti dynamometri (fi ja fi-easy).** Teksti "Jousi venytetään ${{x}}$ … pitkäksi lepopituudestaan" sanoo, että jousen pituus venytettynä on $x$. Kaava $E_\text{p}=\tfrac12kx^2$ tarvitsee kuitenkin venymän eli pituuden muutoksen lepopituudesta. Pituus ja venymä ovat juuri se ero, jonka tämä kortti opettaa. Englanninkielinen teksti on oikein ("stretched … beyond its rest length"), joten kielet ovat ristiriidassa. Korjausehdotus: "Jousta venytetään ${{x}}\,\text{m}$ lepopituuttaan pidemmäksi" (cm-variantissa sama yksiköllä cm).

## Polish
- jousi-m, dynamometri: venymä on enintään $0{,}300\,\text{m}$ ja $k$ enintään $100\,\text{N/m}$. Silloin voima on $30\,\text{N}$, ja venymä on pidempi kuin koulun dynamometrin asteikko yleensä (noin $10$–$15\,\text{cm}$). 13 rivissä venymä on yli $0{,}20\,\text{m}$. Yläraja $0{,}150\,\text{m}$ olisi uskottavampi.
- Muunnokset ja virhepalautteet puhuvat vain "puristumasta", myös dynamometrin venytyksessä. Esimerkki: "Puristumaa ei ole korotettu toiseen potenssiin". Periaate sanoo oikein "puristuman tai venymän", joten "puristuma tai venymä" kaikkialla olisi johdonmukaisempi.
- Periaatteesta puuttuu ehto, että jousi noudattaa Hooken lakia eli muodonmuutos on kimmoisa. Tällä tasolla tämä on hyväksyttävä yksinkertaistus (C).

## Checked
- `rutiini-hash` alussa ja lopussa sama: b5ffbf8a46451f37.
- Laskin uudelleen kaikki 600 riviä ja kaikki 1800 virhearvoa omilla kaavoillani (Decimal, ROUND_HALF_UP). Kaavat: $\tfrac12kx^2$ ja $\tfrac12k(x/100)^2$. Virheet raaka-arvoista: $\tfrac12kx$, $kx^2$, $\tfrac12kx^2$ (cm jätetty muuntamatta), $\tfrac12k(x/10)^2$, $\tfrac12kx/100$ ja $kx^2/10^4$. Poikkeamia 0. Jokainen palaute kuvaa juuri sen virheen, joka arvon tuottaa.
- Laskin itse kaikki 10 testiä, esim. 0,5 · 137 · 0,0830² = 0,472; 0,5 · 200 · 0,00400² = 0,00160; 0,5 · 85,0 · 0,125² = 0,664. Kaikki täsmäävät.
- Vastausten vaihteluväli: dynamometri 0,0250–4,50 J, lelu 0,125–8,00 J, pallonheitin 0,375–9,00 J ja kynä 0,00160–0,0399 J. Kynän jousella k on 200–800 N/m ja puristuma 4–10 mm, mikä on uskottavaa.
- Symboli $E_\text{p}$ ja kaava ovat MAFY:n mukaiset. Yksikkömuunnos tehdään etuliitteellä c.
- `physics_phrases.py` kolmelle kielelle: ei osumia.
