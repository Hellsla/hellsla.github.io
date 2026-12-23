VERDICT: PASS
CONTENT-HASH: 62e845ff956f6783

Kierros 1. Pankki (28 tehtävää, fi, fi-easy, en) on tasoiltaan sopiva: taso 1 (p-1…p-18) on yhden kaavan, kuvaajan luvun tai käsitteen rutiinia alle kahdessa minuutissa, taso 2 (p-19…p-28) vaatii usean vaiheen (kuvaajan luku + Coulombin laki, energiaperiaate, kapasitanssi + permittiivisyys, askeljännite, latausenergia -> kantama) tai perustellun päättelyn (p-26…p-28). Aiheet (varaus, kenttä, potentiaali, kondensaattori, LED, sähköturvallisuus) jakautuvat hyvin. Virhearvot ovat tyypillisiä ja täsmällisiä (yksikkö, 1/2 puuttuu, neliö puuttuu, A vs. sivu, erotus vs. summa); lukuarvot ja virhearvot tarkistettu (p-1, 9, 12, 19, 20, 21, 22, 23, 24). Palautteet nimeävät virheen ja opettavat. fi-easy on lyhytlauseista ja tasoltaan sama, en luonteva; vastaukset, oikeat vaihtoehdot ja virhearvot ovat kolmessa kielessä samat.

## Blocking
- Ei ole.

## Polish
- p-3 ja p-19 käyttävät samaa kuvaa (fy6-10/check-graph), samoin p-8 ja p-26 (ex-vgraph); toista kuvaa kannattaisi vaihtaa tai lukukohtaa muuttaa.
- p-15: väärä vaihtoehto "rikki ... jotenkin" paljastaa itsensä sanalla "jotenkin"; muotoile uskottavammaksi ("LEDin johdot oikosulkeutuivat").
- p-28: oikea vaihtoehto on selvästi tiedeäänisin ("kondensaattori ... energia ... lyhyt"), ja vaihtoehto 4 on ilmeisen absurdi; lisää uskottava harhakäsitys (esim. "ilma eristää, joten vain osa virrasta kulkee").
- p-15, p-18, p-19: teksti antaa jo kuvan lukuarvot tai tulkinnan, joten kuva ei ole välttämätön; jätä arvot kuvaan.
- Taso 2: p-26, p-27, p-28 ovat kaikki käsitteellisiä valintoja; yksi niistä voisi sisältää luvun.
- p-13 virhepalaute 2: "verrannollinen luvun 1/d ... kanssa" on kömpelö; "verrannollinen suureeseen 1/d".

Kierros 2. Muutokset tarkistettu kolmessa kielessä (fi, fi-easy, en). p-21: sijoitus 2,125 nF ja 25,5 nC täsmäävät nyt ratkaisussa, ja järkevyysrivi on selkeämpi; opetus ehjä. p-27: "täyttää välin kokonaan" poistaa epäselvyyden eristeen paikasta ja johtaa silti vasta päättelyyn (jännite pienenee), ei paljasta vastausta; ratkaisun "3,0 · C" on selkeämpi kuin "3,0 C". p-26: "proton" korjattu muotoon "protoni" (fi, fi-easy). fi-easy ja en vastaavat fi-versiota sisällöltään, vastaukset ja virhearvot samat. Ei uusia Blocking-löydöksiä; kierroksen 1 Polish-kohdat jäävät valinnaisiksi.

Kierros 3. Ainoa muutos kierroksen 2 jälkeen: p-19:n ratkaisussa N·m² -> N \cdot m² kolmessa kielessä (vain yksikön merkintä). Muuta ei ole muuttunut, tehtävät, vaihtoehdot ja palautteet ennallaan. PASS.

Delta 2026-12-23 (S1/F1). Tarkistettu p-24:n ratkaisun viimeinen virke (git diff origin/main), muu pankki ennallaan. Virke on ymmärrettävä, ja suunta on korjattu ("lähestytään" -> "poistutaan"), joten se ei enää kehota menemään johdon lähelle. Vaarallista väärinluentaa ei jää: sekä pienet askeleet että tasajalkaa hyppääminen pitävät jalkojen välisen jännitteen pienenä. Ydinsanoma on sama kuin en- ja fi-easy-versioissa. Polish: fi mainitsee myös hyppimisen, muut eivät; "tasajalkaa" ja "jalat yhdessä" toistavat osin samaa. Ei Blocking-löydöksiä.
