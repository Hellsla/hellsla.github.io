# Korjauslista ja ulkoinen arvio: työtapa (työjono 110)

Opettajan toimeksianto 25.12.2026 (B 1029): käy läpi kaikki 272 kohtaa, tarkista jokainen havainto nykyisestä lähteestä
ennen muutosta, korjaa P0 ensin, tee konkreettiset korjaukset, testaa ja korjaa regressiot. Älä tee materiaalista
vaikeampaa. Säilytä ulkoasu, osoitteet, tehtävien tunnukset ja tallennettu edistyminen.

## Mitä luet
1. Tämä tiedosto, `/CLAUDE.md` ja `fysiikkalabra/CLAUDE.md`.
2. `korjauslista.md`: luku 0 (säännöt) ja oman osiosi kohdat; kurssin tekijä myös luvut 11, 12, 15 ja 16.
3. Kurssin tekijä: `docs/audits/2026-12-25-ulkoinen-arvio/README.md`, kurssin `FYn.md` ja `yhteenveto.md`:n ja `liite-a.md`:n
   kurssia koskevat kohdat. Lue pitkät tiedostot luku kerrallaan.

## Haara ja PR
- Aloita haarasta `claude/korjauslista-pohja` (ei `main`), tee oma haara `claude/korjauslista-<osa>` ja avaa heti luonnos-PR,
  jonka kohde on `main`. PR pysyy luonnoksena, jotta raskaat testit eivät aja turhaan. **Et yhdistä mitään**, etkä merkitse valmiiksi.
- Kaksi kurssia ei koske samaan tiedostoon. Kurssin tekijä ei muuta jaettuja tiedostoja (juuren `CLAUDE.md` sääntö 3):
  jos korjaus vaatii sellaisen, kirjaa se FYn.md:n kohtaan "Jaettuihin tiedostoihin". Poikkeus: oman kurssin rivit
  `curriculum.json`:ssa ja oman osion rivit `docs/AUDIT_PROGRESS.md`:ssä.

## Päätetyt säännöt
- **Loppunollat (B 1027):** kokonaisluvun loppunollat eivät yleensä ole merkitseviä, asiayhteydestä riippuen voivat olla.
  Opiskelija päättelee sen itse: tehtävänantoon ei lisätä huomautusta eikä lähtöarvon merkintää muuteta. Korjaa vain
  ratkaisun väärä tai ristiriitainen perustelu. Vastausta ja toleranssia ei muuteta, ellei vastaus ole väärä.
  Säännön opiskelijalle kertova luku FY1 *Suureet, yksiköt ja SI-järjestelmä* muutetaan tämän mukaiseksi (FY1:n tekijä); B 1027
  menee kohdan FY1-01 sanamuodon edelle.
- **Raja-arvot (B 1028):** pyöristys turvalliseen suuntaan pysyy, ratkaisu kertoo syyn, sama raja = sama luku.
- **Suuruusluokka:** raja on noin 3 (√10 ≈ 3,2). Vaihtoehdot ja avaimet pysyvät; ratkaisussa kerrotaan raja ja viitataan
  lukuun fy1-1. Tehtävänantoon ei lisätä vihjettä.
- Voimanuolet, desimaalipilkku, termit ja lähteet kuten talon säännöissä. YTL:n koetekstejä ei kopioida eikä mukailla.

## Havainnon käsittely
1. Etsi kohta lähteestä (kaikki kolme kieltä) ja laske tai päättele itse. Lista ja arvio ovat ehdotuksia: arvioijat näkivät
   vain julkaistun sivun, ja osa rajauksista on jo teoriassa.
2. Valitse tila: **korjattu**, **jo kunnossa**, **ei aihetta muutokseen**, **vaatii testausta** tai **vaatii päätöksen**.
   Jokaisella tilalla on lyhyt perustelu ja tiedostopolku. P1-rajaus lisätään yhdellä lyhyellä lauseella vain, jos ilman sitä
   opiskelija soveltaisi kaavaa väärin.
3. Korjaa samalla saman asian muut paikat: ennusteet, simulaation tekstit, kaavalaatikko, esimerkit, tehtävät, ratkaisut,
   vihjeet, tiivistelmä, kortit, Sovella-sivu ja esimerkkikoe, `answers.py`.
4. **Vaatii päätöksen** (älä toteuta, kirjaa kysymys ja ehdotuksesi): uusi tehtävä, uusi kuva tai kuvan muutos, tehtävän
   vaihto tai poisto, turvallisuusohjeen muutos, avoin fysiikan kysymys. Pieni sanamuodon korjaus ei vaadi päätöstä.
5. Arvion "todennäköiset ongelmat": ei korjata. Kirjaa vain ne, jotka muuttaisivat vastausta, avainta tai opetettavaa sisältöä.

## Mitä kirjaat
- `docs/AUDIT_PROGRESS.md`: oman osiosi rivit (tila, tiedostot ja perustelu, testi).
- `docs/audits/2026-12-25-korjauslista/FYn.md`:
  - **Muutokset**: taulukko kohta | NYT | UUSI (suomi sanasta sanaan; en ja selkosuomi omilla riveillään) | laskettu / luettu.
  - **Arvion havainnot**: luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu.
  - **YO, KOE, LOPS, QA** kurssin osalta: tunnus | tila | mitä tarkistettiin ja mitä ei.
  - **Kysymykset opettajalle**, **Jaettuihin tiedostoihin** ja **Sama virhe muualla**.
- Kerro todellinen kattavuus: mitkä tehtävät laskit itse, mitkä vain luit. Älä merkitse testaamatonta testatuksi.

## Tarkistukset
`lint_lesson.py`, `check_lesson.py`, `answers.py`, `check_i18n.py`, `check_latex.py`, `needs.py check` ja muuttuneiden lukujen
tavalliset katselmoinnit (`.claude/commands/lesson.md`, budjetti sen mukaan). Aja riippumattomat tarkistukset rinnan. Kokoa
katselmoinnit: korjaa ensin koko kurssi, katselmoi sitten jokainen muuttunut luku kerran.

## Järjestys
P0 → arvion väärät näytetyt vastaukset ja ristiriidat (yhteenvedon kohdat 1–20) → P1 → arvion muut varmat virheet → P2 ja P3 →
YO, KOE, LOPS, QA. Työnnä commit luku tai osio kerrallaan, jotta työ säilyy. Lähetä koordinaattorille viesti, kun P0 on
valmis ja kun kaikki on valmis.
