# fy5-9: sanamuotoehdotukset (tiedekatselmointi en ja fi-easy, 2026-12-23)

Kumpikaan löydös ei tule voimanuolimuutoksesta. Mitään näistä ei ole vielä tehty; ne odottavat hyväksyntää.

## 1. Energialause: ehto "vaakasuora alusta" (lesson.md, "Värähtelyn energia")

| Kieli | NYT | UUSI |
|---|---|---|
| fi (rivi 136) | Jousen ja kappaleen energia on liike-energian ja jousen potentiaalienergian summa. | Vaakasuoralla alustalla olevan jousen ja kappaleen energia on liike-energian ja jousen potentiaalienergian summa. |
| en (rivi 136) | The energy of a mass on a spring is the sum of the kinetic energy and the elastic potential energy of the spring. | The energy of a mass on a spring on a horizontal surface is the sum of the kinetic energy and the elastic potential energy of the spring. |
| fi-easy (rivi 146) | Jousen ja kappaleen energia on liike-energian ja jousen potentiaalienergian summa. | Vaakasuoralla alustalla olevan jousen ja kappaleen energia on liike-energian ja jousen potentiaalienergian summa. |

## 2. Tehtävä tarkistus-3 (inquiry.json, rivi 649, `prompt`)

| Kieli | NYT | UUSI |
|---|---|---|
| fi, fi-easy | Jousen päässä oleva kappale värähtelee kitkattomasti. | Jousen päässä oleva kappale värähtelee kitkattomasti vaakasuoralla alustalla. |
| en | A body at the end of a spring oscillates without friction. | A body at the end of a spring oscillates without friction on a horizontal surface. |

## 3. Simulaation ohje (inquiry.json, `howto`): heilurin nuolet katkaistaan 90 px:iin (sim.js)

Nykyinen lause jää paikalleen (fi: "Heilurilla nuolet on piirretty samassa mittakaavassa kaikilla asetuksilla, joten pienessä heilahduksessa ne ovat lyhyitä."), ja sen perään lisätään:

| Kieli | UUSI lause |
|---|---|
| fi | Hyvin pitkät nuolet on lyhennetty: suurissa heilahduksissa nuolen pituus ei enää kasva, vaikka nopeus tai kiihtyvyys kasvaa. |
| fi-easy | Hyvin pitkät nuolet on lyhennetty. Suurissa heilahduksissa nuolen pituus ei enää kasva, vaikka nopeus tai kiihtyvyys kasvaa. |
| en | Very long arrows are shortened: in large swings an arrow stops growing even though the speed or acceleration increases. |
