# Pedagoginen viitekehys tekijöille

Sisäinen dokumentti Ruukkilabran tekijöille ja katselmoijille (työjono 38 ja 41; opettaja 2026-11-28: "Add theoretical framework",
paikka "Internal doc for authors", lähteistä "Yes, checked sources"). Se ei ole sivuston sisältöä eikä uusi sääntö: se kertoo,
mihin tutkimukseen talon säännöt nojaavat tai muistuttavat. Säännöt ovat `CLAUDE.md`:ssä, `docs/inquiry-spec.md`:ssä ja
`NOTES.md`:ssä; jos tämä dokumentti ja sääntö ovat ristiriidassa, sääntö on voimassa.

**Oppaan lause** (opettaja 2026-11-29): *Learn the physics. Think like a physicist. Act with increasing independence.* Ruukkilabra ei ole pelkkä
digitaalinen fysiikan oppikirja vaan jäsennelty oppimisympäristö, jossa yhdistyvät oppiaineen tieto, ohjattu tutkiva oppiminen,
formatiivinen arviointi ja toimijuuden vähittäinen kasvu. Kohdat 13–20 (työjono 41) kokoavat tämän viitekehyksen; toimeksianto
sellaisenaan: `docs/audits/2026-11-29-pedagoginen-viitekehys-toimeksianto.md`. Viitekehys antaa jo olemassa olevalle rakenteelle
teoreettisen perustan; se ei ole peruste uudistaa sitä.

## Lue ensin: kuinka vahva yhteys on

Repo ei aiemmin nimennyt viitekehyksiä. Säännöt syntyivät opettajan päätöksinä (`docs/decisions/`, `NOTES.md`), ja tämä
kartoitus on tehty jälkikäteen. Siksi jokaisella rivillä on merkintä:

- **Johdettu**: sääntö otettiin käyttöön nimenomaan tämän tutkimuksen takia (vain jos repo itse sen sanoo).
- **Vastaa**: sääntö toteuttaa tutkimuksen ajatusta, mutta sen yksityiskohdat (määrät, päivät, vaiheiden lukumäärä) ovat talon omia valintoja.
- **Muistuttaa**: sääntö on lähellä tutkimusta, mutta tutkimus ei tue sitä sellaisenaan.

Yksikään rivi ei ole "johdettu": tutkimusta ei ole kirjattu minkään säännön perusteeksi. Älä siis kirjoita sivustolle tai
katselmointiin, että jokin sääntö "perustuu tutkimukseen"; sano, mihin se vastaa tai muistuttaa. Tuloksia tai efektikokoja
ei toisteta tässä; ne pitää lukea alkuperäisistä lähteistä. Lähteiden tarkistuksen laajuus on kohdassa "Tarkistus".

## 1. Seitsemän vaihetta: tutkiva oppiminen, POE ja 5E
- **Sääntö**: Pohdinta → Ennusta → Tutki → Teoria → Esimerkit → Tehtävät → Testaa ja arvioi, ei kiinteää mallipohjaa (`CLAUDE.md` "Lesson form" 5; `inquiry-spec.md`; `NOTES.md` §5). **Vastaa.**
- **Idea**: tutkiva oppiminen etenee orientaatiosta käsitteellistämiseen, tutkimiseen, johtopäätöksiin ja keskusteluun. Predict–Observe–Explain pyytää ennustamaan ja perustelemaan ennen havaintoa ja selittämään sen jälkeen. 5E-malli (engage, explore, explain, elaborate, evaluate) on sama kaari opetusmallina. Vaiheiden vastaavuus 5E:hen (Pohdinta ≈ engage, Ennusta ja Tutki ≈ explore, Teoria ≈ explain, Esimerkit ja Tehtävät ≈ elaborate, Testaa ja arvioi ≈ evaluate) on tämän dokumentin tulkinta, ei lähteiden.
- **Lähteet**: Pedaste ym. 2015; White & Gunstone 1992; Bybee ym. 2006.

## 2. Sitoutuva ennuste ja käsitteellinen muutos
- **Sääntö**: ennuste sitoudutaan ennen todistusaineistoa; palaute riippuu sitoutumisesta, ei pääsystä; vastausta ei paljasteta ennen kuin opiskelija on toiminut (`CLAUDE.md` "Lesson form" 5; "Ennusta shows its first prediction at once"). **Vastaa.**
- **Idea**: käsitys vaihtuu todennäköisemmin, kun opiskelija huomaa vanhan käsityksensä riittämättömäksi ja uusi on ymmärrettävä, uskottava ja hedelmällinen. Ennuste tekee vanhan käsityksen näkyväksi ennen kuin havainto haastaa sen.
- **Lähteet**: Posner ym. 1982; White & Gunstone 1992.

