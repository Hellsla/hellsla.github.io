# Toimeksianto: Edistymistietojen vienti, tuonti ja laitteiden välinen siirtäminen

Opettaja 2026-12-12 (jonorivi kohta 80). Tämän tiedoston osa "Toimeksianto (sanatarkasti)" on kirjattu sellaisenaan
ennen työn aloitusta; koordinaattori kirjaa hyväksynnän B-riviksi (`docs/hyvaksynnat.md`, ei vielä kirjattu).
Työntekijän tehtävä: 80.1 = kartoitus (`ANALYYSI.md`) + PR A (tiedostovienti ja -tuonti). QR-siirto 80.2 omana
PR:nään vasta PR A:n yhdistämisen jälkeen.

Koordinaattorin lisäohjeet työntekijälle (eivät opettajan sanoja):
- Kohdan 79 (Ahjo, opettajan työkalut) käyttää "edistymistietojen viennin yhteisiä validointi- ja tiedostokäsittelykomponentteja":
  suunnittele ne uudelleenkäytettäviksi, opiskelijan ja opettajan tiedot erillään.
- Kartoitus ensin: localStorage-tietomalli ja kaikki avaimet (kurssi/luku/tehtävä-suoritukset, itsearvioinnit ja
  oppimistavoitteet, lukusuunnitelma, Valmentajan tiedot (tarkista kuuluvatko edistymiseen; 78.1 UX-uudistus ei saa
  rikkoa tiedonvientiä), muut) ja nykyinen edistymisen käyttöliittymä (Oma eteneminen, Oma itsearvio, palautus/);
  hyödynnä nykyisiä komponentteja, älä rakenna rinnakkaista seurantaa.
- Jaettu muutos (`templates/`, `lang/`, `build.py`, `site.css`): yksin; mockup/kuvakaappaukset ennen toteutusta sen
  UI-osalle (sijoitus luontevasti edistymisen hallintaan; ei painikkeita etusivulle).
- Luonnos-PR heti, jonorivi `Varattu`, ei yhdistetä itse, ilmoitus koordinaattorille.

