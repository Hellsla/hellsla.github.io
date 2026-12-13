# Luokkahuonetyökalut PR 3 (työjono 79.3): onnenpyörä, ryhmäjako, joukkueiden pisteet

Toimeksianto: `BRIEF.md` kohta 4 D, E ja G. Haara `claude/79-3-ahjo-onnenpyora-ryhmajako-pisteet`, PR:n base on PR 1:n haara
(koordinaattori vaihtaa mainiin). Tiedostot ovat vain `tyokalut/luokka/`, `scripts/test_luokka_ryhmat.py` ja tämä kansio.

## Päätökset

1. **Onnenpyörä (D) on Luokkahuonetyökalujen oma, itsenäinen sivu, ja se jakaa kolmen luokkatyökalun kanssa vain satunnaisuuskoodin.**
   ANALYYSI §6 pyysi ensin selvittämään, riittääkö linkki Ruukkitauluun. Ruukkitaulun pyörä (`luokkanaytto.html`) on nimiä,
   kysymyksiä, ✓/✗-pisteitä ja ääniä varten ja sitä suojaa `test_onnenpyora.py` yhdessä juurikopion kanssa. Luokkahuonetyökalujen pyörä tekee
   toisen työn: ryhmänumerot, tehtävät ja käsitteet **ilman nimiä**, rauhallinen noin kolmen sekunnin kierros, animaation
   ohitus ja suuri näyttö. Sen ei tarvitse tehdä sitä, minkä Ruukkitaulu jo tekee, joten Luokkahuonetyökalujen pyörä ei toista nimitilaa,
   pisteitä eikä ääniä; sivulla on yksi linkki Ruukkitauluun ("Nimillä ja pisteillä").
2. **Jaettu koodi on `luokka-random.js` (satunnaisuus, sekoitus, tasajako, pyörän pysähdyskulma) ja `luokka-ryhmat.js`
   (suuri näyttö, ääneen kuulutus).** Ne jaetaan pyörän, ryhmäjaon ja pisteiden kesken, ei kopioida. Ruukkitaulun
   pyörälogiikkaa ei erotettu jaettavaksi: se olisi muuttanut `luokkanaytto.html`:ää ja sen juurikopiota, jotka tämä PR jättää
   koskematta (`git diff` ei näytä niitä). Ruukkitaulun pyörä ja Luokkahuonetyökalujen pyörä voidaan yhdistää myöhemmin yhdessä jaetussa
   PR:ssä, jos opettaja sitä haluaa.
3. **Ei tallennusta.** Ei `localStorage`a, evästettä eikä IndexedDB:tä; nimet (Ryhmäjaon oma lista, joukkueiden nimet) ovat
   vain sivun muistissa. Pyörän vaihtoehtolistojen tallennus Tallenna-painikkeella kuuluu PR 9:ään (SUUNNITELMA).
4. **Ryhmäjako:** oletuksena numerot 1–N (tilapäiset tunnisteet); "Oma lista" on vaihtoehto, jos opettaja haluaa nimet.
   Ryhmät ovat tasakokoisia (koot eroavat enintään yhdellä, isommat ensin: 10 henkeä, koko 4 → 4, 3, 3).
5. **Joukkueet:** 2–8 joukkuetta, nimet ja kahdeksan väriä; joukkue erotetaan symbolilla, nimellä ja kirjoitetulla sijalla
   ("Sija 1"), ei pelkällä värillä. Kumoa perutaan pisteen muutoksen, nollauksen sekä joukkueen lisäyksen ja poiston
   (toistuvasti). Koko näytön tulostaulussa ovat + ja −, askel ja Kumoa.
6. **Koko näyttö:** jokaisessa työkalussa "Suuri näyttö" tai "Koko näyttö": kiinteä taso palkin ja alatunnisteen päällä,
   asetukset piiloon, Sulje-painike ja Escape; selaimen koko näyttöä pyydetään lisäksi, jos se on.
