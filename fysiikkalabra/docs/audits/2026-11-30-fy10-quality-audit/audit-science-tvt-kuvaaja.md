VERDICT: PASS
CONTENT-HASH: 999e1646e6ee0566

# Tiedeauditointi: tvt-kuvaaja (Mittauspisteiden kuvaaja)

Tiedostot: `content/fi/tvt/tvt-kuvaaja/{guide.json,guide.md}` ja SVG `good-bad`. Hash tarkistettu alussa ja lopussa (`guides.py hash`): 999e1646e6ee0566.

## Critical
Ei yhtään.

## Major
Ei yhtään.

## Minor
1. **Monitulkintainen sana "tasainen"** (Tavallisimmat virheet, rivi 136). Lainaus: "Kuvaaja näyttää sahalaidalta, vaikka riippuvuus on tasainen." Sanan "tasainen riippuvuus" voi lukea niin, että suure on vakio eli riippuvuutta ei ole. Korjaus: "vaikka riippuvuus on säännöllinen" tai "vaikka suureet riippuvat toisistaan säännönmukaisesti".
2. **Tasavälinen asteikko kuvataan ilman rajausta** (rivi 17). Lainaus: "Asteikon jaot ovat tasavälisiä: yhtä pitkä väli akselilla tarkoittaa aina yhtä suurta muutosta suureessa." Väite pätee lineaariseen asteikkoon, ja ohjelmassa on myös logaritminen asteikko. Tämä on C-tason yksinkertaistus, koska lukion käytössä asiayhteys on selvä. Halutessa lisätään sana "lineaarisen".

## Tarkistettu
- Akselien valinta on johdonmukainen niiden tutkimusten kanssa, joihin ohje viittaa: heilurissa $T^2$ ja $l$, jousivakiossa $F$ ja $x$ (tarkistettu `fy10-jousivakio`-tutkimuksesta). Väärin päin valituilla akseleilla kulmakerroin on käänteisluku, mikä on oikein. Laskettu yksikkö $T^2\ (\text{s}^2)$ on oikein. Neuvo, että nollakohta näytetään origotarkastelua varten mutta litistävää nollasta alkavaa akselia vältetään, on oikein.
- Murtoviivasta sanotaan oikein ja suojakaiteiden mukaisesti, ettei se ole malli. Tiheän anturiaikasarjan näyttäminen viivana on perusteltu poikkeus. Epävarmuusjana ulottuu arvosta $y - \Delta y$ arvoon $y + \Delta y$, mikä on oikein.
- `good-bad`-kuvan data luettiin pikseleistä omalla skriptillä. Paneelien arvot ovat samat pikselipyöristyksen tarkkuudella (esim. $l = 0{,}20\,\text{m}$: 0,84 / 0,86 s²). Kaikki pisteet ovat $\pm 0{,}15\,\text{s}^2$:n janojen sisällä mallista $4\pi^2 l/g$. Sovitus antaa kulmakertoimeksi $3{,}98\,\text{s}^2/\text{m}$, vakiotermiksi $0{,}03\,\text{s}^2$ ja $g \approx 9{,}9\,\text{m/s}^2$, mikä on uskottavaa. Aineisto on merkitty keksityksi ("esimerkkiaineisto"). Ylemmän paneelin asteikko 0–20 vastaa tekstin kuvausta litistyneistä pisteistä.
- Lämpötilaesimerkki ($60$–$80\,{}^\circ\text{C}$) on oikein, eikä ohjeessa ole fysiikan väitteitä, jotka olisivat ristiriidassa suojakaiteiden kanssa.

## Scores
| Ulottuvuus | Pisteet | Peruste |
|---|---|---|
| 1 Fysiikka ja matematiikka | 5 | Kaikki väitteet ja kuvan luvut ovat oikein. |
| 6 Kokeellinen päättely (fysiikan malli ja epävarmuus) | 5 | Ohje erottaa pisteet, mallin ja epävarmuusjanat, ja esimerkkidata on merkitty keksityksi. |
