# 40.5 Koetila: ennen ja jälkeen

Kuvat: `ennen-*` (main) ja `jalkeen-*` (tämä PR); `minikoe` = fy9-minikoe-m60-osa2-1, `harjoituskoe` = fy9-harjoituskoe;
fi, fi-easy, en; 390 ja 1280 px. Koe käynnissä, tehtävä 2 (minikoe) / ensimmäinen näkyvä numerokenttä täytetty.

- Murupolku ja Kuuntele-palkki piilossa kokeen ajaksi.
- Alapalkissa tehtävänumerot ajan viereen: täytetty = vastattu, rengas = nykyinen (`aria-current`), ontto = vastaamatta.
  Puhelimella numerot omalla rivillään (vierittyy sivulle), 700 px:stä alkaen kellon vieressä.
- "Tauko"/"Jatka" → taukosymboli / toistosymboli; sanat jäävät painikkeen ruudunlukijanimeksi (`koetila.pause`, `koetila.resume`).
- Kellosta "jäljellä" pois; sana jää kellon ruudunlukijanimeksi (`koetila.left`). "Lopeta koe" pysyy sanana.
- Ei uusia käyttöliittymätekstejä; `lang/` ei muutu.

Avoin kysymys koordinaattorille: numeropainikkeella ei ole ruudunlukijalle tilasanaa (vastattu / nykyinen / vastaamatta);
tila kerrotaan nyt vain ulkoasulla ja `aria-current`illa. Jos tilasanat halutaan, ehdotus: `koetila.answered` "Vastattu".
