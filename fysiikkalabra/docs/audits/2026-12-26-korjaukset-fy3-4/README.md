# FY3 ja FY4: tarkistusraportin korjaukset (työjono 117.3)

Raportti: `docs/audits/2026-12-26-tarkistus/FY3-4.md` (pull request #2155). Tekstit kolmella kielellä: `tekstit.md`.
Kuvaparit (vasen NYT, oikea UUSI; leveydet 1280 ja 390 px, deviceScaleFactor 2): `kuvat/`.

## Kuvatiedostot, joita muutettiin pikseleinä (opettajan uudelleen piirtämät kuvat)

- `assets/pics/fy3/fy3-11-piston-work.webp`: Δs-mitta päättyy männän sisäpintaan.
- `assets/pics/fy3/fy3-6-water-sand.webp`: jakoviiva 16 yksikköä vasemmalle.
- `assets/pics/fy3/fy3-9-micro-boyle.webp`: tähti selitteen "osuma" viereen.
- `assets/pics/fy4/fy4-15-ilmalierio.webp`: kaksi ilmahiukkasta pois tekstin m = ρAvt alta.
- `assets/pics/fy4/fy4-2-strobe.webp`: jakoviiva ylemmäs.
- `assets/pics/fy4/fy4-6-kalteva-ydin.webp`: tuki laudan yläpään alle.
- `assets/pics/fy4/fy4-7-ramppi.webp`: vasen nopeusnuoli katkoviivan yläpuolelle.

## Jätetty tekemättä

- **fy4-14 siirto, ilmanvastus** (raportin ehdotus kokeiltu ja peruttu): `työntö @oikea` piirtää nuolen
  katkoviivakomponentin G_x päälle, jolloin ne näyttävät yhdeltä kaksikärkiseltä nuolelta. Raportti merkitsi tämän
  asettelun epävarmaksi. Voima lähtee siis yhä takapinnasta; korjaus vaatisi muutoksen `scripts/fbdspec.py`:hyn.
- Epävarmoiksi merkityt havainnot (3A kohdat 3 ja 6, 3D F9, F10 ja K1, 4B kohdat 3 ja 4, 4C kohta 6).
- Yhteisiin tiedostoihin (`scripts/fbdspec.py`) kuuluvat: 4A kohta 2 (fy4-4, tarkistuskysymyksen kiihtyvyysnuoli) ja
  4B kohta 5 (fy4-5, T_1y ja T_2y).
- fy4-10 vuorovaikutus pysyy ennallaan (opettajan päätös koordinaattorin ilmoituksen mukaan, B 1111). Englannin tunnukset (5-3) on tehty, ks. alla.
- fy3-15 sankey (K5): raportin mukaan erillistä korjausta ei tarvita.
- fy3-16 (K3, T_ulko-laatta): renderöidyssä kuvassa ei näy vikaa.
- fy3-13-L2-09: valinnaista lisäystä ("mahdollisimman kauas toisistaan") ei tehty.

## Englannin tunnukset F_d ja F_b (työjono 117.8, hyväksyntä B 1100)

Erillinen commit. FY4:n englanninkielisillä sivuilla ilmanvastus (ja nesteen vastus) on F_d ja noste F_b: tekstit,
tehtävät, ratkaisut, vihjeet, koontilaput, kalvot, rutiinit, Sovella, kuvien nimet ja vaihtotekstit (`figures.json`).
Voimakuvioiden määrittelyt (`F_v 2100 ylös`) pysyvät ennallaan; sivu näyttää ne `figures.json`:n avaimen mukaan.
Simulaatioiden kolme tekstiä (`lang/en.json`) on muutettu koordinaattorin pyynnöstä omassa commitissaan
(haaran claude/en-tunnukset valmis korjaustiedosto, pull request #2164).

## fy3-4 exp-1 (B 1103)

Tulostetun vastauksen yksikkö vastaa nyt kysymystä ja kentän yksikköä kPa: "Paine kasvaa 9,8 kPa jokaista metriä kohti" (fi, en, fi-easy). Ratkaisun välivaiheiden Δp/Δh on edelleen kPa/m.

## fy3-3 L2-08: hyväksymisraja 7 %, ei 8 %

Tarkistusraportti ehdotti 8 %. Tieteellinen katselmointi hylkäsi sen: 8 % hyväksyy 97,6 °C:n, jonka saa olettamalla paineen olevan verrannollinen celsiuslämpötilaan (tarkastus 2026-12-23, kohta B3). Raja on 7 % (noin 85–97 °C).

## Englannin ilmanvastus kuvassa ja simulaatiossa (B 1100)

- `assets/pics/fy4/rutiini-kelluminen.en.webp`: nuolen nimi F_buoyancy → F_b (koordinaattori hyväksyi, B 1119).
- fy4-14:n simulaation voimakuvio: koodiin kirjoitettu F_v on nyt kielitiedoston merkkijono `sims.fy4-14.F_vastus` (en F_d, fi ja selkeä suomi F_v). Suomenkielinen piirros ei muutu.