7. **Etusivun kortit:** viisi korttia mahtuu 1920 × 1080 -näytölle (5 saraketta ≥ 88 rem; Ruukkitaulun kuvaus lyhennetty:
   "Taulut, ajastin, kello, laskin"; PR 1:n testi pysyy vihreänä).

## Satunnaisuus ja testit

`luokka-random.js` käyttää `crypto.getRandomValues`ia; vain testi voi kiinnittää siemenen (`LuokkahuonetyökalutRandom.use(seed)`,
mulberry32). `scripts/test_luokka_ryhmat.py` vertaa sekoitusta, jakoa ja pyörän arvontaa riippumattomaan Python-porttiin,
tarkistaa tasajaon (kaikki parit 1–60), arvonnan tasaisuuden (6 000 arvontaa), pysähdyskulman (ei koskaan reunalla),
kumoamisen, ettei mitään tallenneta, ettei pyyntöjä lähde, kontrastit, 44 px:n kohteet, tekstikoon, 360/768/1440/1920/3840 px,
näppäimistön, `prefers-reduced-motion`in ja fi/en-sivut. Ajo: `PW_CHROMIUM=… python scripts/test_luokka_ryhmat.py`
(`LUOKKA_SHOTS=<kansio>` tallentaa kuvat). CI-rivi on 79.1b:n (jaettu) tehtävä, kuten `test_luokkatyokalut.py`:nkin.

## Kuvat (`kuvat/pr3-*.webp`, kukin ≤ 150 kt, keksittyjä lukuja ja joukkueita, ei oikeita nimiä)

`pr3-onnenpyora-fi-1440` (tulos 4, arvotut 1 ja 4), `pr3-onnenpyora-fi-360` (oma lista), `pr3-onnenpyora-en-iso-1920` (suuri näyttö),
`pr3-ryhmajako-fi-1440`, `pr3-ryhmajako-fi-360`, `pr3-ryhmajako-en-iso-4k` (suuri näyttö, 4K pienennettynä),
`pr3-joukkueet-fi-1440`, `pr3-joukkueet-fi-360`, `pr3-joukkueet-fi-iso-1920` (tulostaulu, 6 joukkuetta).

## Avoinna (koordinaattorille / opettajalle)

- Uudet käyttöliittymätekstit (työkalujen painikkeet ja yksi linkki Ruukkitauluun) tarvitsevat opettajan hyväksynnän
  (`CLAUDE.md` General UI line); teksteissä on vain painikkeiden nimet ja tilailmoitukset.
- Etusivun kortin kuvauksia lyhennettiin, jotta PR 1:n "mahtuu yhdelle projektorinäytölle" -testi pysyy; viiden ja useamman
  kortin asettelu on tarkistettava uudelleen jokaisessa seuraavassa PR:ssä.

## Päivitys 2026-12-13: nimeäminen ja yhdistäminen mainiin

PR 1b (#1354, B 400) nimesi työkalusarjan Luokkahuonetyökaluiksi (`tyokalut/luokka/`, ei Ahjo-nimeä). Tämä haara yhdistettiin mainiin: tiedostot ovat
`luokka-random.js`, `luokka-ryhmat.js`, `luokka-ryhmat.css`, `onnenpyora`, `ryhmajako`, `ryhmajako-poydat`, `joukkueet` (fi + en), globaalit `LuokkaUI`,
`LuokkaRandom`, `LuokkaWheel`, `LuokkaGroups`, `LuokkaTables`, `LuokkaTeams`; testi `scripts/test_luokka_ryhmat.py`. Yhteiseen palkkiin ja etusivuun tehtiin
kaksi pientä sovitusta, koska kahdeksan työkalua ei mahtunut main:n 1080p-testeihin: palkin linkit tiiviimmiksi (`luokka.css`, ≥ 56 rem) ja kolmen kortin
sekä Ruukkitaulun kortin kuvaus lyhyemmäksi (`luokka.js`). Pyörän koko lasketaan palkin korkeudesta (`--bar-h`), koska palkki voi olla usean rivin korkuinen.
