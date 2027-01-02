# Tavoitekartta (työjono 115)

Yksi JSON-tiedosto kurssia kohti (`fy4.json`: luvut 1–17, `fy1.json`: luvut 1–8, `fy2.json`: luvut 1–8, `fy3.json`: luvut 1–16). Kurssin sivut lukevat sitä (FY4 avoinna opiskelijoille, B 1243).

- `id`: `<luku>-t<n>`, pysyvä. `t<n>` on luvun itsearvioinnin väite `tavoite-<n>` (`itsearvio/fi.json`; jos luvulta puuttuu oma, `inquiry.json`:n `learn`-rivi); väitteiden tekstiä ei kopioida tänne.
- `main`: tehtävät, jotka mittaavat juuri tätä tavoitetta. `secondary`: tavoite tarvitaan, mutta tehtävän pääasia on muu. Luokittele tehtävän fysikaalisen sisällön mukaan.
- `theory`: kohta, johon "Lue teoria" vie: `###`-otsikko sanasta sanaan, `{"para": "kappaleen alku"}` tai `null` (koko Teoria-vaihe). Molemmat annetaan suomenkielisestä `lesson.md`:stä; käännöksestä kohta löytyy paikan mukaan.
- `sim`: `inquiry.json`:n kohtien tunnisteet; linkki vie ensimmäiseen. Tyhjä, jos omaa ei ole.
- `example`: se Esimerkit-vaiheen laatikko (`inquiry.json`:n tunniste: `example`, `virhe`, `siirto` …), joka opettaa juuri tätä tavoitetta, tai `null`, jos mikään ei opeta.

Kun luvun tehtäviä lisätään tai poistetaan, päivitä kartta. `python scripts/tavoitteet.py` tarkistaa sen ja varoittaa tavoitteista, joilla on alle neljä päätehtävää.
