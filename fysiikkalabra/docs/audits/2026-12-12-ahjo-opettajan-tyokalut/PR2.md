# Ahjo PR 2: ajastin, sekuntikello, oppitunnin rytmitys (työjono 79.2)

BRIEF.md kohta 3 A–C. Tiedostot vain `tyokalut/ahjo/` + testi `scripts/test_ahjo_tyokalut.py` + tämä muistio + kuvat + jonorivi. Ei jaettuja tiedostoja.

## Mitä tehtiin
| Sivu (fi / en) | Sisältö |
|---|---|
| `ajastin.html` / `en/ajastin.html` | Valmiit 1, 2, 5, 10, 15, 20, 30, 45 min; vapaa aika (min + s); Käynnistä / Pysäytä / Jatka / Nollaa; rengas kuluu (`stroke-dashoffset`) ja numero; +1 / +5 min kesken ajastuksen (myös lopun jälkeen); valinnainen äänimerkki (Web Audio, luodaan vasta napsautuksesta, 3 piippausta lopussa); koko näyttö (selaimen oma, varana kiinteä taso); Välilyönti ja F. Loppu sanotaan sanoin ("Aika loppui", `role="status"`). |
| `sekuntikello.html` / `en/…` | Käynnistä/Pysäytä, väliaika, nollaus, taulukko (uusin ylhäällä), CSV-vienti (`Blob`, `n,type,interval_s,total_s`, piste desimaalierottimena), Koenäkymä (iso numero, iso väliaikanappi, määrä / keskiarvo / pienin–suurin, muistutus reaktioajasta); L = väliaika. |
| `rytmitys.html` / `en/…` | Vaiheet (nimi + minuutit, lisää / poista / ylös / alas, oletus Aloitus 5 · Teoria 15 · Parikeskustelu 5 · Harjoittelu 25 · Kokeellinen työ 20 · Yhteenveto 5); ajossa aktiivinen vaihe, vaiheen jäljellä oleva aika, seuraava vaihe, oppitunnista jäljellä ja päättymiskellonaika, vaihepalkki ja lista (tila sanoin: Valmis / Nyt / Seuraavaksi), edellinen/seuraava vaihe, tauko, valinnainen äänimerkki vaiheen vaihtuessa; pohjat. |
| `aika.js`, `aika.css` | Yksi skripti ja yksi tyylitiedosto kolmelle sivulle; `ahjo.js` `TOOLS`: kolme riviä `soon` → `now`; etusivun tiivistys (5 korttia mahtuu 1920 × 1080). |

**Todellinen aika.** Ajastin tallentaa päättymisaikansa (`Date.now()`), sekuntikello ja rytmitys aloitusaikansa; joka tikki, `visibilitychange`, `focus` ja `pageshow` vain laskevat näytön kellosta. Taustavälilehden throttlaus ei siis siirrä aikaa. Testi hyppää kelloa 2 min / 90 s / 80 min ilman tikkejä ja tarkistaa näytön.

**Tallennus.** Ainoa avain `ahjo:v1:rytmitys` (`ALLOWED`-lista, kaikki muut avaimet heittävät), kirjoitus vain Tallenna-painikkeesta (ja Poista / Poista kaikki). Tallennettu lista tarkistetaan lukiessa (versio, kentät, tyypit, koot: ≤ 20 pohjaa, ≤ 20 vaihetta, nimi ≤ 40 merkkiä, 1–180 min) ja nimet näytetään tekstinä. Estetty tallennus ei kaada sivua; tallennus kertoo sanoin. Ei muuta tallennusta; ajastimen ja sekuntikellon tila ei tallennu.

## Tietosuojatekstiehdotus (ei muutosta sivuun; opettajan hyväksyttävä, koordinaattori vie `content/{fi,en,fi-easy}/tietosuoja.md`:hen)
SUUNNITELMA.md:n ehdotus sellaisenaan, tarkennettuna PR 2:n tilanteeseen (vain rytmityspohjat):

> ## Opettajan työkalut (Ahjo ja Ruukkitaulu)
> Opettajan työkalut toimivat kokonaan selaimessa. Ne eivät vaadi kirjautumista, eivät lähetä mitään palvelimelle eivätkä käytä analytiikkaa. Valintasi (esimerkiksi oppitunnin vaiheiden pohjat) tallentuvat vain tämän laitteen selaimeen ja vain, kun painat Tallenna. Tilapäisiä luokkatietoja, kuten ryhmäjakoa tai nimiä, ei tallenneta oletuksena. Ajastin ja sekuntikello eivät tallenna mitään. Voit poistaa tallennetut pohjat Poista kaikki pohjat -painikkeella tai poistamalla selaimen sivustotiedot.

> en: *The teacher tools run entirely in the browser. They need no login, send nothing to a server and use no analytics. Your choices (for example templates of lesson phases) are saved only in this device's browser and only when you press Save. Temporary class data, such as a group split or names, is not saved by default. The timer and the stopwatch save nothing. You can delete saved templates with the Delete all templates button or by clearing the browser's site data.*

Äänitasomittari (mikrofoni) ja kysymyssarjat lisätään osioon omissa PR:issään.

## Tarkistukset
`python scripts/test_ahjo_tyokalut.py` (laajennettu; ei rakennettua sivustoa): PR 1:n kaikki + PR 2: ajastus Playwrightin `page.clock`-väärennetyllä kellolla (ei odotusta), taustahyppy, CSV:n sisältö, pohjien tallennus / avaus / poisto / vioittunut tallennus / estetty tallennus, äänimerkki (AudioContext-stub: ei ääntä ennen napsautusta, 3 piippausta lopussa vain valittuna), ei muita pyyntöjä kuin `file:`/`data:`/`blob:`, ei konsolivirheitä, ei evästeitä / sessionStorage / IndexedDB, 360 / 1920 / 3840 px (ei sivuttaisvieritystä, kohteet ≥ 44 px, ajastin ja sekuntikello mahtuvat 1920 × 1080), reduced motion, noscript, kontrastit (syötteen reunus 3:1, virheteksti 4.5:1).

Kuvat `kuvat/pr2-*.png` (≤ 150 kt).

## Ehdotuksia koordinaattorille (ei tässä PR:ssä)
- 79.1b: `ci_scope.py`-rivi ja testin lisäys CI:hin kuten SUUNNITELMA.md sanoo; `test_ahjo_tyokalut.py` kestää nyt ~1 min, joten oma askel.
- Ajastimen kehäajastin-kortti (Ruukkitaulu) jätetty koskematta; Ahjon `kehaajastin`-rivi pysyy palkissa kunnes PR 5.
- Äänimerkki: piippaus on 880 Hz, 3 × 0,28 s; opettaja voi pyytää muuta.
