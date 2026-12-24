# Työjonon 107: kalvojen lukutila, pienet kuvat (luonnos, ei toteutettu)

Mitattu 24.12.2026 yhteisjuna-11:n päästä: kaikki 256 kalvosarjaa (fi ja en), 3530 kuvaa 3418 dialla (vastausvaihtojen pikkukuvat ja simulaatiot pois).
"Pienin teksti" on kuvan pienimmän nimiön koko näytöllä.

| Lukutila 1280 px | nyt | luonnos |
|---|---|---|
| kuvan leveys, mediaani | 283 px | 507 px |
| kuva alle 150 px leveä | 342 | 0 |
| kuva alle 250 px leveä | 1320 | 10 |
| pienin teksti alle 14 px (kuvia) | 121 | 0 |
| pienin teksti alle 10 px (kuvia) | 33 | 0 |

Puhelin 390 px: nyt kunnossa (kuvan leveys noin 288 px; alle 12 px:n teksti 2 kuvassa, alle 14 px:n 26 kuvassa). Luonnos ei koske sitä.

Syy: lukutilassa dialla ei ole kiinteää korkeutta, joten kuvapalsta saa korkeudekseen tekstipalstan korkeuden ja kuva kutistuu siihen.

Luonnoksessa 215 kuvaa pienenee (mediaani 0,8-kertaiseksi, pienin 0,53), koska leveys rajataan 26em:iin ja korkeus 380 px:iin; niissäkin pienin teksti on vähintään 17 px.
Esitystila ei muutu: kaikki säännöt ovat `.kv-read`-rajattuja.

Kuvat: `nyt-uusi-1.png`, `nyt-uusi-2.png`. Erikseen havaittu, ei tähän kuuluva: fy7-2 dian 13 sana "ilmaisin" leikkautuu alareunasta jo nyt.

## Luonnos-CSS (assets/shared/oppituntikalvot/oppitunti.css)

```css
@media screen and (min-width:760px){
 .kv-read .slide .kbox .stack>.fig{flex:none;height:auto;min-height:0}
 .kv-read .slide .kbox .stack>.fig>.sfig{flex:none;width:100%;height:auto;max-width:26em;max-height:380px;overflow:hidden;margin:0 auto}
 .kv-read .slide.k-title .fig{container-type:normal;height:auto}
 .kv-read .slide.k-title .fig>.sfig{width:100%;height:auto;max-width:none;max-height:380px}
 .kv-read .slide .kbox .cols.wide>.stack.side>.fig>.sfig{max-height:none}
}
```
