# 66.3a: oppituntisivun numerot ja ruoste (kuvat opettajan hyväksyttäväksi)

Muutos (`templates/site.css`, `templates/lesson.js`):
- Tehtävien numerot (`.ex-num`) ovat pyöreitä merkkejä ydintehtäväkorteissa ja FY9-yksiköiden tehtäväotsikoissa, kuten vaiheiden numerot. Tulostuksessa merkit ovat tavallista tekstiä.
- Ruoste (`--copper-ink`, valkoinen teksti noin 5,6:1) vain ensimmäisen vastaamattoman ydintehtävän painikkeessa (`next-task`); muut painikkeet pysyvät vihreinä. Luokka asetetaan `lesson.js`:ssä samasta vastattu-tiedosta kuin vaiheen edistyminen; ei uutta tekstiä, ei tallennusta.
- FY9-yksiköiden kirjoitettavilla tehtävillä ei ole tarkistuspainiketta, jota edistyminen laskisi, joten niissä näkyy vain numeromerkki (ei ruostetta).

Kuvat 360 ja 1280 px: `fy1-1`, `fy5-6`, `fy9-energia` (`*-before.png`, `*-after.png`). "Ennen" on otettu samasta sivusta poistamalla uudet tyylit selaimessa; tehtäväkortin kuva, tehtäväpalkki piilotettu.
Selaintestit (`test_progress.py`, `test_inquiry.py`, `check_layout.py`) ajaa CI; Python-playwright puuttui työympäristöstä.
