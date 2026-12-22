/* Tutkintakansio (Kiviruukki CSI, B3). Vain selaimessa: ei verkkopyyntöjä, ei evästeitä, ei seurantaa.
   Tallennus: localStorage-avaimet csi:v, csi:taulu, csi:paivakirja:<luku>. Kaikki tallennus try/catch: sivu toimii myös ilman. */
(function () {
  "use strict";
  var FORMAT = "ruukkilabra-csi", VERSION = 1, MAXFILE = 2000000, MAXROWS = 300, MAXENTRIES = 500;
  var LUVUT = [["csi01", "CSI.01"], ["csi03", "CSI.03"], ["csi07", "CSI.07"], ["csi09", "CSI.09"], ["muu", "Muu"]];
  var HYP = [["H1", "tahallinen varkaus"], ["H2", "sabotaasi"], ["H3", "onnettomuus ja myöhempi siirtäminen"],
             ["H4", "tekninen vika ja väärinkäsitys"], ["H5", "usean tapahtuman yhdistelmä"]];
  var DEP = [["", "valitse"], ["riippumaton", "riippumaton"], ["jaettu", "jaettu lähde"], ["sama", "sama tapahtuma"]];
  /* Todisteluettelo: aineisto-oppaan (B2) kohta 6. Ei tuloksia. m = merkinnän paikka kartalla [x,y], t = löytöpaikan piste. */
  var EV = [
    ["EV-01", "Kaksi mustaa raidallista jälkeä lattialla vaunun paikan B edessä; kuvat mittakaavasauvalla; lattian korkeusprofiili; vaunun punnitus ilman laitetta", "valokuvat 07:25; mittaukset 07:50", "FY: mekaniikka (CSI.02)", "jälkien pituus ja leveys valokuvasta; kaltevuus; massa; vierintä- ja liukukitka vertailuvaunulla (EV-02)", [310, 165], [718, 330]],
    ["EV-02", "Vertailuvaunu VV-1 (sama malli, kouluvarastosta) ja siihen liittyvä vertailukokeiden ohjeistus", "ei rikospaikalta; vertailu", "FY: mekaniikka", "vierintävastus ja liukukitka jousivaa'alla, videoanalyysi jarrutusmatkasta ja nopeudesta", null, null],
    ["EV-03", "Laitteen telemetriatiedosto (CSV): lämpötilat, kosteus, hiilidioksidi, akun jännite, ulkoisen virran tila, kuorma; laitteen tapahtumaloki", "palvelimen tallenne; tiedosto kopioitu 08:05", "FY: lämpö ja sähkö (CSI.03)", "lämpötilahistorian muoto, mallin sovitus, akun energia ja kesto, ajoitukset (aika on laitteen oma kello)", null, null],
    ["EV-04", "Laitteen mikrofonilokit: äänitaso 10 s välein, spektripiikit, lyhyet leikkeet yli 70 dB:n tapahtumista ja ääniaineiston spektrogrammit", "palvelimen tallenne", "FY: akustiikka (CSI.04)", "taajuus, taso, kesto, spektrogrammi; vertailu luokan omiin referenssiäänityksiin; kellon synkronointi tunnetuilla äänilähteillä", null, null],
    ["EV-05", "Kylmälaukku (20 L), kaksi jäähdytyselementtiä, viisi ruiskua", "laukku Leenan avaamana, kuvat 07:30", "FY: lämpö (CSI.03)", "jäähdytyselementin sulamislämpö kalorimetrialla, laukun lämmönsiirtokerroin (vertailulaukku VL-1, vertailuelementti VE-1)", [390, 165], [770, 340]],
    ["EV-06", "Infrapunakuva vaunusta ja kylmälaukusta pe 07:24", "kuva-aineisto", "FY: lämpökuvaus (CSI.03/05)", "pintalämpötilat, emissiviteetin vaikutus", [470, 165], [785, 322]],
    ["EV-07", "Valokuvat jäljistä ja tuuletinkaapin kolhusta mittakaavasauvalla, kuvattu vinosti", "valokuvat 07:25", "FY: optiikka ja kuva-analyysi (CSI.05)", "mittakaava, perspektiivikorjaus, pituuksien epävarmuus", [550, 165], [860, 330]],
    ["EV-08", "Kolme valkoista jauhetta J1 (vaunun alahyllyltä, paperikupista), J2 (lattialta kaapin edestä), J3 (kaapin hyllyltä, avattu rasia)", "numeroidut purkit 07:55", "KE: tunnistus (CSI.06)", "liukoisuus, pH, johtavuus, tunnistusreaktiot, systemaattinen analyysi; vertailuaineet A–G", [630, 165], [795, 350]],
    ["EV-09", "Kirkas neste N1 nimeämättömässä 100 mL:n pullossa vaunun hyllyllä", "pullo 07:55", "KE: tunnistus, FY: optiikka (CSI.06, CSI.05)", "pH, johtavuus, tiheys, taitekerroin; vertailusarja", [710, 165], [778, 318]],
    ["EV-10", "Kalibrointiliuospullo KAL-B (tähde), sinisen nesteen tahra vaunun alahyllyllä (pyyhkäisy), valmistusohjekortti nimellispitoisuuksineen, tuore vertailuliuos KAL-0", "pullo ja tahranäyte 07:55", "KE: spektrofotometria (CSI.08)", "absorbanssi 630 nm:ssä, Beer–Lambert, kalibrointisuora, pitoisuus, johtavuus", [350, 232], [800, 336]],
    ["EV-11", "Vesinäyte S-1 (puro, torstaina otettu) ja laitteen lukema sille; Leenan käsimittarin lukema", "näyte 07:55; laitteen loki", "KE: johtavuus ja kalibrointi (CSI.08)", "johtavuus eri mittareilla; kalibrointisuora; epävarmuus", null, null],
    ["EV-12", "Lokikirjan sivu (jäljennös) viidestä merkinnästä sekä kuusi kynää K1–K6: kaksi kynäkupista, yksi per Venla, Leena, Helmi ja Oskari (oma kynä)", "jäljennös ja kynät 08:00", "KE: kromatografia (CSI.07)", "paperikromatografia: Rf-arvot, komponenttien määrä, toistettavuus", null, null],
    ["EV-13", "Viisi ruiskua V1–V5 (20 mL liuosta/ruisku; hiivapullot), vertailupullo V0 (jääkaapissa torstaista); ruiskujen kuva 07:30; pullojen nesteet", "kuvat ja V4-näyte 07:55", "BI: hiivan kaasuntuotanto (CSI.11), KE: pH, johtavuus, spektrofotometria", "ruiskun tilavuus, kaasuntuotanto lämpötilan funktiona (luokan oma mittaus 5/12/21/30 °C), pH, johtavuus, väri", [430, 232], [772, 346]],
    ["EV-14", "Tuntematon biologinen näyte B-1: samea suspensio kaapin hyllyllä, ei etikettiä", "putki 07:55", "BI: mikroskopia (CSI.09/11)", "solun koko, muoto, jakautuminen; vertailu tuoreeseen hiivaan R-H", [510, 232], [850, 300]],
    ["EV-15", "Teippinäytteet T1 (vaunun kahva), T2 (kylmälaukun kannen sisäreuna), T3 (vaunun yläpehmuste), T4 (lattia kaapin edessä): kuidut ja pienet hiukkaset", "teipit kalvolla 08:05", "BI: kuidut ja kasvinosat (CSI.09)", "kuitujen laji ja halkaisija (µm), lukumäärät, tilastollinen vertailu vertailukuituihin R-F1–R-F6", [590, 232], [812, 352]],
    ["EV-16", "Samat teippinäytteet T1–T4: siitepöly ja kasvinosat", "sama", "BI: siitepöly ja ekologia (CSI.11)", "siitepölytyypit, halkaisija (µm), lukumäärä per cm², edustavuus, kontaminaatio; vertailu R-P1–R-P3", null, null],
    ["EV-17", "Pyyhkäisynäytteet D1 (vaunun kahva), D2 (kylmälaukun kannen sisäreuna), D3 (tuuletinkaapin kolhun reuna), D4 (negatiivinen kontrolli); kuuden kuvitteellisen henkilön viiteprofiilit", "keinotekoisia: annetaan taulukkona/geelikuvana", "BI: DNA (CSI.10)", "keinotekoisten lokusten alleelit, elektroforeesin periaate, seosten tulkinta, satunnaisvastaavuus, väärä positiivinen", [670, 232], [832, 362]]
  ];
  var K_V = "csi:v", K_T = "csi:taulu", K_P = "csi:paivakirja:";
  var store = null, taulu = [], paiv = {}, pending = null, selEv = null;
  var $ = function (id) { return document.getElementById(id); };

  function el(tag, attrs, kids) {
    var e = document.createElement(tag), k;
    for (k in (attrs || {})) { if (k === "text") e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); }
    (kids || []).forEach(function (c) { e.appendChild(c); });
    return e;
  }
  function svgEl(tag, attrs) { var e = document.createElementNS("http://www.w3.org/2000/svg", tag), k; for (k in attrs) e.setAttribute(k, attrs[k]); return e; }
  /* #tila on ruudunlukijan alue (paikallaan, ei näy). Näkyvä kopio (aria-hidden) menee tekstivirtaan käytetyn kohdan (after) jälkeen. */
  var note = el("p", { "aria-hidden": "true" });
  function say(msg, cls, after) {
    var t = $("tila"); t.textContent = msg || ""; t.className = "status" + (cls ? " " + cls : "");
    note.textContent = t.textContent; note.className = "near " + t.className;
    if (!msg) { note.remove(); return; }
    var a = after || document.activeElement;
    if (!a || a === document.body) a = $("tallennusinfo");
    a.after(note);
  }
  function uid() { return "r" + Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }

  /* ---- tallennus ---- */
  function initStore() { try { var s = window.localStorage; s.setItem("csi:test", "1"); s.removeItem("csi:test"); store = s; } catch (e) { store = null; } }
  function put(key, val) { if (!store) return false; try { store.setItem(key, JSON.stringify(val)); return true; } catch (e) { say("Tallennus ei onnistunut tässä selaimessa. Vie kansio tiedostoksi.", "err"); return false; } }
  function get(key) { if (!store) return null; try { var v = store.getItem(key); return v === null ? null : JSON.parse(v); } catch (e) { return null; } }
  function save() { if (!store) return; put(K_V, VERSION); put(K_T, taulu); LUVUT.forEach(function (l) { put(K_P + l[0], paiv[l[0]] || []); }); }

  /* ---- siivous: kaikki tuleva data (tallennus, tiedosto) kulkee tästä; vain merkkijonoja, rajattu pituus ---- */
  function str(v, n) { return typeof v === "string" ? v.slice(0, n) : ""; }
  function list(v, allowed) { return Array.isArray(v) ? v.filter(function (x) { return allowed.indexOf(x) >= 0; }).filter(function (x, i, a) { return a.indexOf(x) === i; }) : []; }
  var HIDS = HYP.map(function (h) { return h[0]; });
  function cleanRow(r) {
    if (!r || typeof r !== "object" || typeof r.id !== "string" || !/^[A-Za-z0-9_-]{1,40}$/.test(r.id)) return null;
    var lu = typeof r.luotettavuus === "number" ? r.luotettavuus : 0, mu = Number(r.muokattu);
    return { id: r.id, todiste: str(r.todiste, 40), havaittu: str(r.havaittu, 4000),
      tukee: list(r.tukee, HIDS), tukeeMiksi: str(r.tukeeMiksi, 2000), vastaan: list(r.vastaan, HIDS), vastaanMiksi: str(r.vastaanMiksi, 2000),
      riippuvuus: DEP.some(function (d) { return d[0] === r.riippuvuus; }) ? r.riippuvuus : "", riippuvuusMiksi: str(r.riippuvuusMiksi, 2000),
      luotettavuus: lu >= 1 && lu <= 5 ? Math.round(lu) : 0, luotettavuusMiksi: str(r.luotettavuusMiksi, 2000),
      eiVoiPaatella: str(r.eiVoiPaatella, 2000), jatko: str(r.jatko, 2000), muokattu: isFinite(mu) && mu > 0 ? mu : 0 };
  }
  function cleanEntry(e) {
    if (!e || typeof e !== "object" || typeof e.id !== "string" || !/^[A-Za-z0-9_-]{1,40}$/.test(e.id)) return null;
    var a = Number(e.aika);
    return { id: e.id, aika: isFinite(a) && a > 0 ? a : 0, tunnus: str(e.tunnus, 40), teksti: str(e.teksti, 4000) };
  }
  function cleanList(a, fn, max) { return Array.isArray(a) ? a.slice(0, max).map(fn).filter(Boolean) : []; }

  function load() {
    taulu = cleanList(get(K_T), cleanRow, MAXROWS);
    LUVUT.forEach(function (l) { paiv[l[0]] = cleanList(get(K_P + l[0]), cleanEntry, MAXENTRIES); });
  }

  /* ---- rikospaikka ja todisteet ---- */
  function buildMap() {
    var lines = $("johteet"), marks = $("merkit");
    EV.forEach(function (e) {
      if (!e[5]) return;
      var n = e[0].slice(3), x = e[5][0], y = e[5][1];
      lines.appendChild(svgEl("line", { "class": "lead", "data-ev": e[0], x1: x, y1: y, x2: e[6][0], y2: e[6][1] }));
      var g = svgEl("g", { "class": "mk", "data-ev": e[0], tabindex: "0", role: "button", "aria-label": "Todiste " + e[0] + " kartalla, näytä todistekortti" });
      g.appendChild(svgEl("circle", { cx: x, cy: y, r: 29 }));
      var t = svgEl("text", { x: x, y: y + 8 }); t.textContent = n; g.appendChild(t);
      g.addEventListener("click", function () { select(e[0], true); });
      g.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); select(e[0], true); } });
      marks.appendChild(g);
    });
  }
  /* Yleiskuvan merkintäpaikat (kapea näyttö): kaksi väljää riviä, jotta jokainen on vähintään 40 px myös 360 px leveällä näytöllä. */
  var OV = [[150, 200], [285, 200], [420, 200], [555, 200], [690, 200], [825, 200], [217, 462], [352, 462], [487, 462], [622, 462], [757, 462]];
  var narrow = window.matchMedia("screen and (max-width: 759px)");
  function layoutMap() {
    var wrap = $("kartta").parentNode, small = narrow.matches && !wrap.classList.contains("zoom"), i = 0;
    $("kartta").setAttribute("viewBox", small ? "40 0 970 655" : "0 0 1090 730");
    EV.forEach(function (e) {
      if (!e[5]) return;
      var p = small ? OV[i] : e[5]; i += 1;
      var g = document.querySelector('.mk[data-ev="' + e[0] + '"]'), line = document.querySelector('.lead[data-ev="' + e[0] + '"]');
      g.firstChild.setAttribute("cx", p[0]); g.firstChild.setAttribute("cy", p[1]); g.firstChild.setAttribute("r", small ? 63 : 29);
      g.lastChild.setAttribute("x", p[0]); g.lastChild.setAttribute("y", p[1] + (small ? 17 : 8));
      line.setAttribute("x1", p[0]); line.setAttribute("y1", p[1]);
    });
    $("suurenna").textContent = wrap.classList.contains("zoom") ? "Pienennä kartta" : "Suurenna kartta";
  }
  function buildCards() {
    var box = $("kortit");
    EV.forEach(function (e) {
      var card = el("article", { "class": "card", id: e[0], "data-ev": e[0] });
      var det = el("details");
      det.appendChild(el("summary", {}, [el("h3", {}, [el("span", { "class": "badge", text: e[0] })]), el("span", { "class": "otsikko", text: e[1] })]));
      var dl = el("dl");
      [["Mitä löydettiin", e[1]], ["Pakkaus ja ketju", e[2]], ["Tutkimus", e[3]], ["Mitä mitataan ja millä menetelmällä", e[4]],
       ["Paikka kartalla", e[5] ? "Merkintä kartalla on suuntaa-antava, ei tarkka löytöpaikka; ks. kuvaus." : "Ei merkintää kartalla."]].forEach(function (p) {
        dl.appendChild(el("dt", { text: p[0] })); dl.appendChild(el("dd", { text: p[1] }));
      });
      det.appendChild(dl);
      var b = el("button", { type: "button", "class": "alt", text: "Lisää tutkintatauluun" });
      b.setAttribute("aria-label", "Lisää " + e[0] + " tutkintatauluun");
      b.addEventListener("click", function () { addRow(e[0], b); });
      det.appendChild(b); card.appendChild(det);
      box.appendChild(card);
    });
  }
  function select(id, scroll) {
    selEv = id;
    [].forEach.call(document.querySelectorAll("[data-ev]"), function (n) {
      var on = n.getAttribute("data-ev") === id;
      if (n.classList.contains("mk")) n.setAttribute("aria-pressed", on ? "true" : "false");
      n.classList.toggle("sel", on);
      if (n.classList.contains("card")) { if (on) n.setAttribute("aria-current", "true"); else n.removeAttribute("aria-current"); }
    });
    var c = $(id), d = c && c.querySelector("details"); if (d) d.open = true;
    if (scroll) { if (c && c.scrollIntoView) c.scrollIntoView({ block: "center" }); }
  }

  /* ---- tutkintataulu ---- */
  function field(row, key, label, rows) {
    var id = "f-" + row.id + "-" + key, w = el("div");
    w.appendChild(el("label", { "for": id, text: label }));
    var t = el("textarea", { id: id, maxlength: "2000" }); if (rows) t.setAttribute("rows", rows);
    t.value = row[key]; t.addEventListener("input", function () { row[key] = t.value; touch(row); });
    w.appendChild(t); return w;
  }
  function checks(row, key, label) {
    var w = el("fieldset", { "class": "hyp", style: "border:0;padding:0;margin:10px 0 0" });
    w.appendChild(el("legend", { text: label, style: "font-weight:700;font-size:.92rem;padding:0" }));
    HYP.forEach(function (h) {
      var cb = el("input", { type: "checkbox" });
      cb.checked = row[key].indexOf(h[0]) >= 0;
      cb.addEventListener("change", function () {
        row[key] = HIDS.filter(function (x) { return x === h[0] ? cb.checked : row[key].indexOf(x) >= 0; }); touch(row);
      });
      var lab = el("label", { title: h[1] }); lab.appendChild(cb); lab.appendChild(document.createTextNode(h[0]));
      w.appendChild(lab);
    });
    return w;
  }
  function touch(row) { row.muokattu = Date.now(); save(); }
  function renderRow(row) {
    var card = el("article", { "class": "row", "data-row": row.id });
    var head = el("div", { "class": "rowhead" });
    var idw = el("div", { "class": "id" });
    idw.appendChild(el("label", { "for": "f-" + row.id + "-todiste", text: "Tunnus (EV-numero tai oma)" }));
    var ti = el("input", { type: "text", id: "f-" + row.id + "-todiste", maxlength: "40" }); ti.value = row.todiste;
    ti.addEventListener("input", function () { row.todiste = ti.value; touch(row); });
    idw.appendChild(ti); head.appendChild(idw);
    var del = el("button", { type: "button", "class": "danger", text: "Poista rivi" });
    del.addEventListener("click", function () {
      if (del.getAttribute("data-sure") !== "1") { del.setAttribute("data-sure", "1"); del.textContent = "Varmista poisto"; return; }
      var i = taulu.indexOf(row); taulu = taulu.filter(function (r) { return r !== row; }); save(); renderTable(); say("Rivi poistettu.", "", i > 0 ? $("rivit").children[i - 1] : $("lisaa-rivi").parentNode);
    });
    del.addEventListener("blur", function () { del.removeAttribute("data-sure"); del.textContent = "Poista rivi"; });
    head.appendChild(del); card.appendChild(head);
    var a = field(row, "havaittu", "Mitä havaittiin (havainto, arvo yksikköineen ja epävarmuuksineen; ei tulkintaa)", 3); card.appendChild(a);
    card.appendChild(checks(row, "tukee", "Mitä tukee")); card.appendChild(field(row, "tukeeMiksi", "Miksi tukee"));
    card.appendChild(checks(row, "vastaan", "Mitä vastaan")); card.appendChild(field(row, "vastaanMiksi", "Miksi vastaan"));
    var dw = el("div"); dw.appendChild(el("label", { "for": "f-" + row.id + "-riippuvuus", text: "Riippuvuus muista todisteista" }));
    var sel = el("select", { id: "f-" + row.id + "-riippuvuus" });
    DEP.forEach(function (d) { var o = el("option", { value: d[0], text: d[1] }); if (d[0] === row.riippuvuus) o.selected = true; sel.appendChild(o); });
    sel.addEventListener("change", function () { row.riippuvuus = sel.value; touch(row); });
    dw.appendChild(sel); card.appendChild(dw); card.appendChild(field(row, "riippuvuusMiksi", "Riippuvuuden perustelu"));
    var lw = el("div"); lw.appendChild(el("label", { "for": "f-" + row.id + "-luotettavuus", text: "Luotettavuus (1 matala … 5 korkea) ja perustelu" }));
    var ls = el("select", { id: "f-" + row.id + "-luotettavuus" });
    [0, 1, 2, 3, 4, 5].forEach(function (n) { var o = el("option", { value: String(n), text: n ? String(n) : "valitse" }); if (n === row.luotettavuus) o.selected = true; ls.appendChild(o); });
    ls.addEventListener("change", function () { row.luotettavuus = Number(ls.value); touch(row); });
    lw.appendChild(ls); card.appendChild(lw);
    card.appendChild(field(row, "luotettavuusMiksi", "Mikä rajoittaa luotettavuutta (mittausvirhe, näytteen ketju, kontaminaatio, edustavuus)"));
    card.appendChild(field(row, "eiVoiPaatella", "Mitä ei voi päätellä"));
    card.appendChild(field(row, "jatko", "Jatkotutkimus (mitä lisämittausta ja mitä tiedettä tarvitaan)"));
    return card;
  }
  function renderTable() {
    var box = $("rivit"); box.textContent = "";
    if (!taulu.length) box.appendChild(el("p", { text: "Ei vielä rivejä." }));
    taulu.forEach(function (r) { box.appendChild(renderRow(r)); });
  }
  function addRow(ev, button) {
    if (taulu.length >= MAXROWS) { say("Rivejä on jo enimmäismäärä.", "err", button); return; }
    var row = cleanRow({ id: uid(), todiste: ev || "", muokattu: Date.now() });
    taulu.push(row); save(); renderTable();
    say("Rivi lisätty" + (ev ? " (" + ev + ")" : "") + ".", "", document.querySelector('[data-row="' + row.id + '"] .rowhead'));
    var f = $("f-" + row.id + "-havaittu"); if (f) { f.scrollIntoView({ block: "center" }); f.focus(); }
  }

  /* ---- päiväkirja ---- */
  function renderDiary() {
    var luku = $("p-luku").value, box = $("p-lista"); box.textContent = "";
    var arr = paiv[luku] || [];
    if (!arr.length) { box.appendChild(el("p", { text: "Ei vielä merkintöjä tässä luvussa." })); return; }
    arr.slice().sort(function (a, b) { return b.aika - a.aika; }).forEach(function (e) {
      var d = el("div", { "class": "entry" });
      d.appendChild(el("time", { text: (e.aika ? new Date(e.aika).toLocaleString("fi-FI") : "") + (e.tunnus ? " · " + e.tunnus : "") }));
      d.appendChild(el("p", { text: e.teksti }));
      var b = el("button", { type: "button", "class": "danger", text: "Poista merkintä" });
      b.addEventListener("click", function () {
        if (b.getAttribute("data-sure") !== "1") { b.setAttribute("data-sure", "1"); b.textContent = "Varmista poisto"; return; }
        var i = [].indexOf.call(box.children, d); paiv[luku] = paiv[luku].filter(function (x) { return x !== e; }); save(); renderDiary(); say("Merkintä poistettu.", "", i > 0 ? box.children[i - 1] : $("p-lisaa").parentNode);
      });
      b.addEventListener("blur", function () { b.removeAttribute("data-sure"); b.textContent = "Poista merkintä"; });
      d.appendChild(b); box.appendChild(d);
    });
  }
  function addEntry() {
    var luku = $("p-luku").value, teksti = $("p-teksti").value.trim(), at = $("p-lisaa").parentNode;
    if (!teksti) { say("Kirjoita merkintä ensin.", "err", at); return; }
    paiv[luku] = paiv[luku] || [];
    if (paiv[luku].length >= MAXENTRIES) { say("Merkintöjä on jo enimmäismäärä.", "err", at); return; }
    paiv[luku].push(cleanEntry({ id: uid(), aika: Date.now(), tunnus: $("p-tunnus").value.trim(), teksti: teksti }));
    $("p-teksti").value = ""; save(); renderDiary(); say("Merkintä lisätty.", "ok", at);
  }

  /* ---- vienti ja tuonti ---- */
  function snapshot() {
    var p = {}; LUVUT.forEach(function (l) { p[l[0]] = paiv[l[0]] || []; });
    return { format: FORMAT, versio: VERSION, viety: new Date().toISOString(), taulu: taulu, paivakirja: p };
  }
  function doExport() {
    var blob = new Blob([JSON.stringify(snapshot(), null, 1)], { type: "application/json" }), url = URL.createObjectURL(blob);
    var a = el("a", { href: url, download: "csi-tutkintakansio.json" }); document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000); say("Kansio vietiin tiedostoksi.", "ok", $("vie").parentNode);
  }
  function parseImport(text) {
    var d; try { d = JSON.parse(text); } catch (e) { return { err: "Tiedosto ei ole kelvollinen JSON." }; }
    if (!d || d.format !== FORMAT) return { err: "Tämä ei ole tämän kansion vientitiedosto." };
    if (d.versio !== VERSION) return { err: "Tiedoston versiota ei tueta." };
    var t = cleanList(d.taulu, cleanRow, MAXROWS), p = {}, n = 0;
    LUVUT.forEach(function (l) { p[l[0]] = cleanList((d.paivakirja || {})[l[0]], cleanEntry, MAXENTRIES); n += p[l[0]].length; });
    return { taulu: t, paiv: p, n: n };
  }
  function merge(imp) {
    var ids = Object.create(null); taulu.forEach(function (r) { ids[r.id] = r; });
    imp.taulu.forEach(function (r) {
      var old = ids[r.id];
      if (!old) { taulu.push(r); ids[r.id] = r; } else if (r.muokattu > old.muokattu) { taulu[taulu.indexOf(old)] = r; ids[r.id] = r; }
    });
    taulu = taulu.slice(0, MAXROWS);
    LUVUT.forEach(function (l) {
      var cur = paiv[l[0]] = paiv[l[0]] || [], have = Object.create(null); cur.forEach(function (e) { have[e.id] = 1; });
      imp.paiv[l[0]].forEach(function (e) { if (!have[e.id]) { have[e.id] = 1; cur.push(e); } });
      paiv[l[0]] = cur.slice(0, MAXENTRIES);
    });
  }
  function onFile(f) {
    if (!f) return;
    if (f.size > MAXFILE) { say("Tiedosto on liian suuri.", "err", $("vie").parentNode); return; }
    var rd = new FileReader();
    rd.onerror = function () { say("Tiedostoa ei voitu lukea.", "err", $("vie").parentNode); };
    rd.onload = function () {
      var r = parseImport(String(rd.result));
      if (r.err) { pending = null; $("esikatselu").hidden = true; say(r.err, "err", $("vie").parentNode); return; }
      pending = r; say("");
      $("esi-teksti").textContent = "Tiedostossa on " + r.taulu.length + " riviä tutkintataulussa ja " + r.n + " päiväkirjamerkintää. Yhdistäminen lisää uudet ja korvaa rivin vain, jos tiedoston versio on uudempi.";
      $("esikatselu").hidden = false; $("yhdista").focus();
    };
    rd.readAsText(f);
  }

  function init() {
    initStore(); load();
    if (!store) $("tallennusinfo").textContent += " Tässä selaimessa tallennus ei ole käytössä: merkinnät säilyvät vain tämän sivun auki ollessa. Vie kansio tiedostoksi.";
    HYP.forEach(function (h) { $("hypdef").appendChild(el("li", { text: h[0] + ": " + h[1] })); });
    buildMap(); buildCards(); layoutMap();
    narrow.addEventListener("change", layoutMap);
    $("suurenna").addEventListener("click", function () { $("kartta").parentNode.classList.toggle("zoom"); layoutMap(); });
    window.addEventListener("beforeprint", function () { [].forEach.call(document.querySelectorAll(".card details"), function (d) { d.open = true; }); });
    var s = $("p-luku"); LUVUT.forEach(function (l) { s.appendChild(el("option", { value: l[0], text: l[1] })); });
    s.addEventListener("change", renderDiary);
    $("lisaa-rivi").addEventListener("click", function () { addRow(selEv, this); });
    $("p-lisaa").addEventListener("click", addEntry);
    $("vie").addEventListener("click", doExport);
    $("tuo-tiedosto").addEventListener("change", function (e) { onFile(e.target.files[0]); e.target.value = ""; });
    $("yhdista").addEventListener("click", function () { if (!pending) return; merge(pending); pending = null; $("esikatselu").hidden = true; save(); renderTable(); renderDiary(); say("Tiedosto yhdistettiin.", "ok", $("vie").parentNode); });
    $("peru").addEventListener("click", function () { pending = null; $("esikatselu").hidden = true; say("Tuonti peruttu.", "", $("vie").parentNode); });
    $("tyhjenna").addEventListener("blur", function () { this.removeAttribute("data-sure"); this.textContent = "Tyhjennä tämä selain"; });
    $("tyhjenna").addEventListener("click", function () {
      var b = $("tyhjenna");
      if (b.getAttribute("data-sure") !== "1") { b.setAttribute("data-sure", "1"); b.textContent = "Varmista: poistaa kaiken tästä selaimesta"; return; }
      b.removeAttribute("data-sure"); b.textContent = "Tyhjennä tämä selain";
      taulu = []; paiv = {}; if (store) { try { Object.keys(store).filter(function (k) { return k.indexOf("csi:") === 0; }).forEach(function (k) { store.removeItem(k); }); } catch (e) {} }
      LUVUT.forEach(function (l) { paiv[l[0]] = []; }); renderTable(); renderDiary(); say("Selaimen tallennus tyhjennettiin.", "ok", b.parentNode);
    });
    renderTable(); renderDiary();
    var h = location.hash.slice(1); if (/^EV-\d\d$/.test(h) && $(h)) select(h, false);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