## 3. Virhekäsityksiin perustuvat vaihtoehdot
- **Sääntö**: monivalintojen väärät vaihtoehdot ja palaute rakennetaan tunnetuista virhekäsityksistä; "Yleinen virhekäsitys" on suljettu laatikko (`inquiry-spec.md` "Multiple choice with misconception-specific feedback"; `NOTES.md` §5, §9; `CLAUDE.md` "Lesson page"). **Vastaa.**
- **Idea**: fysiikan diagnostinen testi (Force Concept Inventory) rakennetaan siten, että väärät vaihtoehdot ovat opiskelijoiden yleisiä arkikäsityksiä, jolloin valinta kertoo, mikä käsitys on kyseessä. Talo ei käytä FCI:n kysymyksiä (`CLAUDE.md` "Never": ei kopioida), vain periaatetta.
- **Lähteet**: Hestenes ym. 1992.

## 4. Vaiheittaiset esimerkit
- **Sääntö**: mallitehtävä on seitsemässä vaiheessa, jotka sivu paljastaa yksi kerrallaan; ratkaise ensin symbolisesti; täydellinen mallivastaus joka tehtävälle (`CLAUDE.md` "Lesson form" 2, 4, 7). **Vastaa.**
- **Idea**: kognitiivisen kuormituksen teoriassa työn alla olevan tiedon määrä rajoittuu; aloittelijalle valmiiksi ratkaistu esimerkki voi opettaa tehokkaammin kuin hakuun perustuva ratkaisuyritys. Vaiheiden lukumäärä (7) ja yksi kerrallaan paljastaminen ovat talon valintoja, eivät tutkimuksen tuloksia.
- **Lähteet**: Sweller 1988; Sweller & Cooper 1985.

## 5. Yritä ensin ja vihjeportaat
- **Sääntö**: numeerinen tehtävä on lukittu yhteen yritykseen asti; vihjeet ovat aina auki; mallivastaus aukeaa "Olen tehnyt ratkaisun" -painikkeen jälkeen; kolme asteittaista vihjettä ja yleisten virheiden palaute (`CLAUDE.md` "Lesson page" Yritä ensin; `NOTES.md` §5; `inquiry-spec.md` "progressive optional hints"). **Vastaa osittain, muistuttaa osittain.**
- **Idea**: itse tuotettu vastaus muistetaan paremmin kuin luettu (generation effect). Vaikea ensimmäinen yritys voi valmistaa oppimista, kun ohjaus tulee sen jälkeen (productive failure). Tukirakenteet (scaffolding) vähentävät tukea sitä mukaa kuin osaaminen kasvaa. Huom.: tutkimukset koskevat sanojen tuottamista ja pidempää omaa ratkaisemista; talon yksi yritys ja vihjeportaat ovat näitä pienempi ja ohjatumpi ratkaisu.
- **Lähteet**: Slamecka & Graf 1978; Kapur 2008; Wood, Bruner & Ross 1976.

## 6. Pohdinnan kertaus ja konseptikortit 5/10/20 vrk
- **Sääntö**: Pohdinnan kertaustehtävä ("Kertaa yläkoulusta"); konseptikortti palaa pakasta 5, 10 ja 20 vrk:n kuluttua (`CLAUDE.md` "Lesson page", "Parts specified in `docs/decisions/oppituntisivun-osat.md`"; `docs/decisions/oppituntisivun-osat.md`). **Vastaa.** Päivämäärät 5/10/20 ovat talon valinta; repo ei perusta niitä tutkimukseen.
- **Idea**: muistista palauttaminen (retrieval practice) vahvistaa pitkäaikaista muistia enemmän kuin uudelleen lukeminen, ja toistojen hajauttaminen ajassa (spacing) auttaa; sopiva väli riippuu siitä, kuinka pitkään asia halutaan muistaa.
- **Lähteet**: Roediger & Karpicke 2006; Cepeda ym. 2006.

## 7. Kuva tekstin vieressä
- **Sääntö**: jokaisessa Ydinajatuksessa ja Kaavassa vähintään yksi kuva heti selittämänsä kappaleen jälkeen; kuvat ja pienet taulukot selitettävän vieressä leveällä näytöllä; ei kuvaa kaukana selityksestä; kuvan tekstit LaTeXina (`CLAUDE.md` "Lesson form" 1; "Figures"; `NOTES.md` §3, §8). **Vastaa.**
- **Idea**: multimedian periaatteissa kuva ja siihen liittyvä teksti ovat lähellä toisiaan (spatial contiguity) ja turhat lisät jätetään pois (coherence). Talon "ei mitään, mitä lukija ei tarvitse" -sääntö muistuttaa jälkimmäistä.
- **Lähteet**: Mayer 2009.

