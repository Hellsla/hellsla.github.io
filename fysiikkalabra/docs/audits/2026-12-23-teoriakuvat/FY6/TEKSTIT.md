# FY6: teoriakuvien luonnokset (2026-12-23)

Ei liitetty sivuille. Opettajan hyväksyntä puuttuu. Kontaktiarkki: `kontaktiarkki-FY6.png`; piirtokoodi `draw.py`.

## FY6-1 ominaiskayrat

**Paikka:** fy6-4/lesson.md, ## Kaava: Vastusten kokonaisresistanssi: sarjaankytkennän jännitteiden summaa (U = U₁ + U₂) käsittelevän kappaleen jälkeen (ei lukuun 3, koska sarjaankytkentä opetetaan vasta luvussa 4).

**Johdantolause:**

NYT: (ei lausetta)

UUSI: ”Kun $20\,\Omega$:n vastus ja lamppu kytketään sarjaan $5{,}0\,\text{V}$:n lähteeseen, niiden läpi kulkee sama virta, ja ominaiskäyriltä sillä virralla luetut jännitteet ovat yhteensä $5{,}0\,\text{V}$.”

**Vaihtoteksti:** Kuvaaja mittakaavassa: jännite U voltteina virran I funktiona ampeereina. Vastuksen (20 ohmia) ominaiskäyrä on origon kautta kulkeva suora ja hehkulampun ominaiskäyrä kaareva. Sarjaan kytkettyjen vastuksen ja lampun läpi kulkee sama virta, noin 0,18 ampeeria, joka on merkitty pystysuoralla katkoviivalla. Sen kohdalta luetaan lampun jännite noin 1,4 volttia ja vastuksen jännite noin 3,6 volttia. Oikealla nämä kaksi jännitettä on pinottu päällekkäin: yhteensä 5,0 volttia eli lähteen jännite.

**Nimiöt:** $0{,}1$ · $0{,}2$ · $0{,}3$ · $1$ · $2$ · $3$ · $4$ · $5$ · $6$ · $0$ · $I\ (\text{A})$ · $U\ (\text{V})$ · $\text{lähde}\ 5{,}0\,\text{V}$ · $\text{vastus}$ · $\text{lamppu}$ · $I \approx 0{,}18\,\text{A}$ · $U_\text{L}$ · $1{,}4\,\text{V}$ · $U_R$ · $3{,}6\,\text{V}$ · $U_R + U_\text{L}$ · $\text{sarjassa}$

**Huom:** Lampun käyrä on sama kuin luvun kuvassa `curves`; vastus on 20 Ω (luvun kuvassa 10 Ω), jotta lampun ja vastuksen jännitteet erottuvat. Kokeen arvot ovat eri (18 Ω, 6,0 V). I = 0,178 A, U_R = 3,56 V, U_L = 1,44 V.

Kaappaukset: `ominaiskayrat-360.png`, `ominaiskayrat-1280.png`.

## FY6-2 kolme-varausta

**Paikka:** fy6-10/lesson.md, ### Usean varauksen voimat: kappaleen ”… vähennetään toisistaan.” jälkeen, ennen pysähdy-kysymystä.

**Johdantolause:**

NYT: (ei lausetta; nykyinen sääntölause säilyy ennallaan)

UUSI: ”Kuvassa keskimmäiseen varaukseen vaikuttavat voimat ovat ylemmässä tilanteessa vastakkaissuuntaiset ja alemmassa samansuuntaiset.”

**Vaihtoteksti:** Kaksi tilannetta, voimanuolet mittakaavassa. Kummassakin kolme varausta on suoralla yhtä etäällä toisistaan: vasemmalla +2q, keskellä tarkasteltava varaus +q ja oikealla kolmas varaus. Voimanuolet alkavat keskimmäisestä varauksesta. Ylemmässä kolmas varaus on +q: vasemman varauksen voima F1 osoittaa oikealle ja oikean voima F2 vasemmalle. F1 on kaksi kertaa niin pitkä kuin F2. Alemmassa kolmas varaus on −q: molemmat voimat osoittavat oikealle. Kummankin tilanteen alla sama varaus on piirretty uudelleen ja siihen summavoima F, joka osoittaa oikealle: ylemmässä se on yhtä pitkä kuin F2, alemmassa voimien pituuksien summa.

**Nimiöt:** $\text{Vastakkaiset voimat}$ · $+2q$ · $+q$ · $\overline{F}_1$ · $\overline{F}_2$ · $\overline{F}$ · $\text{Samansuuntaiset voimat}$ · $-q$

