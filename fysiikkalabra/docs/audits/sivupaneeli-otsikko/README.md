# Sivupaneeli: otsikko ja polku (opettaja 2026-12-01)

`ennen/` ja `jalkeen/`: FY4 luku 14 (`fy4-14`), tehtävät teorian vieressä (sivupaneeli), fi ja en, 1280 ja 1600 px.
Bugi: kielivalikko meni paneelin työkalurivin ("Tallenna työ tiedostoon", "Palauta", "Sulje sivunäkymä") päälle ja
otsikon linkit puristuivat. Korjaus (`templates/site.css`, vain `html.tasks-split`, 1100 px:stä): otsikon linkit
piiloon, Edellinen / Seuraava vain nuolina (nimi jää `aria-label`iin), otsikko pysyy lukupalstan sisällä.
Normaalinäkymä ei muutu. Tarkistus: `check_layout.py`, tila `side` (`sidehead`); testi `test_check_layout.py`.
Tumma kuvapari puuttuu: sivustolla ei ole tummaa teemaa (`site.css`), joten se olisi sama kuin vaalea.