## 8. Itsearvio kriteereihin
- **Sääntö**: ei luvun tasoista "Osaan / Tarvitsen vielä harjoitusta" -listaa; kirjoitettu vastaus arvioidaan mallivastauksen havaittavia kriteerejä vasten; varmuus ei ole näyttö (`CLAUDE.md` "Exercise levels…" Self-assessment; `NOTES.md` §9, §11). **Vastaa.**
- **Idea**: formatiivinen arviointi tuottaa tietoa, jota käytetään opetuksen tai opiskelun suuntaamiseen; kriteerit ja palaute auttavat opiskelijaa näkemään, mitä vielä puuttuu.
- **Lähteet**: Black & Wiliam 1998.

## 9. Tasot: perus → soveltava → haastava → Sovella itsenäisesti
- **Sääntö**: tehtävätasot 1 perus, 2 soveltava, 3 haastava; moduulin lopussa Sovella itsenäisesti; tutkiva ydin pysyy perustana, yo-tyyliset kysymykset eivät leviä joka vaiheeseen (`CLAUDE.md` "Exercise levels…"; `NOTES.md` §9). **Muistuttaa.**
- **Idea**: tuki vähenee vähitellen (scaffolding) ja esimerkkien jälkeen siirrytään itsenäiseen ratkaisemiseen; sama kaari kuin kohdissa 4 ja 5. Tasojen rajat (yksi vaihe, kaksi vaihetta, päättely) ovat talon omia.
- **Lähteet**: Wood, Bruner & Ross 1976; Sweller & Cooper 1985.

## 10. Selkeä suomi ja saavutettavuus
- **Sääntö**: `content/fi-easy/` S2-opiskelijoille: vaikeat sanat selitetään ensimmäisellä kerralla, 3–5 *Luvun tärkeää käsitettä*; yksi lukupalsta, ei vierekkäisiä tehtäviä; ääneenluku (`CLAUDE.md` "Selkeä suomi", "Lesson page"; `NOTES.md` §8, §12). **Muistuttaa.**
- **Idea**: selkokieli on sisällöltään, sanastoltaan ja rakenteeltaan tavallista helpompaa suomea; WCAG on verkkosisällön saavutettavuuden kansainvälinen suositus. Talon fi-easy ei ole virallinen selkokieli eikä sivusto väitä täyttävänsä WCAG-tasoa, ellei erikseen todeta.
- **Lähteet**: Selkokeskus; W3C 2023 (WCAG 2.2).

## 11. FY9-valmentaja: mastery learning
- **Sääntö**: valmentaja suosittelee seuraavan tehtävän tämän laitteen tallenteen perusteella; lähtötasotesti ja kertaus moduuleittain; ei seurantaa, kirjautumista eikä tietojen keruuta (`CLAUDE.md` "FY9 coach"; `docs/FY9_ADAPTIVE_PLAN.md`; työjono 33). **Muistuttaa.**
- **Idea**: mastery learning etenee yksiköissä, joissa osaaminen todetaan ennen seuraavaa, ja puutteisiin annetaan korjaavaa harjoitusta. FY9 ei kuitenkaan estä etenemistä eikä "hyväksy" yksikköä, joten kyseessä on vain sukua oleva ajatus.
- **Lähteet**: Kulik, Kulik & Bangert-Drowns 1990.

## 12. LOPS 2019 -painotukset
Lukion opetussuunnitelman perusteet 2019 on ohjaava määräys; `docs/lops2019/` sisältää MAOL:n ja OPH:n tukimateriaalit (FY1–FY8; FY9 on kertauskurssi). Näistä kolme painotusta näkyy talon säännöissä:
- **Tutkimuksellisuus.** Fysiikka on tutkimuksellinen oppiaine; tutkimuksellisuus voi olla myös videoita, demonstraatioita tai simulaatioita, ei aina varsinaista koetyötä. → kohta 1; "simulaatio on mukana sen opettavuuden takia" (`CLAUDE.md` "Lesson form" 5).
- **Fysiikan luku- ja kirjoitustaidot.** Opiskelija tulkitsee kuva- ja mittausaineistoa, kuvaa ilmiön, määrittelee käsitteen ja perustelee kirjallisesti. → kohdat 7, 8 ja kirjoitetut vastaukset itsearvioon.
- **Laaja-alainen osaaminen ja ehjä käsiterakenne.** Perusteissa sisältöjä on kevennetty, jotta jää aikaa pohdintaan, kokeellisuuteen ja laaja-alaisen osaamisen tavoitteille; moduulien sisällöt ovat minimivaatimuksia ja käsiterakenteen tulee pysyä ehjänä. → kohdat 1–2; `curriculum.json` kantaa moduulien tavoitteet.

## 13. Pedasten tutkimussykli ja Ruukkilabran vaiheet (tarkistettu toteutuksesta 2026-11-29)
Pedaste ym. (2015) kuvaavat tutkivan oppimisen viitenä vaiheena: orientaatio, käsitteellistäminen, tutkiminen, johtopäätökset ja
keskustelu. Keskustelu (viestintä ja reflektointi) ei ole viimeinen vaihe vaan kulkee muiden mukana koko tutkimuksen ajan.
Alla vastaavuus talon vaiheisiin. Sivun vaiheet ja niiden nimet ovat `scripts/inquiry.py`:n `STAGE_IDS`-avaimet ja
`lang/fi.json`:n `inquiry.stage_*` -tekstit; avaimet pysyvät (`CLAUDE.md` "Lesson form" 5).

