# Etusivun iso laatta puhelimessa: kaksi saraketta (2026-12-23)

Vaihtoehdon B jäljelle jäänyt osa (ehdotus `docs/audits/2026-12-23-etusivu-mobiili/`), valikon muutoksen (#1968) päälle.
Vain `templates/site.css` ja `scripts/test_jatka.py`; ei tekstimuutoksia, ei muutoksia `jatka.js`:ään.

- 360–599 px: iso laatta (Aloita tai "Olet tässä") kahdessa sarakkeessa: teksti ja vaihepalkki vasemmalla, Jatka ja
  sen alla Tyhjennä oikealla. Luvun nimi on 17 px (ennen 20 px), jotta pisinkin sana (Kokonaisheijastuminen) mahtuu
  tekstisarakkeeseen eikä mikään sana katkea keskeltä selaimessa, joka ei tavuta suomea (Chrome).
- Alle 600 px: otsikon ja ingressin välit pienemmät, laatan vähimmäiskorkeus pois.
- Alle 360 px (esim. 320 px): laatta pysyy riveinä kuten ennen (sarake olisi liian kapea), vain ilman vähimmäiskorkeutta.
- 600 px ja leveämmät: ei muutosta (1280 px:n kuva on kuvapisteelleen sama).

## Mitat (360 × 740 px, suomi)

| | Iso laatta | FY1-laatta alkaa |
|---|---|---|
| Ennen (#1968:n jälkeen), aloittanut lukija | 193 px | 520 px |
| Jälkeen, aloittanut lukija | 124 px | 437 px |
| Ennen, uusi kävijä | 189 px | 516 px |
| Jälkeen, uusi kävijä | 116 px | 429 px |

Pisin luvun nimi ("Oma kokeellinen tutkimus: suunnittelu, toteutus ja raportointi"): laatta 144 px (fi, fi-easy) ja
197 px (en, jossa "You are here: FY1 · Chapter 8" ja nimi rivittyvät enemmän); molemmat pienempiä kuin ennen (204 px).

## Kuvat

Ennen ja jälkeen, aloittanut lukija ja uusi kävijä:

![ennen ja jälkeen 360](ennen-jalkeen-360.png)

Pisin luvun nimi ja pisin sana 360 px:ssä (fi, fi, en, fi-easy):

![pitkä nimi 360](pitka-nimi-360.png)

320 px (fi, en, fi-easy, uusi kävijä): laatta riveinä.

![pitkä nimi 320](pitka-nimi-320.png)

## Tarkistukset

`test_jatka.py` (uusi osa: fi, en, fi-easy × 320, 360, 390 px × uusi ja aloittanut: teksti ja painikkeet laatan sisällä,
painikkeet vähintään 44 px, ei vaakavieritystä, sarakkeet 360 px:stä alkaen; lisäksi yhdenkään luvun nimen sana ei ole
tekstisaraketta leveämpi 360 px:ssä), `test_home.py`, `test_axe.py`, `test_haku_ui.py`: läpi paikallisesti. Täyttä CI:tä ei ole ajettu.

Huomio #1968:sta, ei tästä muutoksesta: 320 px:ssä suomenkielinen yläpalkki menee kahdelle riville, koska suurennuslasi
on nyt yläpalkissa (en ja fi-easy pysyvät yhdellä rivillä, koska niissä näkyy vain logomerkki).
