# Tavoitekartta (työjono 115)

Yksi JSON-tiedosto kurssia kohti (`fy4.json`: luvut 1–3). Mikään sivu ei vielä lue sitä.

- `id`: `<luku>-t<n>`, pysyvä. `t<n>` on luvun itsearvioinnin väite `tavoite-<n>` (`itsearvio/fi.json`); väitteiden tekstiä ei kopioida tänne.
- `main`: tehtävät, jotka mittaavat juuri tätä tavoitetta. `secondary`: tavoite tarvitaan, mutta tehtävän pääasia on muu. Luokittele tehtävän fysikaalisen sisällön mukaan.
- `theory`: luvun `lesson.md`:n `###`-otsikko sanasta sanaan tai `null` (koko Teoria-vaihe). `sim`: `inquiry.json`:n kohtien tunnisteet, tyhjä jos omaa ei ole. `example`: `"example"`.

Kun luvun tehtäviä lisätään tai poistetaan, päivitä kartta. `python scripts/tavoitteet.py` tarkistaa sen ja varoittaa tavoitteista, joilla on alle neljä päätehtävää.
