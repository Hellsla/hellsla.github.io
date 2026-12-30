# FY6: turvallisuustekstien kieliehdotukset (B-rivit, opettajalle)

Tehty 2026-12-30: fy6-15/2 ja /3 (B 1197, B 1207) ja 36 muuta (B 1199). fy6-15/45 jää ennalleen. Kriteerien 15/1 ja 16/2 lopullinen sanamuoto on tiedostossa `muutokset-lisaera.md`. Ehdotukset eivät muuta ohjeen sisältöä, ellei miksi-sarake sano sitä. Tunnukset ovat samat kuin tiedostossa README.md.

## Ohje, jonka voi ymmärtää väärin (tärkeimmät ensin)

| tunnus | paikka | nyt | ehdotus | miksi |
|---|---|---|---|---|
| fy6-15/3 | fy6-15/lesson.md, Kehon läpi kulkeva virta, kengät | lattia on kuiva eikä ihminen koske samalla mihinkään muuhun maadoitettuun, kuten hanaan tai maadoitettuun laitteeseen: silloin virta kulkee kenkien ohi. | lattia on kuiva eikä ihminen koske samalla mihinkään maadoitettuun, kuten hanaan tai maadoitettuun laitteeseen. Jos hän koskee, virta kulkee kenkien ohi. | 'silloin' viittaa väärään ehtoon |
| fy6-2/22 | fy6-2/exercises/solutions.md, L2-06 Mallivastaus | joten valitaan suurempi virta-alue, virta katkaistaan tai piiri avataan, ja vasta sitten punainen johto siirretään suurille virroille tarkoitettuun liittimeen. | joten tarvitaan suurempi virta-alue. Ensin virta katkaistaan tai piiri avataan. Vasta sitten punainen johto siirretään suurille virroille tarkoitettuun liittimeen ja valitsin käännetään suuremmalle alueelle. | työjärjestys on epäselvä |
| fy6-15/34 | fy6-15/exercises/solutions.md, fy6-15-L1-09 Mallivastaus | märkä lattia, vaurioitunut kenkä tai samanaikainen hanan kosketus ohittaa ne, | ne eivät suojaa, jos lattia on märkä, kenkä on vaurioitunut tai ihminen koskee samalla hanaan, | lattia ei ohita kenkiä |
| fy6-15/35 | fy6-15/exercises/solutions.md, fy6-15-L3-02 Järkevyys | Märkä lattia, vahingoittunut kenkä tai samanaikainen kosketus esimerkiksi hanaan tai maadoitettuun laitteeseen ohittaisi kengät kokonaan, joten kengät eivät ole suoja. | Jos lattia olisi märkä, kenkä vaurioitunut tai ihminen koskisi samalla esimerkiksi hanaan tai maadoitettuun laitteeseen, kengät eivät enää rajoittaisi virtaa. Siksi kenkiä ei saa pitää suojana. | lattia ei ohita kenkiä |
| fy6-15/33 | fy6-15/exercises/solutions.md, fy6-15-L1-04 Järkevyys, loppu | Kenkiä ei pidä pitää suojana. | Kenkiä ei saa pitää suojana. | 'pidä pitää' kömpelö |
| fy6-15/2 | fy6-15/inquiry.json, tarkistus-1.prompt (sama ilmaus: lesson.md Suurjännitejohdot ja askeljännite; kalvot.json askel.right[1].p) | lyhyin askelin jalat yhdessä | hyvin lyhyin askelin niin, että jalat pysyvät vierekkäin | miten askelletaan jalat yhdessä? |
| fy6-13/5 | fy6-13/exercises/solutions.md, fy6-13-L3-04 Kysytty | lisäksi latausaika ja perustelu kondensaattorin koskemattomuudelle | lisäksi latausaika ja perustelu sille, miksi kondensaattoriin ei saa koskea | koskemattomuus = eri asia |
| fy6-15/1 | fy6-15/inquiry.json, tarkistus-3.criteria[0] | Vastaus kertoo, että suojamaadoitusjohdin yhdistää rungon suojajohtimeen ja vikavirta kulkee sitä pitkin takaisin sähkönsyöttöön. | Vastaus kertoo, että suojamaadoitus yhdistää rungon suojajohtimeen ja vikavirta kulkee suojajohdinta pitkin takaisin sähkönsyöttöön. | suojamaadoitusjohdin on sama kuin suojajohdin |
| fy6-2/26 | fy6-2/lesson.md, Mittari vaikuttaa piiriin | Virtamittaria ei saa kytkeä jännitelähteen napojen rinnalle. | Virtamittaria ei saa kytkeä jännitelähteen napojen väliin. | rinnalle vaatii komponentin, ei napoja |
| fy6-2/27 | fy6-2/kalvot.json, resistanssi.left[2].p | Virtamittaria **ei saa** kytkeä jännitelähteen napojen rinnalle. | Virtamittaria **ei saa** kytkeä jännitelähteen napojen väliin. | rinnalle vaatii komponentin, ei napoja |

