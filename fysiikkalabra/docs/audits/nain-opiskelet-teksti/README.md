# Näin opiskelet: hyväksytty lyhennys toteutettu (2026-12-02, työjono 35, PR 2)

Opettajan palaute (koordinaattorin chat 2.12.): sivulla on liikaa tekstiä. Rakenne (kortit, välit, puhelimella suljetut ryhmät)
tuli PR 1:ssä (#1035, yhdistetty). Tämä PR toteuttaa luonnoksen `docs/audits/2026-12-02-nain-opiskelet-lyhennys-luonnos.md`
(versio 2, commit 600f759b, sha256 alku e5d05bcdddf8) **vain B-hyväksytyiltä riveiltä**:
`Koottu hyväksyntä B 2026-12-02 138–180, docs/hyvaksynnat.md` (opettaja: "hyväksyn #1036" hyväksyy kaikki rivit; kirjaus mainissa).

## Mitä muuttui

- `lang/fi.json` `guide`: jokainen rivi 138–180 merkki merkiltä hyväksytyn uusi-sarakkeen mukaan (apply-skripti tarkisti, että vanha
  teksti oli jokaisella rivillä sellainen kuin taulukossa). Poistettu: ydinpolku-huomautus (`core_text`), palauteosion ingressi
  (`feedback_lead`), kolme vinkkiä (Selitä ja perustele, Tarkista fysiikan keinoin, Tee ratkaisusi näkyväksi) ja kaksi palautteen
  toimirivia (Selvitä, missä onnistuit; Seuraa osaamisesi kehittymistä).
- `lang/en.json`, `lang/fi-easy.json`: samat poistot ja lyhennykset hyväksytystä suomesta, pysyvä hyväksyntä A1
  (ei mitään, mitä suomessa ei ole; fi-easyssa lyhyet virkkeet säilyvät).
- `scripts/build.py`: `STUDY_TIPS` viidelle jäljelle jääneelle vinkille, ei `core_text`- eikä `feedback_lead`-kappaletta;
  `templates/site.css`: palauteosion otsikon ja sarakkeiden väli (ingressi poistui), `.path-core` pois.
  `scripts/test_home.py`: viisi vinkkiä + neljä apua + viisi tekoälyriviä = 14.
- Ei muutoksia otsikoihin, vaiheiden nimiin tai painikkeeseen.

## Sivun pituus (px, koko sivu) ja sanat

| kieli | leveys | ennen (PR 1:n jälkeen) | jälkeen |
|---|---|---|---|
| fi | 390 px | 4 864 | 3 673 |
| en | 390 px | 4 991 | 3 770 |
| fi-easy | 390 px | 4 790 | 3 648 |
| fi | 1 280 px | 3 657 | 2 917 |
| en | 1 280 px | 3 679 | 3 069 |

Alkuperäiseen (ennen PR 1:tä) verrattuna fi 390 px: 6 171 → 3 673 px. Suomenkielinen `guide`-teksti: 684 → 430 sanaa (−37 %).
Luonnoksen arvio (3 760 px) osui lähelle (mitattu fi 3 673 px).

## Kuvat

`ennen/` = PR 1:n jälkeinen sivu (PR 1:n `jalkeen`-kuvat), `jalkeen/` = tämä PR: `fi-390px.png`, `fi-1280px.png`, `en-390px.png`,
`en-1280px.png`, `fi-easy-390px.png` (koko sivu). Sisältö (tekstit) on jo hyväksytty B 138–180; kuvat ovat tiedoksi opettajalle.
