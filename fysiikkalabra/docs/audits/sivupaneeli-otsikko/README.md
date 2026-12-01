# Sivupaneeli: otsikko ja polku (opettaja 2026-12-01)

`ennen/` ja `jalkeen/`: FY4 luku 14 (`fy4-14`), tehtävät teorian vieressä (sivupaneeli), fi ja en, 1280 ja 1600 px.
Bugi: kielivalikko meni paneelin työkalurivin ("Tallenna työ tiedostoon", "Palauta", "Sulje sivunäkymä") päälle ja
otsikon linkit puristuivat. Korjaus (`templates/site.css`, vain `html.tasks-split`, 1100 px:stä): otsikon linkit
piiloon, Edellinen / Seuraava vain nuolina (nimi jää `aria-label`iin), otsikko pysyy lukupalstan sisällä.
Normaalinäkymä ei muutu. Tarkistus: `check_layout.py`, tila `side` (`sidehead`); testi `test_check_layout.py`.
Tumma kuvapari puuttuu: sivustolla ei ole tummaa teemaa (`site.css`), joten se olisi sama kuin vaalea.

## Vaihepalkki ja Kuuntele (koordinaattorin välittämä, opettaja 2026-12-01, fi FY8 luku 14, ~1250 px)
`vaihepalkki-fy8-14-*`: sivupaneelissa kapea lukupalsta jätti vaiheet 5–7 Kuuntele-painikkeen alle. Korjaus: sivupaneelitilassa
(1100 px:stä) vaihepalkki on samassa kompaktissa muodossa kuin alle 700 px:n näkymässä (yksi painike "1/7 Pohdinta", lista avautuu
siitä). Tarkistus `sidehead` havaitsee myös vaihepalkin vaakasuuntaisen vierityksen ja vaiheen Kuuntele-painikkeen alla.
