# Visuaalinen auditointi: fy14-fusion-society (en), kierros 1

Sisältötiiviste: `188acab6cfacd0b5` (ajettu alussa ja lopussa, ei muuttunut). Tila: audit (full). Kaappaukset ajantasaiset (stamp.txt vastaa tiivistettä).

## Yhteenveto

Kokonaisuus on siisti, ja molemmat kuvat (hero, `cycle`) palvelevat viereistä tekstiä. Yksi sisältöä rajaava esitysvirhe löytyi: reaktioyhtälö leikkautuu 390 px:n näytöllä. Muut löydökset ovat Minor-tasoa. Ei Critical-löydöksiä. Auditin kokonaisarvio: yksi Major, joka estäisi puhtaan PASSin.

## Major

- **Kohde:** `unit.md`, osio "Fuel: deuterium, lithium and tritium", ensimmäinen kappale. Reaktioyhtälö on inline-kaavana.
  **Havainto** (`stage-selita-390-1`): lause `^2_1H + ^3_1H → ^4_2He (3.5 MeV) + n (14.1 MeV` katkeaa oikeasta reunasta ja viimeinen sulku ja yksikkö jäävät näkymättömiin. Yhtälö on kappaleen keskeisin sisältö. Leveällä näytöllä (`stage-selita-1280-1`) kaava mahtuu.
  **Perustelu:** NOTES §1: kaava, jonka luo pitää vierittää, on leikkautunut, ja jokainen kaava esitetään kerran display-muodossa. Yhtälö on pitkä, joten display-muodolla se jakautuisi myös puhelimessa.
  **Ehdotus:** siirrä D–T-reaktio omaksi display-kaavakseen (`$$...$$`, tarvittaessa `aligned`, yksi `=`/`+`-askel riviä kohti) heti ensimmäisen virkkeen jälkeen. Tritiumin kasvatusreaktio on jo oikein kappaleen lopussa.

## Minor

- **`unit.md`, Key idea, viimeinen virke.** Lainaus: "the public prototype plans (STEP, 2040) come after the 2030 target". Yksikön tekstissä ei missään esitellä "2030 target" -tavoitetta; vain "net zero around 2050" mainitaan (45 % vähennys 2030 on vain lähdeluettelon huomautuksessa). Lukija ei tiedä, mihin tavoitteeseen viitataan. Kappale on myös n. 125 sanaa. Korjaus: lisää Energy-osioon IPCC:n välitavoite ("about 45 % below 2010 levels by 2030") tai kirjoita "after 2030". Jaa kappale kahtia ("So the honest answer…").
- **Yksikköväli.** Lähes kaikissa kaavoissa on `\ \text{...}` (tavallinen väli) eikä `\,` (ohut väli), esim. "$590\ \text{EJ}$". NOTES §1 vaatii ohuen välin. Koko yksikössä yhtenäinen, joten tämä on Minor ja korjataan yhdellä ajolla.
- **Teksti ja rahayksiköt:** `£2.5 billion`, `USD 14.24 billion`, `USD 4.48 billion` ja "$5.9$ billion euros" ovat osin tavallista tekstiä, osin kaavaa (`unit.md`, Uncertainties). Teacher.md:ssä on myös "25 kg stock" ja "1 GW plant" tavallisena tekstinä. Yhtenäistä (valuutat sanoin tai kaikki kaavana). Koska teksti on jo tarkastettua, tämä on Minor.
- **Kuva `cycle`.** (`stage-selita-390-2`, `stage-selita-1280-1`) Kuva on selkeä ja luettava 390 px:ssä, mutta tritiumin punainen kierrenuoli käyttää voiman punaista (`#c92a2a`), vaikka kuvassa ei ole voimaa; väri ei kanna tietoa. Lisäksi heliumin poistumista ei näytetä nuolena, vaikka se on reaktiotuote. Ehdotus: tritiumille oma väri (esim. liila tai vihreä paletista) ja pieni "He"-nuoli ulos.
- **Asettelu 1280 px:ssä.** (`stage-selita-1280-1`) Kuvan vieressä oleva Tritium-kappale on kuvaa matalampi, joten kappaleen alle jää tyhjä alue ennen seuraavaa otsikkoa. Pieni tyhjä rako, ei virhe. Lisäksi taulukon "8.9 %" -solu on pystysuunnassa eri tasolla kuin muut solut 390 px:ssä (`stage-selita-390-2`).
- **Lähdehuomautus katkaistu.** (`stage-tutki-390-1`, `stage-tutki-1280-1`) "Source: Ember, … computed from the listed…" päättyy kolmeen pisteeseen kesken lauseen. Näytä koko huomautus tai lyhennä lähdeteksti niin, että virke loppuu.

## Arviot dimensioittain

- **Kuvat (7):** hero on rauhallinen, litteä, aiheeseen sopiva (tuulivoima, aurinkopaneelit, hiilivoimala, fuusiolaitos) ja lukee 390 px:ssä (`top-390`, `intro-390`, `intro-1280`). `cycle`: oikea rakenne (plasma, blanketti, D vedestä, T takaisin, lämpö ulos), ei fysiikan harhaa näkyvissä (tieteellinen tarkistus kuuluu science-arvioijalle). Ei kuvaajia tai dataa; taulukko hoitaa datan.
- **Typografia (8):** KaTeX-kaavat renderöityvät ilman punaista lähdekoodia; `\cdot`, `{,}`-käytäntö (englanniksi piste), vaiheittainen esimerkki (`sovella-390-1/2`) ja ratkaisu (Kaava → Sijoitus → Vastaus) ovat selkeitä ja rivitetty yhtenäisesti. Miinus: leikkautunut reaktioyhtälö ja `\ `-välit.
- **Kieli (9):** Englanti on sujuvaa ja johdonmukaista, äänilaji yhtenäinen (oppilas "you"). Ei mekaanisia täytelauseita. Pienet huomiot yllä (2030-viittaus).
- **Käytettävyys (10):** 390 ja 1280 px toimivat; taulukot eivät vieritä (`stage-tutki-390-1`), lajittelun valintalistat ovat tarpeeksi isoja (`fx-1-1280`), vihjeet ja ratkaisu avautuvat kortin sisään (`sovella-390-1/2`). Kuvilla on kuvaus (aria-label).

## Avatut kaappaukset

contact-1, -2, -3, -4, -5 (kaikki); `intro-1280`; `stage-selita-390-1`, `-390-2`; `stage-selita-1280-1`; `stage-sovella-390-1`, `-390-2`, `-390-3`; `stage-tutki-390-1`; `stage-tutki-1280-1`; `fx-1-1280`. Muut kaappaukset arvioitu vain yhteenvetokuvista (contact-sheets): herata, ennusta, tarkista, fx-2/-3, sources, teacher. Hero 1280/390 nähty `intro-1280` ja contact-1:n kautta.

## Scores

illustrations 4 · typography 3 · Finnish 4 (englanninkielinen teksti arvioitu omalla kielellään) · accessibility 4
