"""Kirjoittaa FY6–FY8:n TEKSTIT.md: paikka, johdantolause (NYT → UUSI), vaihtoteksti (aria-label) ja nimiöt SVG:stä. `python FY6/tekstit.py`."""
import html, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
NONE = "Johdantolausetta ei tarvita."
def new(now, uusi): return f"NYT: {now}\n\nUUSI: ”{uusi}”"

INFO = {
 "FY6": [
  ("ominaiskayrat", "fy6-4/lesson.md, ## Kaava: Vastusten kokonaisresistanssi: sarjaankytkennän jännitteiden summaa (U = U₁ + U₂) käsittelevän kappaleen jälkeen (ei lukuun 3, koska sarjaankytkentä opetetaan vasta luvussa 4).",
   new("(ei lausetta)", "Kun $20\\,\\Omega$:n vastus ja lamppu kytketään sarjaan $5{,}0\\,\\text{V}$:n lähteeseen, niiden läpi kulkee sama virta, ja ominaiskäyriltä sillä virralla luetut jännitteet ovat yhteensä $5{,}0\\,\\text{V}$."),
   "Lampun käyrä on sama kuin luvun kuvassa `curves`; vastus on 20 Ω (luvun kuvassa 10 Ω), jotta lampun ja vastuksen jännitteet erottuvat. Kokeen arvot ovat eri (18 Ω, 6,0 V). I = 0,178 A, U_R = 3,56 V, U_L = 1,44 V."),
  ("kolme-varausta", "fy6-10/lesson.md, ### Usean varauksen voimat: kappaleen ”… vähennetään toisistaan.” jälkeen, ennen pysähdy-kysymystä.",
   new("(ei lausetta; nykyinen sääntölause säilyy ennallaan)",
       "Kuvassa keskimmäiseen varaukseen vaikuttavat voimat ovat ylemmässä tilanteessa vastakkaissuuntaiset ja alemmassa samansuuntaiset."),
   "Välit ovat yhtä suuret ja ulommat varaukset 2q ja q, joten F1 : F2 = 2 : 1 (Coulombin laki)."),
  ("lataus", "fy6-9/lesson.md, ### Miksi lataus hidastuu lopussa: kappaleen jälkeen.",
   new("(ei lausetta)", "Kuvassa on tämän piirimallin lataus ilman ohjauselektroniikkaa, kun $R + R_\\text{s} = 0{,}50\\,\\Omega$ ja akun lähdejännite kasvaa tasaisesti siirtyneen varauksen mukana."),
   "Luvun piirin arvot: U_lat = 4,5 V, R + R_s = 0,50 Ω, E 3,40 → 4,20 V, 2,0 Ah. Oletus E = 3,40 V + 0,40 V/Ah · q antaa I = 2,2 A·e^(−0,8 t/h) ja latausajan 1,62 h. E:n keskiarvo varauksen suhteen on 3,8 V; tasoa ei ole piirretty, koska aika-akselilla keskiarvo olisi eri. Loppulukuraportin löydös 2 (lause 3,8 V:sta) on tekstiasia."),
  ("liitos", "fy6-16/lesson.md, ### Johdon ja liitoksen lämpeneminen: jälkimmäisen kappaleen (”Vielä vaarallisempi …”) jälkeen.",
   new("(ei lausetta)", "Kuvassa näkyy, mihin lämpenemisteho kummassakin tapauksessa kohdistuu."),
   "Vain fysiikka; ei uusia turvaohjeita. Arvot luvusta: 0,57 Ω · (10 A)² = 57 W ja 0,10 Ω · (10 A)² = 10 W."),
 ],
 "FY7": [
  ("induktio", "fy7-6/lesson.md, ### Induktiovirran suunta kolmessa vaiheessa: kappaleen ”Tulos sopii voimaan …” jälkeen.", NONE,
   "Suunnat tarkistettu erikseen: B sisään (−z), tanko liikkuu +x, v × B = +y eli virta tangossa ylös ja silmukassa vastapäivään; induktiovirran kenttä silmukassa ulos; F = I L × B osoittaa −x."),
  ("polarisaattorit", "Teoriaversio: fy7-15/lesson.md, ### Kaksi polarisaattoria: kuvan `sheets` jälkeen.",
   new("(ei lausetta)", "Kuvassa keskimmäinen kalvo on vinossa, ja jokaisen kalvon jälkeen sähkökenttä värähtelee kalvon läpäisysuuntaan."),
   "Ei kulmaa eikä kahden viimeisen kalvon osuuksia: 45° ja 1/8 ovat tehtävän fy7-15-L3-04 vastaus, ja 30°:n osuus 3/32 antaisi tehtävän fy7-15-L3-01 vastauksen."),
  ("polarisaattorit-ratkaisu", "fy7-15/exercises/solutions.md, tehtävä fy7-15-L3-04, Vastaus-kohdan jälkeen.", NONE,
   "Sama kuva 45°:n kalvolla ja osuuksilla 1/2, 1/4, 1/8; vain ratkaisuun."),
  ("kuitu", "fy7-12/exercises/solutions.md, tehtävä fy7-12-L3-05, Periaate-kohdan jälkeen.", NONE,
   "Periaatekuva: ydin suurennettu (R = 6a), joten α ei ole tehtävän rajakulma. Merkinnät O, R − a, R + a ja α ovat ratkaisun; pisteet T ja P ovat uusia. Myöskään piirretty kulma ei ole mittakaavassa (lukee kuvassa)."),
  ("syklotroni", "fy7-2/lesson.md, ## Hiukkaskiihdytin: valokuvan (Berkeley 1939) jälkeen.",
   new("(ei lausetta)", "Syklotronissa hiukkanen kiertää kahden D-elektrodin sisällä magneettikentässä, ja raon sähkökenttä kiihdyttää sitä kahdesti kierroksella."),
   "Positiivinen hiukkanen, B ulos: v × B kääntää myötäpäivään; raossa ylhäällä liike ja E oikealle. Säteet r_n = r_1·√n (sama energialisä joka ylityksellä, ei suhteellisuusteoriaa)."),
  ("ilmakiila", "fy7-14/exercises/exercises.json, tehtävä fy7-14-L3-05: tehtävänannon kuvaksi (\"figure\": \"fy7-14/ilmakiila\").", NONE,
   "Aallon kääntymistä ei merkitä (a-kohdan vastaus). Heijastuneet säteet on piirretty vähän tulevan säteen viereen; valo tulee kohtisuorasti."),
 ],
 "FY8": [
  ("pysaytys", "fy8-1/lesson.md, ### Liike-energian mittaaminen: pysäytysjännite: kappaleen jälkeen, ennen pysähdy-kysymystä.",
   new("(ei lausetta)", "Kuvassa on valokennon kytkentä ja periaatekuvaaja virrasta jännitteen funktiona samataajuisella valolla kahdella valoteholla."),
   "Käyrien muoto on kaaviomainen; kirkkaamman valon virta on kaksinkertainen ja −U_s sama."),
  ("vuorovaikutukset", "fy8-12/lesson.md, ### Fotonin kolme vuorovaikutusta aineessa: taulukon jälkeen.",
   new("(ei lausetta)", "Kuvassa näkyy, mitä kussakin vuorovaikutuksessa tulee sisään ja mitä lähtee ulos."),
   "Periaatekuva; liikemäärän säilyminen näkyy Comptonissa ja parinmuodostuksessa hiukkasten suunnissa. Parinmuodostus tapahtuu ytimen lähellä."),
  ("suorat", "koe/solutions.md, fy8-k2: c-kohdan lopussa ennen d-kohtaa (c:n suorat, d:n akselikohdat).", NONE,
   "Suorat ratkaisun pisteiden kautta; kumpikin mahtuu virhepalkkeihin. Leikkaukset −0,32 V ja +0,11 V. Sama kuva tukee loppulukuraportin löydöstä 3 (origo mahtuu väliin); pisteohjetta ei muuteta tässä. OPETTAJAN PÄÄTETTÄVÄ: d-kohdan mallivastaus selittää poikkeaman vain systemaattisella virheellä, vaikka kuvan mukaan origo mahtuu epävarmuuteen."),
  ("liikemaarat", "fy8-4/exercises/solutions.md, tehtävä fy8-4-L3-05, b-kohta.", NONE,
   "Mittakaavassa (30 kuvayksikköä / 10⁻²⁴ kg·m/s). p_e = 15,7·10⁻²⁴ = 1,57·10⁻²³, ratkaisun vastaus."),
  ("gm-putki", "sovella/tasks.json, tehtävä fy8-s3, b-kohta (kuva tehtävänantoon).", NONE,
   "Kuva näytetään vasta b-kohdan yhteydessä, koska se paljastaa a-kohdan päätelmän. Periaatekuva; d:n arvoa (b-kohdan vastaus) ei näytetä eikä d ole mittakaavassa."),
 ],
}
for c, rows in INFO.items():
    out = [f"# {c}: teoriakuvien luonnokset (2026-12-23)", "",
           f"Ei liitetty sivuille. Opettajan hyväksyntä puuttuu. Kontaktiarkki: `kontaktiarkki-{c}.png`; piirtokoodi `draw.py`.", ""]
    for i, (name, place, sentence, note) in enumerate(rows, 1):
        svg = (ROOT / c / f"{name}.svg").read_text()
        alt = html.unescape(re.search(r'aria-label="([^"]*)"', svg).group(1))
        labels = list(dict.fromkeys(html.unescape(x) for x in re.findall(r'class="fig-tex"[^>]*>(?:<span[^>]*>)?(\$.*?\$)', svg)))
        out += [f"## {c}-{i} {name}", "", f"**Paikka:** {place}", "", "**Johdantolause:**", "", sentence, "", f"**Vaihtoteksti:** {alt}", "",
                "**Nimiöt:** " + " · ".join(labels), "", f"**Huom:** {note}", "", f"Kaappaukset: `{name}-360.png`, `{name}-1280.png`.", ""]
    (ROOT / c / "TEKSTIT.md").write_text("\n".join(out))