| Pedasten vaihe | Ruukkilabra (sivun otsikko, `inquiry.json`-avain) | Merkintä |
|---|---|---|
| Orientaatio | Pohdinta (`herata`): ilmiö (`hook`) ja kertaus aiemmasta (`choice`) | **Vastaa** |
| Käsitteellistäminen | Ennusta (`ennusta`): sitoutuva ennuste tai kilpailevat selitykset (`layout: "models"`) | **Vastaa** |
| Tutkiminen | Tutki (`tutki`): simulaatio (`sim`), ohjattu koe (`experiment`), aineiston tulkinta (`interpret`) | **Vastaa** |
| Johtopäätökset | Ei omaa vaihetta. Koe-, tulkinta- ja ennustetehtävien kysymykset (`experiment.question`, `interpret.question`, ennusteen paljastus) ja Teoria (`selita`: `theory`, `reflect`); Esimerkit (`sovella`) soveltaa mallia | **Muistuttaa**: Teoria on luettavissa myös yksin (`CLAUDE.md`), joten malli annetaan, ei vain opiskelijan tuottama |
| Keskustelu (koko ajan) | Ei omaa vaihetta: ennusteen perustelu (`justify`), `reflect` ("Muuttaisitko ennustettasi?"), `explain` (kirjallinen selitys, mallivastaus ja kriteerit), Testaa ja arvioi (`tarkista`) sekä sivun lopun itsearvio | **Vastaa osittain**: sivu tukee reflektiota ja kirjallista perustelua; luokkakeskustelu on opettajan työtä, eikä sivu pyydä sitä |

Muu sivun osa: Tehtävät (`exercises`) on oma osionsa viimeisenä, ja Itsearvio päättää sivun (`scripts/inquiry.py`); ne eivät ole tutkimussyklin vaiheita vaan
harjoitusta ja formatiivista arviointia (kohdat 5, 8, 9).

**Mitä tarkistus paljasti (poikkeamat toimeksiannon taulukkoon ja dokumentteihin):**
1. Toimeksiannon rivi "Conclusion: interpretation, explanation and connection to theory" ei ole yksi vaihe, kuten ei Discussion: kumpikaan
   ei ole toteutuksessa omaa vaihetta. Ne jakautuvat vaiheisiin Tutki, Teoria, Esimerkit ja Testaa ja arvioi (yllä).
2. Sivun otsikot eivät ole kaikki samat kuin `docs/inquiry.md`:n taulukossa: `selita` näkyy otsikolla **Teoria** (ei "Teoriatiivistelmä"),
   `sovella` otsikolla **Esimerkit** (ei "Sovella") ja `tarkista` otsikolla **Testaa ja arvioi** (ei "Tarkista osaamisesi"; avain säilyy).
   `lang/fi.json` ja `CLAUDE.md` "Lesson form" 5 ovat oikeat; `docs/inquiry.md` on tältä osin vanhentunut. Sitä ei muutettu tässä työssä; korjaus on omana
   pienenä kohtanaan koordinaattorin päätettävä.
3. Ennusta-vaiheen laatikko "alkaa suljettuna" (`inquiry.md`) ei enää päde: ensimmäinen ennuste näkyy heti, loput ovat suljetussa laatikossa (`CLAUDE.md` "Lesson page" 3).
4. Vaiheet ovat sivun järjestys, ei pakollinen kaari: tyhjät vaiheet jätetään pois ja vaihe voi toistua (`inquiry.md`). Siksi sykliä ei pidä vaatia jokaiselta luvulta (kohta 14).
5. Vastaavuus 5E:hen (kohta 1) ja Pedasteen sykliin ovat talon tulkintoja, eivät lähteiden.

## 14. Ohjattu tutkiminen, ei ohjaamaton löytäminen
- **Sääntö**: talo yhdistää ohjatun tutkivan oppimisen suoraan opetukseen, esimerkkeihin, kertaamiseen, käsitteelliseen ymmärtämiseen, matemaattiseen mallintamiseen, kokeellisiin tutkimuksiin, formatiiviseen arviointiin ja itsesäätelyyn (`inquiry-spec.md`; `CLAUDE.md` "Lesson form" 5: "theory stays readable on its own", "a simulation or a game is there for what it teaches"). **Vastaa.**
- **Periaate**: opiskelijan ei oleteta löytävän itse fysiikan lakeja. Aloittelijalle tukea saa olla paljon (ennusteen valinnat, rajatut muuttujat, vihjeportaat, mallivastaukset). Tutkiva oppiminen täydentää muita tapoja eikä korvaa niitä. Kaikkien luvun tai simulaation ei tarvitse sisältää koko sykliä; sopiva tapa riippuu sisällöstä, esitiedoista ja tavoitteista.
- **Lähteet**: Pedaste ym. 2015 (sykli); tukirakenteet: kohta 5 (Wood, Bruner & Ross 1976). Väite "ohjattu toimii aloittelijalle paremmin kuin ohjaamaton" on yleinen tutkimusasenne, jota tässä dokumentissa ei ole tarkistettu omalla lähteellä; sitä ei toisteta tulosväitteenä.

