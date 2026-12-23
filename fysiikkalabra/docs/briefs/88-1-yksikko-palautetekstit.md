# 88.1b Yksikön tarkistus: uudet palauteviestit (opettajan hyväksyttäväksi koordinaattorin kautta)

Kolme uutta tekstiä, `lang/<kieli>.json` lohko `js`, kolmella kielellä. Vanhoja tekstejä ei muutettu. Tekstit ovat nyt koodissa
sellaisina kuin alla. **Hyväksytty: opettaja 2026-12-22 "Hyväksyn, kyllä", B 525 (`docs/hyvaksynnat.md` mainissa); tekstit hyväksytty sellaisenaan kaikilla kolmella kielellä.**

| Avain | Milloin | fi | en | fi-easy |
|---|---|---|---|---|
| `check_mistake_unit` | sama suure, mutta luku on oikea väärässä yksikössä tai etuliitteessä (`22,5 km` kun vastaus on `22,5 m`) | Tarkista yksikkö ja etuliite. | Check the unit and its prefix. | Tarkista yksikkö ja sen alku (k, m, c). |
| `check_mistake_dim` | yksikkö on toisen suureen yksikkö (`22,5 kg` matkalle, `5 m/s²` nopeudelle) | Yksikkö ei sovi tähän suureeseen. Tarkista yksikkö. | The unit does not fit this quantity. Check the unit. | Yksikkö ei sovi tähän asiaan. Tarkista yksikkö. |
| `check_unit_unknown` | luvun perässä on teksti, jota taulukko ei tunnista yksiköksi (`22,5 banaania`, `22,5 metriä`); ei yritystä, ei kirjata | Yksikköä ei tunnistettu. Kirjoita se lyhenteellä, esimerkiksi m/s, tai jätä se pois. | Unit not recognised. Write it as a symbol, for example m/s, or leave it out. | En tunnista yksikköä. Kirjoita se lyhenteellä, esimerkiksi m/s, tai jätä se pois. |

Celsius ja kelvin: `27 K` kun vastaus on `27 °C` (ja päinvastoin) käyttää vanhaa tekstiä `check_mistake_kelvin` ("Tarkista kelvinit ja celsiusasteet.").
Oikea vastaus eri yksikössä (`2250 cm` kun vastaus on `22,5 m`) arvioidaan muunnettuna kuten pelkkä luku; teksti on "Oikein." tai
muu vanha teksti. Mitään viestiä ei näytetä, ennen kuin vastaus on kirjoitettu (sitoutuminen ennen palautetta).

## Mitä hyväksytään (päätös koodissa, `templates/virhe.js` `flUnit`)
- ei yksikköä: kuten ennen, pelkkä luku;
- tehtävän oma yksikkö tai sama suure muussa etuliitteessä tai yksikössä: `m/s`, `m s^-1`, `m s⁻¹`, `m·s⁻¹`, `m*s^-1`, `m s-1`, `km/h`, `N/kg` (kun vastaus on m/s²), `kW h`, `J/(kg·°C)` jne.; arvo muunnetaan tehtävän yksikköön;
- `°C`-vastauksessa `C`, `oC` ja `ºC` kelpaavat `°C`:n kirjoitusasuina;
- varaventtiili (nykykäytös): jos tehtävän oma `unit` on tyhjä, laskuri (`kertaa`, `kpl`, `€`, `dB`) tai alkaa kymmenpotenssilla, mitään luvun perässä olevaa ei tarkisteta (192 yksikkömerkkijonoa 217:stä luetaan, 2056 tehtävää 2265:stä; `python scripts/yksikot.py report`).