## Ohje tai vaaran kuvaus, jonka kieli on epäselvä

| tunnus | paikka | nyt | ehdotus | miksi |
|---|---|---|---|---|
| fy6-15/6 | fy6-15/inquiry.json, johtopaatos.prompt | miksi laitteita ei pidä käyttää samaan aikaan, vaikka mikään niistä ei ole rikki, ja | miksi vedenkeitintä ja mikroaaltouunia ei pidä käyttää samaan aikaan, vaikka kumpikaan ei ole rikki, ja | mitä laitteita tarkoitetaan? |
| fy6-16/3 | fy6-16/kalvot.json, ryhma.left[0].p | **Sulake** suojaa johtoa: koko johdon poikkipinta-alan mukaan. | **Sulake** suojaa johtoa: sulakkeen koko valitaan johdon poikkipinta-alan mukaan. | luetaan 'koko johdon' |
| fy6-16/2 | fy6-16/inquiry.json, tarkistus-3.criteria[3] | Vastaus ehdottaa turvallisen ratkaisun, kuten latausaseman omalla ryhmällä ja vikavirtasuojalla. | Vastaus ehdottaa turvallista ratkaisua, kuten latausasemaa, jolla on oma ryhmä ja vikavirtasuoja. | ehdottaa jotakin: partitiivi |
| fy6-16/22 | fy6-16/lesson.md, Yleinen virhekäsitys | Oikea ratkaisu on oma ryhmä, kuten latausasemalle, tai kuormien vuorottelu. | Oikea ratkaisu on oma ryhmä, kuten latausasemalla, tai laitteiden käyttäminen vuorotellen. | väärä sija, kuormien vuorottelu epäselvä |
| fy6-16/23 | fy6-16/kalvot.json, suurempi.left[3].p | Oikea ratkaisu on **oma ryhmä**, kuten latausasemalle, tai kuormien **vuorottelu**. | Oikea ratkaisu on **oma ryhmä**, kuten latausasemalla, tai laitteiden käyttäminen **vuorotellen**. | väärä sija, kuormien vuorottelu epäselvä |
| fy6-16/30 | fy6-16/exercises/solutions.md, fy6-16-L1-02 Järkevyys | koska pitkä suuri virta lämmittää liitoksia. | koska pitkään jatkuva suuri virta lämmittää liitoksia. | 'pitkä virta' epäselvä |
| fy6-9/16 | fy6-9/exercises/solutions.md, fy6-9-L2-09 Kohta d) | Toinen tyypillinen ohje on, että akkua ladataan paikalla ollessa ja palamattomalla alustalla. | Toinen tyypillinen ohje on, että akku ladataan palamattomalla alustalla ja niin, että joku on paikalla. | kuka on paikalla? kömpelö |
| fy6-9/17 | fy6-9/exercises/solutions.md, fy6-9-L2-09 Kohta d) | Kolmantena esimerkkinä: kylmää akkua ei tyypillisesti ladata. | Kolmas tyypillinen ohje on, että kylmää akkua ei ladata. | kuulostaa tavalta, ei ohjeelta |
| fy6-1/18 | fy6-1/exercises/solutions.md, L2-06 Mallivastaus b) | Lamppu on ohitettu paksulla johdolla, ja varaus kulkee silmukan suljettuna pitävän johdon kautta lampun ohi. Lampun läpi ei kulje virtaa, joten siihen ei siirry energiaa. Johto yhdistää lampun kannat, joten se ohittaa lampun; tämä on oikosulku, jota ei saa tehdä todellisella paristolla, | Paksu johto yhdistää lampun navat, joten varaus kulkee johtoa pitkin lampun ohi. Lampun läpi ei juuri kulje virtaa, joten siihen ei juuri siirry energiaa. Tämä on oikosulku, jota ei saa tehdä todellisella paristolla, | vaikeaselkoinen ja toistava |
| fy6-15/31 | fy6-15/exercises/solutions.md, fy6-15-L1-03 Järkevyys, loppu | joten märin käsin kosketus on hengenvaarallinen. | joten koskettaminen märin käsin on hengenvaarallista. | sanajärjestys ja kongruenssi |
| fy6-15/32 | fy6-15/exercises/solutions.md, fy6-15-L1-04 Järkevyys | jolloin virta on kymmenkertainen. | jolloin virta on vähintään kymmenkertainen. | 'kymmenesosa tai vähemmän' vaatii vähintään |
| fy6-15/13 | fy6-15/lesson.md, Suojausluokat, loppu | Tavallisissa oloissa sen kosketus ei aiheuta vaarallista virtaa. | Tavallisissa oloissa sen jännitteisen osan koskettaminen ei aiheuta vaarallista virtaa. | 'sen kosketus' epäselvä |
| fy6-15/12 | fy6-15/lesson.md, Suojausluokat | enintään $50\,\text{V}$ vaihtojännitteellä tai $120\,\text{V}$ tasajännitteellä, | enintään $50\,\text{V}$:n vaihtojännitteellä tai $120\,\text{V}$:n tasajännitteellä, | genetiivi puuttuu |
| fy6-15/14 | fy6-15/lesson.md, vikavirtasuoja, kuvateksti | Keltaisesta TEST-painikkeesta suojan toiminta kokeillaan säännöllisesti. | Suojan toiminta kokeillaan säännöllisesti painamalla keltaista TEST-painiketta. | ohjeen sanajärjestys ja verbi |
| fy6-13/13 | fy6-13/lesson.md, capacitor-bank (kuvateksti) | koska varattu kondensaattori voi olla vaarallinen vielä irrottamisen jälkeen. | koska ladattu kondensaattori voi olla vaarallinen vielä irrottamisen jälkeen. | termi ladattu; kokonaisvaraus nolla |
| sovella/11 | sovella/solutions.md, fy6-s4 d) Mallivastaus | että kondensaattorin varattu energia poistetaan | että kondensaattoriin varastoitunut energia poistetaan | energia ei ole varattu |
| sovella/10 | sovella/solutions.md, fy6-s4 d) Mallivastaus | Kondensaattori on pariston irrottamisen jälkeen edelleen $300\,\text{V}$:ssa, ja siinä on noin $15\,\text{J}$. Laite ei saa jännitettä pienestä paristosta, vaan kondensaattorista, joka | Kondensaattorin jännite on pariston irrottamisen jälkeen edelleen $300\,\text{V}$, ja kondensaattoriin on varastoitunut noin $15\,\text{J}$ energiaa. Vaarallinen jännite ei ole peräisin pienestä paristosta vaan kondensaattorista, joka | puhekielinen, vajaa; energia mainitsematta |
| koe/12 | koe/solutions.md, fy6-k7 e) Vastaus | yli $120\,\text{V}$:n tasajännitteen kosketus voi ajaa kehon läpi vaarallisen virran, | yli $120\,\text{V}$:n tasajännitteen koskettaminen voi aiheuttaa kehon läpi vaarallisen virran, | käännösmäinen ”ajaa virran” |
| fy6-5/6 | fy6-5/lesson.md, Lintu johdolla | Ihmiselle tilanne ei ole vertailukelpoinen: suurjännitejohtoa | Ihmisen tilannetta ei voi verrata linnun tilanteeseen: suurjännitejohtoa | kömpelö; turvallisuusohje ennallaan |
| fy6-2/10 | fy6-2/lesson.md, Mittari vaikuttaa piiriin; myös kalvot.json resistanssi.notes | Koululaboratoriossa mittaukset tehdään opettajan ohjeistamilla turvallisilla pienjännitelähteillä. | Koululaboratoriossa mittaukset tehdään opettajan ohjeiden mukaan turvallisilla pienjännitelähteillä. | lähteitä ei ohjeisteta |
| fy6-15/11 | fy6-15/lesson.md, Sulake suojaa johtoa, tulppasulake | Tulppasulakkeessa ohut lanka sulaa omasta lämpenemisestään, johdonsuojakatkaisija taas laukeaa ja käännetään takaisin päälle. | Tulppasulakkeessa ohut lanka kuumenee ja sulaa. Johdonsuojakatkaisija taas laukeaa, ja sen voi kääntää takaisin päälle. | 'sulaa lämpenemisestään' kömpelö |
| fy6-15/40 | fy6-15/exercises/solutions.md, fy6-15-L3-04 Vastaus | johto saisi kuumentua vaarallisen kuumaksi, ennen kuin | johto ehtisi kuumeta vaarallisesti, ennen kuin | 'saisi kuumentua kuumaksi' |
| fy6-15/9 | fy6-15/lesson.md, Sulake suojaa johtoa (sama lause: kalvot.json lampo.right[2].p) | johto ja sen liitokset kuumenevat, eriste vaurioituu ja voi syttyä tulipalo. | johto ja sen liitokset kuumenevat ja eriste vaurioituu, ja seurauksena voi olla tulipalo. | luetaan: eriste syttyy tulipalo |
| fy6-15/10 | fy6-15/exit-ticket.json, [0].a | Johto ja liitokset voivat kuumeta, eriste vaurioitua ja syttyä tulipalo. | Johto ja liitokset voivat kuumeta ja eriste vaurioitua, ja seurauksena voi olla tulipalo. | 'syttyä tulipalo' jää irralleen |