## TOIMEKSIANTO (sanatarkasti)
Tavoite: Toteuta Ruukkilabraan mahdollisuus varmuuskopioida, palauttaa ja siirtää opiskelijan edistymistietoja laitteiden välillä ilman kirjautumista, käyttäjätiliä, tietokantaa tai taustapalvelua. Ruukkilabran tulee säilyä täysin staattisena GitHub Pages -yhteensopivana verkkosivustona.
1. Kartoitus: nykyinen localStorage-tietomalli ja tallennusavaimet; tehtävien suoritustiedot; itsearvioinnit ja oppimistavoitteet; lukujen ja opintojaksojen edistymistiedot; muut opiskelijan paikallisesti tallennetut tiedot; nykyinen edistymisen käyttöliittymä. Hyödynnä nykyisiä komponentteja. Älä rakenna rinnakkaista edistymisen seurantajärjestelmää.
2. Neljä toimintoa opiskelijalle: 1 Lataa varmuuskopio. 2 Tuo varmuuskopio. 3 Siirrä toiselle laitteelle QR-koodilla. 4 Tuo edistyminen skannaamalla QR-koodi. Sijoita luontevasti nykyiseen edistymisen hallintaan. Älä lisää etusivulle tarpeettomia painikkeita.
3. Tiedostovienti: JSON; esimerkkinimi ruukkilabra-edistyminen-2026-12-12.json; sisältää skeemaversion, vientiajankohdan, opintojaksojen tunnisteet, lukujen tunnisteet, tehtävien suoritustiedot, itsearviointitiedot, muut perustellusti tarpeelliset edistymistiedot. Vie vain ennalta määritellyt edistymistiedot; ei koko localStoragea, istuntotunnisteita, tarpeettomia asetuksia tai muiden toimintojen tietoja. Pysyvät tunnisteet yhteensopivuudeksi tulevien materiaaliversioiden kanssa.
4. Tiedostotuonti: aiemmin tallennetun JSONin tuonti. Esikatselu ennen tuontia: mitä opintojaksoja, kuinka monta suoritusta tuodaan, kuinka monta uutta tietoa lisätään, onko ristiriitoja. Oletus: yhdistäminen, ei korvaaminen. Yhdistämisen periaatteet: valmista tehtävää ei palauteta suorittamattomaksi; kummallakin laitteella tehdyt säilytetään; edistymisprosentit lasketaan yhdistetyistä tiedoista uudelleen; ristiriitaiset itsearvioinnit ratkaistaan erikseen (aikaleima tai käyttäjän valinta); nykyisistä tiedoista paikallinen palautuspiste ennen tuontia. Erillinen mahdollisuus korvata nykyiset tiedot kokonaan, nimenomainen vahvistus. Virheellinen tai yhteensopimaton tiedosto ei saa muuttaa nykyisiä tietoja.
5. QR-siirto (80.2, PR B): täysin paikallisesti. Opiskelija valitsee opintojaksot tai kaikki; sovellus muodostaa kompaktin versioidun tietopaketin; pakkaus tarvittaessa; QR; toisella laitteella tuontitoiminto ja skannaus; validointi ja esikatselu; hyväksyntä yhdistämiseen. QR sisältää itse datan, ei palvelintunnistetta. Älä sijoita edistymistietoja URL-osoitteeseen. Jos data liian suuri luotettavaan skannaukseen: tarjoa tiedostovienti tai valittujen opintojaksojen siirto; ei käyttökelvottoman tiheitä QR-koodeja. Kameran lupa vasta kun käyttäjä käynnistää skannauksen; kuvaa ei tallenneta eikä lähetetä.
6. Tietoturva ja tietosuoja: kaikki käsittely selaimessa; ei uusia ulkopuolisia verkkopalveluita; ei analytiikkaa tai seurantaa; QR paikallisesti; JS-kirjastot paikallisina, lisenssit tarkistettu; validoi tuotava data tiukasti; tuotava tiedosto ei saa kirjoittaa mielivaltaisia localStorage-avaimia; estä haitalliset tietorakenteet, HTML ja kohtuuttoman suuret tiedostot; kerro käyttäjälle ettei varmuuskopio/QR ole oletuksena salattu ja sisältää hänen omia tietojaan. Päivitä tietosuojakuvaus (content/*/tietosuoja.md).
7. Käyttöliittymä: nykyinen ilme; mahdollisimman yksinkertainen; selkeät kuvakkeet; lyhyet ohjeet; mobiiliystävällinen. Näytä: "Edistymistietosi tallennetaan omalle laitteellesi. Voit siirtää ne toiselle laitteelle tai varmuuskopioida ne ilman kirjautumista." Suomi, englanti ja selkokieli nykyisen kieliarkkitehtuurin mukaan.
8. Testaus: tyhjä edistymishistoria; yhden opintojakson vienti/tuonti; kaikkien vienti/tuonti; kahdella laitteella tehtyjen yhdistäminen; ristiriitaiset itsearvioinnit; virheellinen ja vanhentunut JSON; liian suuri QR-paketti; kameran epääminen; haitallinen tuontitiedosto; iOS Safari ja Android Chrome (jos ei voi testata oikeilla laitteilla, kerro rajoite); 360 px; näppäimistö ja ruudunlukija; nykyisten edistymistoimintojen regressiot.
9. Toimitus: ensin tiedostovienti ja -tuonti, sitten QR-siirto omana osakokonaisuutenaan. Erilliset PR:t, projektin nykyiset tarkistus- ja katselmointiprosessit, päivitä tiekartta. Ei Cloudflarea, Firebasea, Supabasea tai muuta taustapalvelua.
## TOIMEKSIANTO PÄÄTTYY

## Opettajan vastaukset 2026-12-12 (mockupin kuvat nähtyään; B 374, `docs/hyvaksynnat.md`, docs-PR #1342)
Kirjattu sanatarkasti B 374 -rivistä. Tila: B 374 ei ole vielä `main`issa (#1342 auki), joten toteutus ei ole alkanut (`CLAUDE.md` sääntö 5).
(1) tuotu-avain: pieni "tuotu"-merkintä (suositus A), jonka tehty.js ja lesson.js lukevat; (2) itsearvioristiriita: uudempi voittaa, vaihdettavissa riveittäin esikatselussa; (4) sijoitus: jakson edistymisalue ja Tietosuoja-sivu, ei etusivua; (5) FY9-Valmentajan loki, tavoite ja kertauspolku viedään mukaan. Tekstit ja nimet (3) ovat luonnoksia, jotka katselmoidaan toteutuksen yhteydessä. Tulkinta: toteutus (80.1 PR A, jaettu, yksin) saa alkaa; QR-siirto (PR B) vasta PR A:n jälkeen.
Huomioitavaa toteutuksessa: 78.1:n Valmentaja-UX (#1336) ja Ahjo PR 9: avainmuoto ja rekisterikuvaaja; `test_edistyminen.py` vartioi.
