VERDICT: PASS
CONTENT-HASH: b94f961ff347095e

# Tieteellinen auditointi: fy14-iron-curtain (en), kierros 1

Tila: audit (täysi arvio), ei portin raportti. Hash `units.py hash fy14-iron-curtain --lang en` alussa ja lopussa sama. Paketin deterministinen tarkistus: `sovella/tasks.json` puuttuu, eli yksiköllä ei ole Sovella-tehtäväsarjaa; arvioitu unit.md, inquiry.json ja teacher.md.

## Blocking
Ei löydetty (ei Critical- eikä Major-havaintoja).

## Polish (Minor)
- [Minor, B] `inquiry.json` thomson-data, `text`: "In Moscow in 1969 the scattered light from T-3 had a width of about $100\ \text{nm}$." Lause esittää mallista johdetun arvon mitattuna. Sen `source_note` kertoo, ettei arvo ole paperista. Lisäksi Nature-artikkelin laukausten lämpötilat olivat $0{,}1$–$1\ \text{keV}$, mikä vastaa omalla laskullani noin $32$–$102\ \text{nm}$:n leveyttä. Korjaus: "For a shot at the temperature the team reported, the scattered light would have a width of about $100\ \text{nm}$."
- [Minor, C/B] unit.md, Source B: "the magnetic method measures the *total* energy of the electrons". Diamagneettinen mittaus antaa plasman hiukkasten (elektronit ja ionit) kokonaisenergian kohtisuoraan kenttää vastaan. Väite ei synnytä väärää kuvaa karkaavien elektronien argumentista. Korjausehdotus: "the total energy of the plasma particles".
- [Minor] kev-kelvin, ratkaisun Answer: "or about $12$ million". Jos toleranssi $0{,}02$ on suhteellinen, syöte $12$ poikkeaa $3{,}4\ \%$ ja hylätään, vaikka ratkaisu tarjoaa sen. Korjaus: poista "or about 12 million" tai kirjoita "about ten million, as the sources say".

## Checked
Kaikki uudelleen laskettu omalla skriptillä (CODATA-vakiot), ja tulokset on verrattu rinnakkain:
- Thomson-leveys (epäkoherentti, 90°, epärelativistinen Gauss, FWHM $=\lambda_0\sqrt2\sqrt{8\ln2\,k_\text{B}T/m_ec^2}$): $0{,}10/0{,}40/1{,}6\ \text{keV}$ antaa $32{,}3/64{,}7/129{,}4\ \text{nm}$, ja taulukossa on $32/65/129$. Arvo $1\ \text{keV}$ antaa $102\ \text{nm}$, joten leveys $100\ \text{nm}$ vastaa $0{,}96\ \text{keV}$:ää. Pätevyysehto täyttyy: $\alpha = 1/(k\lambda_D)\approx 0{,}0015$ arvoilla $n = 2\cdot10^{19}\ \text{m}^{-3}$ ja $T_e = 1\ \text{keV}$.
- kev-kelvin: $11{,}60$ (pyöristetyillä vakioilla) tai $11{,}605$ (tarkoilla) miljoonaa K. Väärien vastausten arvot $0{,}0116$ ja $11\,600\,000$ täsmäävät, kuten myös vihjeet.
- teacher.md: $1\ \text{eV}\approx 11\,600\ \text{K}$, $\sqrt{2k_\text{B}T/m_e} = 1{,}88\cdot10^7\ \text{m/s}$ ja $6{,}3\ \%$ valonnopeudesta.
- Thomson-kuva: FWHM:t ovat $80$ ja $160\ \text{px}$ (kaksinkertainen, kuten aria-label sanoo), käyrien alat ovat yhtä suuret (sama tiheys) ja keskikohta on $694\ \text{nm}$:ssä.
- Kaikki valintatehtävät (pred-verify, pred-thomson, doubt, thomson-data, find-error, check-1…3): kussakin on täsmälleen yksi oikea vaihtoehto, harhautukset ovat aidosti vääriä ja palautteen fysiikka on oikein. Check-2:n "√T" on oikein, samoin check-1:n ero satunnaisen ja systemaattisen virheen välillä (guardrails r. 45).
- Lajittelutehtävän seitsemän kohtaa on luokiteltu johdonmukaisesti avainajatuksen kanssa.
- Historialliset luvut (10 ms, "ten times better", 88 laukausta, päivämäärät) on tarkistettu vain paketin lähdeluetteloa vasten, koska Wikipedia ja ITER eivät vastanneet (403). Virhettä ei oletettu.

## Scores
- 1 Physics and mathematical correctness: 4
- 4 Exercise quality (fysiikka): 4
- 6 Experimental reasoning (mallit ja epävarmuus): 4. Mallidata on merkitty, mutta yksi lause esittää sen mitattuna, eikä epävarmuutta käsitellä.