## Pienet korjaukset (pilkku, toisto, sananvalinta)

| tunnus | paikka | nyt | ehdotus | miksi |
|---|---|---|---|---|
| fy6-13/35 | fy6-13/lesson.md, Energia on sähkökentässä | joten avattua laitetta ei kosketa ennen kuin kondensaattorit on purettu. | joten avattua laitetta ei kosketa, ennen kuin kondensaattorit on purettu. | pilkku ennen kuin -lauseesta |
| fy6-13/36 | fy6-13/kalvot.json, lapilyonti.notes | Avattua laitetta ei kosketa ennen kuin kondensaattorit on purettu. | Avattua laitetta ei kosketa, ennen kuin kondensaattorit on purettu. | pilkku ennen kuin -lauseesta |
| fy6-15/45 | fy6-15/lesson.md, Turvallinen toiminta | virta katkaistaan ensin, ennen kuin häneen kosketaan, | virta katkaistaan, ennen kuin häneen kosketaan, | ensin + ennen kuin: toisto |
| fy6-15/48 | fy6-15/lesson.md, Kehon läpi kulkeva virta, irrottamiskynnys | kouristaa lihakset niin, ettei otteesta välttämättä pääse irti: | supistaa lihakset niin, ettei otetta välttämättä saa irti: | 'otteesta pääse irti' epäluonteva |
| fy6-15/49 | fy6-15/exercises/exercises.json, fy6-15-L1-07.choices[2].feedback | eikä luokan II hiustenkuivaajaa saa silti käyttää suihkussa. | eikä luokan II hiustenkuivaajaa saa käyttää suihkussa. | 'silti' ilman vastakohtaa |

Rivejä 39.
