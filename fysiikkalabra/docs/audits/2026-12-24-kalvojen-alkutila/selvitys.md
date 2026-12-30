# 106.2: simulaatiodian alkutila (selvitys ja ehdotus, ei toteutettu)

## Voiko alkutilan antaa osoitteessa?
Voi. Yhdenkään oppitunnin `sim.js` ei tarvitse muuttua. Kalvon kehys ladataan osoitteella `…-sim.html?c1=6&c2=-2`, ja
`simu.js` asettaa säätimet ja laukaisee `input`- ja `change`-tapahtumat, kuten käyttäjä tekisi.

- Säätimillä ei ole tunnisteita (`id`), joten `cN` on säätimen järjestysnumero simulaatiossa (liukusäätimet, valikot ja
  valintaruudut, painikkeita ei lasketa). Valikon arvo on sama suomeksi ja englanniksi, joten yksi arvo käy molempiin.
- Säätimet syntyvät vasta p5:n käynnistyttyä, joten arvot asetetaan sen jälkeen.
- Järjestysnumero hajoaa, jos simulaation säätimiä lisätään tai niiden järjestys muuttuu. Toteutukseen kuuluu testi,
  joka lataa jokaisen annetun alkutilan ja tarkistaa, että arvo jäi voimaan.
- Kokeiltu: fy4-2 dia 9 ja fy6-4 dia 6 (kuva: vasemmalla nyt, oikealla ehdotus).

![kokeilu](kokeilu-fy4-2-fy6-4.png)

Kokeilukoodi (ei ole sivuilla):

```js
/* 106.2 kokeilu: ?c2=6&c3=-2 asettaa simulaation säätimet (säätimen järjestysnumero 1..., painikkeita ei lasketa) */
(function () {
  'use strict';
  var q = new URLSearchParams(location.search), tries = 0;
  if (!location.search) return;
  (function set() {
  var all = document.querySelectorAll('#sim-root input, #sim-root select');
  if (!all.length) { if (tries++ < 200) setTimeout(set, 50); return; }
  [].forEach.call(all, function (el, i) {
    var v = q.get('c' + (i + 1));
    if (v === null) return;
    if (el.type === 'checkbox') el.checked = v === '1'; else el.value = v;
    el.dispatchEvent(new Event('input', { bubbles: true }));
    el.dispatchEvent(new Event('change', { bubbles: true }));
  });
  })();
})();
```

## Ehdotus kaikille simulaatiodioille
- 316 diaa = 158 suomeksi ja 158 englanniksi (samat diat, simulaatiot ja luvut). Kävin läpi 158 suomenkielisen otsikon
  ja ohjeen; englanninkielisistä vertasin koneellisesti dian tunnuksen, simulaation ja luvut (ainoa ero on luvun
  39 387 kirjoitusasu).
- **59 diaa** (118 molemmilla kielillä) avautuu eri tilassa kuin otsikko tai ohje sanoo: `alkutilat.tsv`. Muille 99
  diasta en ehdota muutosta.
- Rajaus: ehdotin tilaa, kun otsikko tai ohje nimeää sen, mistä aloitetaan. En ehdottanut, kun muutos on kalvon varsinainen
  koe ja oletus kelpaa lähtötilaksi. Tämä on omaa harkintaani, joten opettaja voi poistaa tai lisätä rivejä.
- Kaikki 59 ehdotusta ladattiin suomeksi ja englanniksi: arvot jäivät voimaan, eikä sivuilla tullut virheitä. Ainoa
  poikkeus on odotettu: fy1-1:n valikko "Siirry kohteeseen" tyhjenee siirtymän jälkeen.
- Ennen toteutusta: fy5-4 dian 2 ja fy6-2 dian 9 ohjetekstissä mainitaan nykyinen alkuarvo, joten teksti pitää muuttaa samalla.
- Tarkistamatta: palauttaako simulaation oma Alusta-painike ehdotetun tilan vai simulaation oletuksen.
