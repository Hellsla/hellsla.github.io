# Ulkoinen arvio 2026-12-25: kaikki 114 lukua (työjono 110)

Riippumaton arvio julkaistusta sivustosta ruukkilab.fi. Arvioija luki kaikki luvut FY1–FY8 julkaistuilta sivuilta,
avasi vihjeet ja ratkaisut, laski esimerkit ja tehtävät uudelleen ja katsoi kuvat puhelimen leveydellä.
Opettajan toimeksianto korjauksista: koordinaattorin chat 2026-12-25 (työjono 110).

## Tiedostot
- `yhteenveto.md`: arvosanat ja koko sivuston 31 vakavinta havaintoa (osa 3: kohdat 1–20 varmoja virheitä,
  21–27 toistuvia ongelmia, 28–31 viimeistelyä).
- `FY1.md` … `FY8.md`: kurssin taulukko, kymmenen vakavinta havaintoa ja jokaisen luvun havainnot kolmessa
  luokassa: varma virhe (392), todennäköinen ongelma (1 172), makuasia.
- `liite-a.md`: aiemmin arvioidut 13 lukua (fy1-3, fy2-4, fy3-7, fy4-8, fy4-15, fy5-4, fy5-13, fy6-8, fy6-13,
  fy7-5, fy7-13, fy8-1, fy8-9), FY6-esimerkkikoe, kieliversiot, simulaatiot ja saavutettavuus.
- `tulokset-FYn.md`: työntekijä kirjoittaa tähän kurssin havaintojen käsittelyn (ks. alla).

## Mitä arvioija ei nähnyt
- Vain julkaistu sivu: ei lähdetiedostoja, ei `answers.py`:tä, ei tarkistimen hyväksymisrajoja. "Oikea vastaus voi
  hylkääntyä" on päätelmä näytetystä vastauksesta; todellinen raja tarkistetaan lähteestä.
- Ei talon sääntöjä. Ainakin nämä arvion "virheet" ovat talon sääntöjä (`fysiikkalabra/CLAUDE.md`,
  `docs/physics-guardrails.md`, opettaja 2026-11-15, P7): raja-arvo pyöristetään turvalliseen suuntaan
  ("enintään" alas, "vähintään" ylös), ja mitatun tai nimellisarvon loppunollat ovat merkitseviä (480 kW: kolme).
  Näissä korjattavaa on vain, jos sääntöä sovelletaan sivulla ristiriitaisesti tai opiskelijalle jää kertomatta,
  miksi luku pyöristyy niin.
- Sivusto on voinut muuttua 25.12.2026 jälkeen. Lainaukset ovat renderöidystä tekstistä: lähteessä kohta voi olla
  TeX-muodossa tai sisältää tavutusvihjeitä, joten hae tehtävän numerolla tai lyhyellä sanajonolla.
- MAFY-arvoja, meluasetuksen sanamuotoa (fy5-16) ja simulaatioiden toimintaa arvioija ei tarkistanut; niitä
  koskevat havainnot ovat vihjeitä.

## Havainnon käsittely (työntekijä)
Jokainen varma virhe päätyy yhteen kolmesta, ja tulos kirjataan `tulokset-FYn.md`:hen riville
`luku | tehtävä tai kohta | tulos | perustelu | tarkistustapa (laskettu / luettu)`:
- **korjattu**: laskettu tai luettu itse uudelleen lähteestä; lukuarvon muutos viety myös `answers.py`:hyn,
  vihjeisiin, järkevyystarkistukseen ja muihin kohtiin, joissa sama luku toistuu. Arvion korjaus on ehdotus.
  Vastausta ei muuteta arvion luvuksi laskematta itse.
- **ei pidä paikkaansa**: arvioija erehtyi, sivu on jo muuttunut tai kyse on talon säännöstä; ei muutosta.
- **odottaa opettajaa**: sisältö, kuva tai tehtävän vaihtaminen toiseen; kysymys kirjataan, ei korjausta.

Muuttunut suomenkielinen teksti ja kuva tarvitsevat opettajan hyväksynnän tavalliseen tapaan (juuren `CLAUDE.md`
sääntö 5, `docs/hyvaksynnat.md`). Todennäköisiä ongelmia ei korjata: työntekijä poimii niistä ne, jotka muuttaisivat
vastausta, avainta tai opetettavaa sisältöä, listaksi opettajalle. Makuasiat jätetään.