## 15. Toimijuus
- **Sääntö**: toimijuus on kykyä asettaa tavoitteita, pohtia, tehdä perusteltuja päätöksiä ja toimia vastuullisesti. Talossa sitä tukevat: näkyvät oppimistavoitteet ("Tällä tunnilla opit", "Pohjatiedot"), jäsennelty polku, sitoutuvat ennusteet ja tutkimukset, mahdollisuus testata ymmärrystä, vihjeet ja palaute, itsearvio kriteereihin, "Kertaa tämä asia" -ehdotukset virheen jälkeen ja FY9-valmentajan suositus seuraavasta tehtävästä (`CLAUDE.md` "Lesson page", "FY9 coach"; kohdat 5, 8, 11). **Vastaa osittain**: talo ei käytä sanaa toimijuus säännöissään; vastaavuus on tämän dokumentin tulkinta.
- **Rajaus**: toimijuus ei tarkoita opiskelijan jättämistä yksin. Opettajan ohjaus, tukirakenteet, selkeät odotukset ja formatiivinen palaute kuuluvat toimijuuden kehittymiseen. Kun osaaminen kasvaa, vastuuta annetaan vähitellen lisää (kohta 19).
- **Rajaus**: mitään ei tallenneta opiskelijasta palvelimelle eikä seurata (`CLAUDE.md` "Never"); toimijuutta tuetaan tämän laitteen tilalla ja palautteella.
- **Lähteet**: toimijuuden käsite: OECD Learning Compass 2030 (student agency; kohta 17). Leijen ym. 2020 koskee opettajan toimijuutta eikä sitä ole kirjattu lähteeksi (katso "Tarkistus").

## 16. Ajattelun näkyväksi tekeminen
- **Sääntö**: aktiviteettien tulee, missä se on pedagogisesti perusteltua, tuoda esiin ajattelu eikä vain lopullista vastausta: esitiedot ja virhekäsitykset, ennusteet ja hypoteesit, päättely, havaintojen tulkinta, todisteen ja johtopäätöksen yhteys, muutos ymmärryksessä, epävarmuuden tunnistaminen ja oppimisen pohdinta. Talossa tätä tekevät sitoutuva ennuste (kohta 2), virhekäsityspohjaiset vaihtoehdot (kohta 3), `reflect` ja `explain`-kriteerit sekä itsearvio (kohta 8). **Vastaa.**
- **Rajaus**: ei turhaa kirjoittamista, ylimääräistä tiedonkeruuta eikä toistuvaa vuorovaikutusta. Ajattelun näkyväksi tekeminen palvelee oppimista, ei tuota hallintotyötä; vastauksia ei tallenneta (`CLAUDE.md` "Never"). Sama linja kuin "ei mitään, mitä lukija ei tarvitse" (kohta 7).
- **Muuta**: toimeksianto liittää periaatteen opettajan FLARE-hankkeeseen (Flipped Learning & AI for Reflective Education). Repo ei mainitse hanketta, eikä sen julkaisuja ole tarkistettu; yhteys on opettajan, ei tämän dokumentin.

## 17. Kompetenssit ja arvot: LOPS 2019 ja OECD Learning Compass 2030
- **Sääntö**: pitkällä tähtäimellä tavoitteena on muutakin kuin oppiaineen tieto. Siirrettäviä taitoja (kriittinen ajattelu, luovuus, tieteellinen harkinta, ongelmanratkaisu, viestintä, yhteistyö, digitaalinen osaaminen, oppimaan oppiminen, sopeutuvuus, uteliaisuus, vastuullinen päätöksenteko) kehitetään aidossa fysiikan työssä, ei erillisinä yleisinä harjoituksina. Oppiaineen tieto säilyy välttämättömänä: ilman riittävää fysiikan tietoa ei voi arvioida todistusaineistoa tai käyttää tieteellistä toimijuutta. **Muistuttaa**: LOPS 2019:n laaja-alainen osaaminen on talon virallinen viitekehys (kohta 12); Learning Compass ei ole sen sääntö.
- **Tausta**: OECD Learning Compass 2030 on OECD:n Future of Education and Skills 2030 -hankkeen oppimiskehys. OECD itse kuvaa sen visioksi, ei arviointi- eikä opetussuunnitelmakehykseksi; sen osia ovat perusta (core foundations), tieto, taidot, asenteet ja arvot, muuntavat kompetenssit sekä ennakoinnin, toiminnan ja reflektion sykli; opiskelijan toimijuus on keskeinen. Laajempaan tarkoitukseen kuuluvat hyvinvointi, vastuu, kestävyys, demokratia ja elinikäinen oppiminen, kuten LOPS 2019:ssä. Talo ei ole rakennettu tämän kehyksen mukaan.
- **Lähteet**: OECD Learning Compass 2030; OPH 2019 (LOPS). Tiedot: "Lähteet" ja "Tarkistus".

