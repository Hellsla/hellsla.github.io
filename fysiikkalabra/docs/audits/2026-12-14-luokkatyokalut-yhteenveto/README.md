# 79.4 Luokkahuonetyökalut: yhteenveto (B 422, PR #1430)

Kuvat 390 ja 1280 px, ennen ja jälkeen (`*-ennen-*`, `*-jalkeen-*`).

1. **Opettajan työkalut -sivu** (`tyokalut.html`): erillinen Luokkanäyttö-kortti pois (`build.py`, yksi lohko). Ruukkitaulu on Luokkahuonetyökalut-sivulla. Kuva "ennen" on sama sivu, johon poistettu kortti on lisätty takaisin (yliviivattu otsikko).
2. **Luokkahuonetyökalut-sivu**: toisto pois siististi: etusivun yläpalkissa vain merkki ja FI/EN (ei otsikkoa, ei painikeriviä), otsikko kerran h1:nä, työkalut kerran korttina. Työkalusivuilla palkki ennallaan (siirtyminen työkalusta toiseen).
3. **Ajastin (Kehäajastin + Ajastin)**: `tyokalut/luokka/ajastin.html` (fi, en) näyttää Kehäajastimen (`tyokalut/kehaajastin.html?tool=1`, sama kehä ja takomoanimaatio) kehyksessä: 5 min alussa, −1/+1/+5, valmiit ajat 1–45 min, oma aika, koko näyttö (painike ja F), ääni. Ilman `tool=1` kehaajastin.html on ennallaan (Ruukkitaulun kortti käyttää sitä). `luokka/kehaajastin.html` (fi, en) ohjaa uuteen sivuun. Mitään ei tallenneta: ei Kehäajastin eikä Ajastin kirjoittanut localStorageen, joten ei tallennettuja asetuksia menetetä; Oppitunnin rytmityksen pohjat (`luokka:v1:rytmitys`) ennallaan. Vanha `tyokalut/ahjo/` on jo nimetty uudelleen (B 400).
4. **Onnenpyörä** omana korttinaan ja sivunaan tulee #1345:stä (79.3), joka on yhdistetty tähän haaraan; Ruukkitaulun oma onnenpyörä ennallaan.

Testi: `scripts/test_luokkatyokalut.py` (ajastintesti kirjoitettu kehykselle; etusivun toisto, vanhat osoitteet, koko näyttö).
Huom: sivu 1 on rakennettu paikallisesti (`build.py fy3-6`); CI:n site-preview näyttää todellisen sivun.
