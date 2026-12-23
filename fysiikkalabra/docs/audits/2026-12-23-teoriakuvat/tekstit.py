"""Kirjoittaa FY4/TEKSTIT.md ja FY5/TEKSTIT.md: sijoituspaikka, lause, vaihtoteksti (aria-label) ja nimiöt SVG:stä."""
import html, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
INFO = {
 "FY4": [
  ("noste", "fy4-17/lesson.md, ### Neste työntää kappaletta ylöspäin: ensimmäisen kappaleen jälkeen (omistaja fy4-17).",
   "NYT: ”Kun neste on levossa, noste osoittaa pystysuoraan ylös.”\n\nUUSI: ”Kun neste on levossa, noste osoittaa pystysuoraan ylös. Kuvassa näkyvät hydrostaattisen paineen aiheuttamat voimat upotettuun kuutioon.”",
   "Nuolet kuvaavat vain veden aiheuttamaa painetta (ρgh). Ilmanpaine lisäisi jokaiselle pinnalle saman voiman, joka kumoutuu."),
  ("ohitus", "fy4-12/exercises/solutions.md, tehtävä fy4-12-L3-04, Periaate-kohdan jälkeen: <svg data-fig=\"fy4-12/ohitus\"></svg>. Ei tehtävään, koska kuva näyttää vastauksen.",
   "Johdantolausetta ei tarvita (kuva on ratkaisun vaiheessa).", "Alempi piirros on eri mittakaavassa kuin ylempi."),
  ("heitto", "fy4-2/lesson.md, ## Yleinen virhekäsitys (suljettu laatikko): lakipistelauseiden jälkeen; kappale katkaistaan kuvan kohdalta.",
   "NYT: ”Kun ilmanvastus on pieni, kiihtyvyys on koko lennon ajan g = 9,81 m/s² alaspäin. Toinen virhe on …” (yksi kappale)\n\nUUSI: ”Kun ilmanvastus on pieni, kiihtyvyys on koko lennon ajan g = 9,81 m/s² alaspäin, myös lakipisteessä. Kuvaajissa suunta ylös on positiivinen.” → kuva → ”Toinen virhe on …” omaksi kappaleekseen.",
   "v₀ = 10 m/s; hetket huippuhetki ∓ 0,60 s. Nousussa ja laskussa pallo on samalla korkeudella, ja vaakasuuntainen väli on vain selkeyden vuoksi."),
  ("rinne", "fy4-6/lesson.md, ### Kalteva taso: ”Mitä jyrkempi rinne …” -kappaleen ja sen pysähdy-kysymyksen jälkeen, ennen otsikkoa ### Kitka ei aina vastusta liikettä.",
   "NYT: (ei lausetta)\n\nUUSI: ”Kun kappale liukuu rinteessä, liukukitka on liikettä vastaan: ylös liukuessa alas rinnettä ja alas liukuessa ylös rinnettä. Paino ja tukivoima ovat kummassakin samat.”",
   "α = 20°, μ = 0,25. a = g(sin α ± μ cos α) = 5,66 ja 1,05 m/s²; a-nuolten pituudet ovat samassa suhteessa."),
  ("pulkat", "fy4-13/lesson.md, ### Menetelmä kytketyille kappaleille: numeroidun listan jälkeen.",
   "NYT: (ei lausetta)\n\nUUSI: ”Sama menetelmä toimii, kun molemmat kappaleet ovat vaakapinnalla. Kuvassa kitka ja ilmanvastus jätetään huomiotta: vetävä voima kuuluu vain sen kappaleen voimakuvioon, jota vedetään.”",
   "Mallimassat 2,5 ja 1,5 kg, F = 16 N (a = 4,0 m/s², T = 6,0 N); luvut eivät näy kuvassa eivätkä ole minkään tehtävän lukuja."),
 ],
 "FY5": [
  ("tikkaat", "fy5-2/exercises/solutions.md, tehtävä fy5-2-L3-04, Periaate-kohdan jälkeen: <svg data-fig=\"fy5-2/tikkaat\"></svg>.",
   "UUSI: ”Kuvassa on b-kohdan tilanne: tikkaat ovat liukumisen rajalla. a-kohdassa henkilön paino alkaa tikkaiden keskeltä, ja kitka ja seinän tukivoima ovat lyhyemmät.”", "Kuva on liukumisen rajalta (b-kohta, s = 4,575 m), ei a-kohdan keskikohdasta. Kuvan kitkan merkki on F_μ, kuten kurssissa; ratkaisun teksti käyttää kirjainta f, joten merkinnät pitää yhtenäistää liittämisen yhteydessä."),
  ("huojunta", "fy5-14/exercises/solutions.md, tehtävä fy5-14-L3-02, Periaate-kohdan jälkeen.",
   "Johdantolausetta ei tarvita.", "Ei mainitse soitinta, joten loppulukuraportin löydös 1 (kitara/viulu) ei vaikuta kuvaan."),
  ("matkaero", "fy5-12/exercises/solutions.md, tehtävä fy5-12-L3-01, Periaate-kohdan jälkeen.",
   "UUSI: ”Kuvassa polku on 4,0 m kaiuttimien edessä; hiljaisten kohtien lukumäärä ei riipu etäisyydestä.”", "Polun etäisyys 4,0 m on kuvan oma oletus (tehtävä ei anna sitä; lukumäärä 6 ei riipu siitä). "),
  ("tsunami-ranta", "fy5-17/lesson.md, matalan veden aallon kaavan jälkeen olevan data-fig=\"tsunami\" -kuvaajan jälkeen.",
   "NYT: (ei lausetta)\n\nUUSI: ”Kun tsunami tulee matalaan veteen, sen jaksonaika säilyy. Koska λ = vT, aallonpituus lyhenee samassa suhteessa kuin nopeus pienenee.”",
   "Aallonpituudet ovat mittakaavassa, syvyydet ja korkeudet eivät. Aallonkorkeuden kasvu on kaaviomainen (Greenin lain suunta, h^(-1/4)). Matalin syvyys on 40 m, ei 50 m, jotta kuva ei anna erään fy5-17:n tehtävän vastausta."),
  ("pulssit", "fy5-17/exercises/solutions.md, tehtävä fy5-17-L2-03, Periaate-kohdan jälkeen.",
   "Johdantolausetta ei tarvita.", "Kuva näyttää 260 µs eikä pyöristettyä pulssitaajuutta, joten loppulukuraportin löydös 2 (3,9 vs. 3,8 kHz) ei vaikuta siihen."),
 ],
}
for c, rows in INFO.items():
    out = [f"# {c}: teoriakuvien luonnokset (2026-12-23)", "", "Ei liitetty sivuille. Opettajan hyväksyntä puuttuu. Kontaktiarkki: `kontaktiarkki-" + c + ".png`; piirtokoodi `draw.py`.", ""]
    for i, (name, place, sentence, note) in enumerate(rows, 1):
        svg = (HERE / c / f"{name}.svg").read_text()
        alt = html.unescape(re.search(r'aria-label="([^"]*)"', svg).group(1))
        labels = list(dict.fromkeys(html.unescape(x) for x in re.findall(r'class="fig-tex"[^>]*>(?:<span[^>]*>)?(\$.*?\$)', svg)))
        out += [f"## {c}-{i} {name}", "", f"**Paikka:** {place}", "", "**Johdantolause:**", "", sentence, "", f"**Vaihtoteksti:** {alt}", "",
                "**Nimiöt:** " + " · ".join(labels), "", f"**Huom:** {note}", "", f"Kaappaukset: `{name}-360.png`, `{name}-1280.png`.", ""]
    (HERE / c / "TEKSTIT.md").write_text("\n".join(out))