## 18. Tekoäly ajattelun tukena
- **Periaate**: tekoälyn tulee tukea opiskelijan ajattelua, ei korvata sitä. Hyvä käyttö haastaa ennusteita, esittää ohjaavia kysymyksiä, antaa porrastettuja vihjeitä, auttaa tunnistamaan virhekäsityksiä, rohkaisee arvioimaan todisteita ja perusteettomia johtopäätöksiä, tukee metakognitiota ja vaihtoehtoisten lähestymistapojen arviointia. Vältetään vuorovaikutusta, joka tekee opiskelijan oppimaan tarkoitetun ajatustyön hänen puolestaan. Tavoitteena on itsenäinen ajattelija, ei oikeita vastauksia teknologian avulla tuottava.
- **Rajaus**: periaate ei vaadi tekoälyaverstasta, chattibottia eikä muuta tekoälyriippuvaista ominaisuutta Ruukkilabraan. Se koskee arvioitaessa tai suunniteltaessa tekoälyyn liittyviä ominaisuuksia (ja sitä, miten tekijät itse käyttävät tekoälyä: katso työjono 35). Nykyiset tarkoituksella ohjatut ominaisuudet (ennuste ennen vastausta, vihjeportaat, mallivastaus vasta yrityksen jälkeen) ovat tämän linjan mukaisia. **Muistuttaa.** Tekoälyn käyttöä pedagogiikassa ei ole tutkimuslähteellä tarkistettu tässä; periaate on opettajan toimeksianto.

## 19. Tieteellisen toimijuuden eteneminen (joustava periaate)
Eri osissa Ruukkilabraa tutkiminen ja itsenäisyys voivat olla eri asteisia. Tämä on **joustava periaate, ei moduulien luokittelu**; mikään kurssi ei ole "vain ohjattu" tai "vain itsenäinen". Kohdat 4, 5 ja 9 kuvaavat saman kaaren pienemmässä mittakaavassa (tuki vähenee esimerkistä itsenäiseen ratkaisuun).
- **FY1–FY2**: vahvasti ohjattu tutkiminen ja tieteellisen ajattelun perusteet.
- **FY3–FY8**: rakenteiset ja ohjatut tutkimukset, käsitteellinen päättely, matemaattinen mallintaminen, aineiston tulkinta.
- **FY9 ja edistyneet moduulit**: yhä itsenäisempi soveltaminen, synteesi ja ongelmanratkaisu, missä se sopii (FY9: valmentaja ja Sovella itsenäisesti, kohdat 9 ja 11).
- **Kokeellinen fysiikka**: koejärjestelyn suunnittelu, mittaus, epävarmuus, aineiston analyysi ja tieteellinen viestintä.
- **Ahjo (makerspace)**: avoin tutkiminen, suunnittelu, iterointi, yhteistyö ja aito ongelmanratkaisu (koulukohtainen kurssi: `CLAUDE.md` "Courses and scope").
**Merkintä**: Muistuttaa. Kurssijaon on antanut opettaja toimeksiannossa; repo ei ole tarkistanut, että jokainen nykyinen luku vastaa sitä, eikä sitä pidä käyttää jäykkänä sääntönä.

## 20. Kehittämisen kysymykset apukysymyksinä (ei kriteereinä)
Sisältöä luotaessa tai katselmoitaessa voi pohtia: Vaatiiko aktiviteetti mielekästä kognitiivista työtä? Yhdistääkö opiskelija havainnot fysikaalisiin selityksiin? Onko ohjauksen määrä sopiva? Voiko opiskelija tunnistaa ja arvioida oman ymmärryksensä? Tukeeko aktiviteetti kasvavaa itsenäisyyttä? Tukeeko teknologia oppimista eikä häiritse sitä? Onko aktiviteetti tieteellisesti aito? Onko opetusarvo suhteessa vaadittuun vaivaan?
- **Asema**: apukysymyksiä nykyisten tieteellisten, pedagogisten, saavutettavuus- ja käytettävyyskriteerien rinnalla (`.claude/agents/pedagogy-reviewer.md`, `developer.md`). Ne **eivät ole pakollisia kriteereitä eivätkä uusia FAIL- tai Blocking-perusteita**; kaikkien aktiviteettien ei tarvitse täyttää kaikkia. Uusia pakollisia tehtäviä, käyttöliittymän osia tai lukurakenteita ei tule.

