# fy4-10: kuvakoosteen työkalut (väliaikainen, poista ennen yhdistämistä)

Työ siirtyi kesken toiselle työntekijälle (2026-12-20). Näillä kuvakoosteen saa tehtyä uudelleen, jos `sim.js` vielä muuttuu.

- `ennen/`: kaappaukset mainin `sim.js`:stä (ennen-tila), valmiina.
- `cap.py <tunniste> [tila …]`: kaappaa tilat `preview/`-sivulta (`python scripts/build.py fy4-10` ensin) kansioon `shots/<tunniste>/` skriptin viereen. Jälkeen-kuvat: `python cap.py jalkeen`.
- `kooste.py`: kokoaa viisi kuvaa (`fy4-10-ennen-jalkeen`, `-pari-390`, `-koko-360`, `-koko-1280`, `-en-390`) kansioista `shots/ennen` ja `shots/jalkeen`.

Skriptien polut osoittavat alkuperäisen istunnon työkansioon; kopioi `ennen/` kansioksi `shots/ennen` skriptien viereen ja aja sieltä.
