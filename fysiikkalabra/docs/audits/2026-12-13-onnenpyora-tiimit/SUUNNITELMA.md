# 76.10 Onnenpyörä: tiimit, kierrokset ja tiimikohtaiset pisteet (vaihe 1: suunnitelma ja mockupit; vaihe 2 toteutettu opettajan hyväksynnän jälkeen, kuvat `toteutus-*`)

Opettajan toive 13.12.: "jos on ihmiset ja kysymykset tai tiimit ja kysymykset, haluan määrittää kierrosten lukumäärän ja että pyörä pitää pisteitä tiimeittäin." Koskee Ruukkitaulun onnenpyörää (`tyokalut/luokkanaytto.html`), ei #1345:n Luokkahuonetyökalut-pyörää.

## Mitä tehdään
1. **Uusi tila "Tiimit + kysymys"** (viides välilehti; symboli ◎?, title/aria-label "Tiimit + kysymys"). Ihmiset + kysymykset on jo tila "Nimi + kysymys" (Aa?), joka saa saman kierrosmäärän ja tulostaulun nimien mukaan.
2. **Asetukset tiimitilassa:** tiimien määrä 2–8 (oletus 4), tiimin nimi (oletus "Tiimi 1…") ja väri (kiinteä paletti, väri ei ole ainoa tunniste: nimi näkyy aina), kierrosten määrä 1–50 (oletus 10), vuorojärjestys **Kiertävä** (oletus) tai **Satunnainen**. Kysymyslista kuten nyt (myös kaavat, 76.8).
3. **Kierros** = jokainen tiimi vastaa kerran. Yhteensä kierrokset × tiimit kysymystä; jos lista loppuu, kysymykset kierrätetään uudestaan (sama kysymys ei tule kahdesti peräkkäin, kun vaihtoehtoja on enemmän kuin yksi).
4. **Pelinäkymä:** pyörä arpoo kysymyksen (kuten Kysymykset-tilassa); chip "Vuorossa: <tiimi>" tiimin värillä; "Kierros n/N". Satunnaisessa järjestyksessä jokaisen kierroksen sisällä tiimit arvotaan sekaisin (kukaan ei vastaa kahdesti ennen kuin kaikki ovat vastanneet kierroksella).
5. **✓/✗ (76.4:n painikkeet)** kirjaa pisteen vuorossa olevalle tiimille: ✓ +1, ✗ 0 (ei miinuspisteitä). Merkinnän voi perua tai vaihtaa kuten nyt. Merkinnän jälkeen vuoro siirtyy seuraavalle (tai arvotaan, kun uusi kierros alkaa) ja seuraava ✓/✗ odottaa seuraavaa arvontaa.
6. **Tulostaulu** tiimeittäin (nimi, väripalkki, pisteet; vuorossa oleva korostettuna). Isossa näkymässä taulu näkyy pyörän ja kysymyksen alla.
7. **Lopussa** yhteenveto: voittaja(t) (tasapeli sallittu, kaikki jaetun kärjen tiimit nimetään) ja pisteet, painike **Aloita alusta** (nollaa kierrokset ja pisteet, asetukset säilyvät).
8. **Tietosuoja:** pisteet ja tiimien nimet vain muistissa (kuten 76.4); ei localStorage-tallennusta, ei verkkoa, ei oppilaiden henkilötietoja (tiiminimet ovat vapaata tekstiä, testissä keksityt). Vain tila (välilehti) tallentuu kuten ennen.

9. **Vanhat tallenteet toimivat (opettajan vaatimus 13.12.):** uudet tila-, kierros- ja tiimikentät ovat vain lisääviä. Pyörän tallennettu asetusolio (`kiviruukki.wheel`: mode, max, off, remove, sound) ei saa uusia pakollisia kenttiä; tila `teams` hyväksytään vain, jos se on tunnettu arvo, ja puuttuva tai tuntematon kenttä saa oletuksen (numerot). Tiimien nimet, kierrokset ja pisteet eivät tallennu. Vanhat taulut (IndexedDB) ja asetukset latautuvat identtisinä; testi vanhasta tallenteesta ajetaan ennen ja jälkeen muutoksen (kuten 76.8:ssa).

## Mitä ei tehdä
Ei erillistä pisteiden vientiä, ei kaksois-pisteitä eikä aikarajaa vastaukselle (voi ehdottaa myöhemmin). Ihmiset + kysymykset: kierrosmäärä ja pistetaulu nimeittäin (jo olemassa oleva ✓/✗-laskuri); erillistä tiimiryhmittelyä ei.

## Mitkä osat ovat `luokkanaytto.html`:ssä (84.x-uudistuksen varalle)
Kaikki: välilehti ja asetusrivit (HTML), `.wheel-team-*`-tyylit (omat luokat, ei olemassa olevien muutoksia), tilakoneen laajennus pyörän IIFE:ssä (`W.mode === 'teams'`, tiimit/kierros/vuoro/pisteet), EN-sanakirjan rivit; testi `scripts/test_onnenpyora.py` ja identtinen juurikopio `kiviruukki-classroom-screen.html`. Ei muita tiedostoja. Pidetään pienenä: tila on omassa `teams`-oliossa, joten 84.x:n rakennemuutos voi siirtää sen sellaisenaan.

## Mockupit (indikatiiviset, rakennettu nykyisen pyörän päälle)
1. Asetusnäkymä: ![](kuvat/mockup-1-asetukset-1280.webp) ![](kuvat/mockup-1-asetukset-360.webp)
2. Pelinäkymä tulostauluineen: ![](kuvat/mockup-2-peli-1280.webp) ![](kuvat/mockup-2-peli-360.webp)

## Ehdotetut uudet tekstit (sanatarkasti; suomi / englanti)
Painikkeet ovat symboleja talon säännön mukaan, nimet title- ja aria-label-teksteissä.
| Paikka | Suomi | English |
|---|---|---|
| Välilehti (title/aria) | Tiimit + kysymys | Teams + question |
| Tiimien määrä | Tiimien määrä | Number of teams |
| Tiimin nimi (oletus) | Tiimi 1 … Tiimi 8 | Team 1 … Team 8 |
| Kierrosten määrä | Kierroksia | Rounds |
| Vuorojärjestys | Vuorojärjestys | Turn order |
| Vaihtoehdot | Kiertävä · Satunnainen | In order · Random |
| Vuoro | Vuorossa: {tiimi} | Turn: {team} |
| Kierros | Kierros {n}/{N} | Round {n}/{N} |
| Tulostaulu (aria) | Tulostaulu | Scoreboard |
| Loppu, yksi voittaja | Voittaja: {tiimi} ({p} p) | Winner: {team} ({p} pts) |
| Loppu, tasapeli | Tasapeli: {tiimi}, {tiimi} ({p} p) | Tie: {team}, {team} ({p} pts) |
| Uudelleen | Aloita alusta | Start over |
Aloita alusta voi olla symboli (↻) title-tekstillä, jos opettaja haluaa; ainoat näkyvät uudet tekstit ovat chip "Vuorossa", "Kierros n/N", lopputulos ja asetusrivien nimet.

## Päätettäviä (ehdotus ensin)
- Vuorojärjestys: oletus Kiertävä (ennustettava, reilu); Satunnainen valinnaisena.
- Väärä vastaus 0 p (ei miinuspisteitä); ehdotettu.
- Kysymysten kierrätys, kun lista loppuu: kyllä, vaihtoehtona pysähtyä (ehdotus: kierrätä).
- Tasapeli näytetään tasapelinä, ei jatkokierrosta.