## Lähteet (tarkistettu verkosta, katso "Tarkistus")
- Black, P. & Wiliam, D. (1998). Assessment and classroom learning. *Assessment in Education: Principles, Policy & Practice* 5(1), 7–74.
- Bybee, R. W., Taylor, J. A., Gardner, A., Van Scotter, P. ym. (2006). *The BSCS 5E Instructional Model: Origins and Effectiveness*. BSCS; raportti NIH:n Office of Science Educationille. https://www.azed.gov/sites/default/files/media/BSCS_5E_Full_Report.pdf
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T. & Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychological Bulletin* 132(3), 354–380. https://doi.org/10.1037/0033-2909.132.3.354
- Hestenes, D., Wells, M. & Swackhamer, G. (1992). Force Concept Inventory. *The Physics Teacher* 30(3), 141–158. https://doi.org/10.1119/1.2343497
- Kapur, M. (2008). Productive failure. *Cognition and Instruction* 26(3), 379–424.
- Kulik, C.-L. C., Kulik, J. A. & Bangert-Drowns, R. L. (1990). Effectiveness of mastery learning programs: A meta-analysis. *Review of Educational Research* 60(2), 265–299. https://doi.org/10.3102/00346543060002265
- Mayer, R. E. (2009). *Multimedia Learning* (2. painos). Cambridge University Press. https://doi.org/10.1017/CBO9780511811678
- Pedaste, M., Mäeots, M., Siiman, L. A., de Jong, T., van Riesen, S. A. N., Kamp, E. T., Manoli, C. C., Zacharia, Z. C. & Tsourlidaki, E. (2015). Phases of inquiry-based learning: Definitions and the inquiry cycle. *Educational Research Review* 14, 47–61. https://doi.org/10.1016/j.edurev.2015.02.003
- Posner, G. J., Strike, K. A., Hewson, P. W. & Gertzog, W. A. (1982). Accommodation of a scientific conception: Toward a theory of conceptual change. *Science Education* 66(2), 211–227. https://doi.org/10.1002/sce.3730660207
- Roediger, H. L. & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science* 17(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x
- Slamecka, N. J. & Graf, P. (1978). The generation effect: Delineation of a phenomenon. *Journal of Experimental Psychology: Human Learning and Memory* 4(6), 592–604.
- Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. *Cognitive Science* 12(2), 257–285.
- Sweller, J. & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction* 2(1), 59–89.
- White, R. & Gunstone, R. (1992). *Probing Understanding*. London: Falmer Press. (ISBN 9780750700481)
- Wood, D., Bruner, J. S. & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry* 17(2), 89–100. https://doi.org/10.1111/j.1469-7610.1976.tb00381.x
- Selkokeskus: selkokielen esittely. https://selkokeskus.fi/in-english/easy-finnish/
- W3C (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. W3C Recommendation 5.10.2023. https://www.w3.org/TR/WCAG22/
- Opetushallitus (2019). *Lukion opetussuunnitelman perusteet 2019*. Määräykset ja ohjeet 2019:2a, OPH-2263-2019, 7.11.2019, voimassa 1.8.2021 alkaen (englanninkielinen käännös 2025). https://www.oph.fi/fi/tilastot-ja-julkaisut/julkaisut/lukion-opetussuunnitelman-perusteet-2019 ; MAOL & OPH: fysiikan tukimateriaalit https://www.oph.fi/fi/koulutus-ja-tutkinnot/fysiikan-ja-kemian-lops-tukimateriaalit

### Tutkimus, konferenssiesitys ja talon tulkinta erikseen
- **Vertaisarvioitu tutkimus ja kirjallisuus**: kaikki yllä ja alla luetellut artikkelit ja kirjat, mukaan lukien Pedaste ym. 2015.
- **Viranomais- ja organisaatioasiakirjat** (ei vertaisarvioitua tutkimusta): OPH 2019; OECD, Learning Compass 2030.
- **Konferenssiesitys, ei julkaisu**: Pedaste, M. (2026). *Inquiry as a Compass for AI-Supported Learning: Making Student Thinking and Agency Visible.* Pääpuhe (keynote), AI-Empowered Teacher Education: Research and Practice, 29.11.2026. Esitystä tai sen julkaistua tekstiä ei ole luettu; tieto sen sisällöstä on opettajan toimeksiannosta (`docs/audits/2026-11-29-pedagoginen-viitekehys-toimeksianto.md`). Älä viittaa siihen julkaisuna.
- **Ruukkilabran oma tulkinta**: vaiheiden vastaavuus (kohta 13), toimijuuden ja ajattelun näkyväksi tekemisen kytkentä sääntöihin (kohdat 15–16), kurssien eteneminen (kohta 19) ja kysymykset (kohta 20). Ne eivät ole lähteiden väitteitä.
- OECD (Future of Education and Skills 2030). *OECD Learning Compass 2030* (käsitteellinen kehys, concept note -sarja). OECD:n sivusto: https://search.oecd.org/education/2030-project/teaching-and-learning/learning/learning-compass-2030 (löytyi hausta 2026-11-29; sivua ei avattu). Vuosi 2019 ja opettajan antama osoite https://www.oecd.org/en/data/tools/oecd-learning-compass-2030.html on toimeksiannosta; niitä ei ole varmistettu (katso "Tarkistus").

## Tarkistus (2026-11-28)
Jokaisen yllä olevan lähteen tekijät, vuosi, nimi ja julkaisija tai lehti on varmistettu verkkohaulla (kustantajan, PubMedin,
yliopistotietokannan tai kirjastoluettelon tiedoista). Alkuperäisiä artikkeleita ei ole luettu kokonaan: tässä esitetyt
tutkimusten ideat ovat yleisiä, hakutulosten tiivistelmien tukemia kuvauksia, eivät tarkkoja tuloksia.

**Tarkistamatta (ei kirjattu tai kirjattu ilman):**
- DOI puuttuu tarkoituksella, koska sitä ei saatu varmistettua: Black & Wiliam 1998, Kapur 2008, Slamecka & Graf 1978, Sweller 1988 (hakutulokset antavat kaksi eri DOI:ta), Sweller & Cooper 1985; White & Gunstone 1992 on kirja ilman DOI:ta.
- Bybee ym. 2006: koko tekijälistaa ei varmistettu (kirjattu "ym."); raportin pysyvää linkkiä ei löytynyt, linkki on yhden kopion osoite.
- Selkokeskus-linkki on englanninkielinen esittelysivu; selkokielen periaatteiden täydellistä luetteloa ei saatu luettua.
- Lukion opetussuunnitelman perusteiden asiakirjanumero "2019:2a" on peräisin yhden PDF-kopion kansilehdeltä; ePerusteet-palvelun nykyistä versiota ei tarkistettu.
- Jätetty pois kokonaan: ei tutkimusta, jota ei olisi saatu tarkistettua. Muita lähteitä (esim. mastery learningin alkuperäinen lähde Bloom 1968; kognitiivisen kuormituksen kirjaversiot) ei tarkistettu eikä kirjattu.

## Tarkistus 2026-11-29 (työjono 41)
Lisätyt hakutarkistukset verkosta (hakutulosten otsikot ja otteet; sivuja ei avattu, koska ympäristön verkkoyhteys esti OECD:n ja Crossrefin):
- **Varmistettu**: OPH (2019) Lukion opetussuunnitelman perusteet 2019, Määräykset ja ohjeet 2019:2a, määräys OPH-2263-2019, 7.11.2019, voimassa 1.8.2021 alkaen, ISBN 978-952-13-6623-9 (PDF); OPH:n julkaisusivulta; voimassa olevan tekstin lähde on ePerusteet. Tämä korjaa aiemman kohdan "asiakirjanumero 2019:2a vain yhdestä kopiosta".
- **Varmistettu osittain (kirjattu yllä tällä rajauksella)**: OECD Learning Compass 2030 on OECD:n Future of Education and Skills 2030 -hankkeen concept note -sarja (OECD:n sivusto). Vuosi 2019, tarkka sarjan nimi ja toimeksiannon osoite jäivät varmistamatta; kirjattu ilman vuosilukua.
- **Tarkistamatta, ei kirjata viitteeksi**: 
  - Leijen ym. (2020), toimijuus: yksi haku antoi mahdollisen vastineen, Leijen, Pedaste & Lepp (2020), *Teacher agency following the ecological model: how it is achieved and how it could be strengthened by different types of reflection*, British Journal of Educational Studies 68(3), 295–310, DOI 10.1080/00071005.2019.1672855, mutta vain toisen artikkelin lähdeluettelon rivistä (numero ja sivut epävarmat). Se koskee **opettajan** toimijuutta, ei opiskelijan; ei tiedetä, onko se kirjoitettu keynoten viite.
  - Pedaste ym. (2026), Viron kompetenssikehys: dokumenttia ei löytynyt. Haku löysi vain Pedasten, Leijenin ja Mikserin 2026 mielipidekirjoituksen (ERR; arvot ensin, sitten yleiset kompetenssit) ja tiedon Viron opetussuunnitelmien uudistuksesta; kumpikaan ei ole varmasti keynoten viite eikä vertaisarvioitu julkaisu.
  - Pedaste (2026) keynote: ei julkaistua tekstiä; vain opettajan toimeksianto.
  - FLARE-hanke (Flipped Learning & AI for Reflective Education): ei haettu.
  - Ohjatun ja ohjaamattoman tutkimisen tulokset (kohta 14) ja tekoälyn käyttö ajattelun tukena (kohta 18): ei omaa lähdettä.