**Huom:** Välit ovat yhtä suuret ja ulommat varaukset 2q ja q, joten F1 : F2 = 2 : 1 (Coulombin laki).

Kaappaukset: `kolme-varausta-360.png`, `kolme-varausta-1280.png`.

## FY6-3 lataus

**Paikka:** fy6-9/lesson.md, ### Miksi lataus hidastuu lopussa: kappaleen jälkeen.

**Johdantolause:**

NYT: (ei lausetta)

UUSI: ”Kuvassa on tämän piirimallin lataus ilman ohjauselektroniikkaa, kun $R + R_\text{s} = 0{,}50\,\Omega$ ja akun lähdejännite kasvaa tasaisesti siirtyneen varauksen mukana.”

**Vaihtoteksti:** Kaksi kuvaajaa mittakaavassa, yhteinen aika-akseli tunteina; yksinkertaistettu piirimalli ilman ohjauselektroniikkaa. Ylempi: laturin jännite 4,5 volttia on vaakaviiva. Akun lähdejännite E kasvaa 3,40 voltista 4,20 volttiin yhä hitaammin noin 1,6 tunnin aikana. Viivojen väli eli virtaa ajava jännite pienenee 1,1 voltista 0,3 volttiin. Alempi: latausvirta I pienenee samalla 2,2 ampeerista 0,6 ampeeriin.

**Nimiöt:** $0{,}5$ · $1{,}0$ · $1{,}5$ · $3{,}5$ · $4{,}0$ · $4{,}5$ · $t\ (\text{h})$ · $U\ (\text{V})$ · $3{,}0$ · $U_\text{lat} - E$ · $U_\text{lat} = 4{,}5\,\text{V}$ · $\text{akun lähdejännite}\ E$ · $3{,}40\,\text{V}$ · $4{,}20\,\text{V}$ · $1$ · $2$ · $0$ · $I\ (\text{A})$ · $2{,}2\,\text{A}$ · $0{,}6\,\text{A}$ · $\text{latausvirta}\ I$

**Huom:** Luvun piirin arvot: U_lat = 4,5 V, R + R_s = 0,50 Ω, E 3,40 → 4,20 V, 2,0 Ah. Oletus E = 3,40 V + 0,40 V/Ah · q antaa I = 2,2 A·e^(−0,8 t/h) ja latausajan 1,62 h. E:n keskiarvo varauksen suhteen on 3,8 V; tasoa ei ole piirretty, koska aika-akselilla keskiarvo olisi eri. Loppulukuraportin löydös 2 (lause 3,8 V:sta) on tekstiasia.

Kaappaukset: `lataus-360.png`, `lataus-1280.png`.

## FY6-4 liitos

**Paikka:** fy6-16/lesson.md, ### Johdon ja liitoksen lämpeneminen: jälkimmäisen kappaleen (”Vielä vaarallisempi …”) jälkeen.

**Johdantolause:**

NYT: (ei lausetta)

UUSI: ”Kuvassa näkyy, mihin lämpenemisteho kummassakin tapauksessa kohdistuu.”

**Vaihtoteksti:** Kaksi periaatekuvaa, ei mittakaavassa. Molemmissa virta on 10 ampeeria. Ylempi: kelalle kierretty 25 metrin jatkojohto, jonka johtimien resistanssi on 0,57 ohmia. Johtoon tuleva teho 57 wattia jakautuu koko pituudelle. Alempi: pistorasian löystynyt liitos, jonka kosketusresistanssi on 0,10 ohmia. Teho on vain 10 wattia, mutta se keskittyy herneen kokoiseen kosketuskohtaan.

**Nimiöt:** $\text{Kelalla oleva jatkojohto}$ · $25\,\text{m},\ R = 0{,}57\,\Omega$ · $I = 10\,\text{A}$ · $P = R I^2$ · $P \approx 57\,\text{W}$ · $\text{koko 25 m:n matkalle}$ · $\text{Löystynyt liitos}$ · $R_\text{k} = 0{,}10\,\Omega$ · $P = R_\text{k} I^2$ · $P = 10\,\text{W}$ · $\text{herneen kokoinen kohta}$

**Huom:** Vain fysiikka; ei uusia turvaohjeita. Arvot luvusta: 0,57 Ω · (10 A)² = 57 W ja 0,10 Ω · (10 A)² = 10 W.

Kaappaukset: `liitos-360.png`, `liitos-1280.png`.
