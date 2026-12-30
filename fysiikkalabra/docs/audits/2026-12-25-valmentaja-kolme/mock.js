/* LUONNOS, ei sivuston koodia. Ajetaan rakennetun FY9-valmentaja.html:n päällä (shoot.js): valitsee kolme taitoa
   valmentajan omalla mallilla (window.flCoach) ja piirtää vaihtoehdon A tai B "Seuraava tehtävä" -kortin paikalle. */
window.mockKolme = (variant, today) => {
  const C = window.flCoach, V = window.flValmentaja;
  const index = JSON.parse(document.getElementById('fy9-index').textContent);
  const d = V.read(), st = C.readSet(), view = C.within(index, st.courses);
  const cells = C.cells(d.log, view, today, d.cells), ev = C.evidence(d.log, view), rep = C.repeated(d.log, view);
  const byId = new Map(view.tasks.map((t) => [t.id, t])), order = new Map(view.units.map((u, i) => [u.id, i]));
  const day = (s) => Date.parse(s.slice(0, 10)) / 86400000;
  const touched = new Map(); d.log.forEach((r) => touched.set(r[1], day(r[0])));
  const enough = (comp) => st.goal === 'BA' || (st.goal === 'MC' && !['concept', 'math', 'graph'].includes(comp));
  const cands = [];
  for (const [key, cell] of Object.entries(cells)) {
    const [unit, comp] = key.split('|');
    if (!(cell.state === 'practise' || (cell.state === 'growing' && !enough(comp)))) continue;
    const mine = ev.filter((e) => e.cell === key).slice(-6), missed = mine.filter((e) => e.r < (e.auto ? 1 : 0.8));
    const same = rep.find((h) => mine.some((e) => e.task === h.task));
    if (missed.length < 2 && !same) continue;
    cands.push({ key, unit, comp, cell, mine, missed, same });
  }
  cands.sort((a, b) => (b.cell.state === 'practise') - (a.cell.state === 'practise') || b.missed.length - a.missed.length || a.cell.M - b.cell.M || b.cell.due - a.cell.due || order.get(a.unit) - order.get(b.unit));
  const top = []; for (const c of cands) if (top.length < 3 && !top.some((x) => x.unit === c.unit)) top.push(c);

  const STEP = { muunnokset: 'Muunnokset', sijoitus: 'Sijoitus', periaate: 'Periaate', kaava: 'Kaava', tulkinta: 'Tehtävän tulkinta', annettu: 'Annettu', vastaus: 'Vastaus', jarkevyys: 'Järkevyys', kuvaaja: 'Kuvaaja' };
  const reason = (c) => {
    if (c.same) return 'Sama virhe ' + c.same.n + ' kertaa: ' + byId.get(c.same.task).title + '.';
    const n = {}; for (const [k, ids] of Object.entries(d.steps || {})) if (k.startsWith(c.unit + '#')) ids.forEach((s) => { n[s] = (n[s] || 0) + 1; });
    const step = Object.keys(n).find((s) => n[s] >= 2);
    if (step) return 'Merkitsit vaikeimmaksi vaiheeksi ”' + STEP[step] + '” ' + n[step] + ' tehtävässä.';
    const wrong = c.mine.filter((e) => e.r === 0).length;
    if (wrong >= 2) return 'Ensimmäinen yritys väärin ' + wrong + '/' + c.mine.length + ' tehtävässä.';
    const low = c.mine.filter((e) => !e.auto && e.r < 0.5).length;
    if (low >= 2) return 'Annoit itsellesi alle puolet pisteistä ' + low + ' tehtävässä.';
    return 'Ei vielä onnistunut ilman apua ' + c.missed.length + '/' + c.mine.length + ' tehtävässä.';
  };
  const short = (u) => ((JSON.parse(document.getElementById('fy9-coach').dataset.t).heat_unit || {})[u.id]) || u.title;
  const links = (c) => {
    const follow = new Set(c.missed.flatMap((e) => byId.get(e.task).followups || []));
    let pool = view.tasks.filter((t) => t.unit === c.unit && !t.id.startsWith('fy9-koe#testi-') && (Array.isArray(t.comp) ? t.comp : Object.keys(t.comp)).includes(c.comp) && !(touched.has(t.id) && day(today) - touched.get(t.id) < 7));
    if (st.goal === 'BA' && pool.some((t) => t.kind !== 'long')) pool = pool.filter((t) => t.kind !== 'long');
    pool.sort((a, b) => follow.has(b.id) - follow.has(a.id) || (a.tier || 2) - (b.tier || 2) || (b.check === 'auto') - (a.check === 'auto') || view.tasks.indexOf(a) - view.tasks.indexOf(b));
    const out = []; let min = 0;
    for (const t of pool) { if (out.length >= (variant === 'B' ? 2 : 3) || (out.length >= 2 && min + t.min > 12)) break; out.push(t); min += t.min; }
    return { out, min };
  };
  const WORD = { concept: 'käsitteet', math: 'laskut', graph: 'kuvaajat', experiment: 'kokeellisuus', communication: 'selittäminen', transfer: 'soveltaminen' };
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const list = (tasks) => { const ul = el('ol', 'k3-tasks'); for (const t of tasks) { const li = el('li'), a = el('a', '', t.title); a.href = t.href; li.append(a, el('span', 'coach-min', '~' + t.min + ' min')); ul.append(li); } return ul; };

  const host = document.getElementById('coach-one');
  if (!ev.length) {   // ei vielä tietoja: nykyinen diagnoosikortti + yksi rivi
    host.hidden = false; host.querySelector('.coach-one-body .coach-one-card').prepend(el('h2', 'k3-h', 'Kolme tärkeintä ensin'), el('p', 'k3-note', 'Tee ensin lähtötasotesti. Sen jälkeen näet tässä, mistä kertaus kannattaa aloittaa.'));
    return { top: [] };
  }
  const box = el('div', 'coach-one-card k3 k3-' + variant), head = el('div', 'k3-head');
  head.append(el('h2', 'k3-h', top.length === 1 ? 'Tärkein ensin' : top.length === 2 ? 'Kaksi tärkeintä ensin' : 'Kolme tärkeintä ensin'));
  const goal = el('p', 'k3-goal', { LE: 'Tavoite L–E: myös kehittyvät taidot ovat listalla. ', MC: 'Tavoite M–C: käsitteet, laskut ja kuvaajat painottuvat. ', BA: 'Tavoite B–A: vain Harjoittele-tilan taidot. ' }[st.goal] || '');
  const ga = el('a', '', st.goal ? 'Muuta' : 'Aseta tavoite'); ga.href = '#asetukset'; goal.append(ga); head.append(goal); box.append(head);
  const rows = el('ol', 'k3-rows');
  top.forEach((c, i) => {
    const u = view.units.find((x) => x.id === c.unit), L = links(c), li = el('li', 'k3-row');
    const top_ = el(variant === 'A' ? 'summary' : 'div', 'k3-top');
    const name = el('h3', 'k3-name'); name.append(el('span', 'k3-n', (i + 1) + '.'), document.createTextNode(' ' + short(u) + ': ' + WORD[c.comp]));
    const meta = el('p', 'k3-meta', 'Luku ' + u.n + ' · ~' + L.min + ' min');
    top_.append(name, el('p', 'k3-why', reason(c)), meta);
    if (variant === 'A') {
      const det = el('details'); det.open = i === 0; det.append(top_, list(L.out));
      li.append(det);
    } else li.append(top_, list(L.out));
    rows.append(li);
  });
  box.append(rows);
  if (top.length < 3) {   // alle kolme: nykyinen suositus yhtenä hiljaisena rivinä
    const res = C.nextOne(index, d, today, { goal: st.goal, courses: st.courses, skip: top.flatMap((c) => links(c).out.map((t) => t.id)) });
    if (res.rec) { const p = el('p', 'k3-next', 'Sen jälkeen: '), a = el('a', '', res.rec.task.title); a.href = res.rec.task.href; p.append(a, document.createTextNode(' · ~' + res.rec.task.min + ' min')); box.append(p); }
  }
  host.querySelector('.coach-one-body').replaceChildren(box); host.hidden = false;
  const more = document.querySelector('.coach-more'), mini = document.getElementById('coach-mini');
  if (more) { const p = el('p', 'k3-more'); for (const [t, h] of [['Harjoittele vapaasti', '#coach-ladder'], ['YO-sekoitin', 'yo-sekoitin.html'], ['Minikokeet', '#coach-mini']]) { const a = el('a', '', t); a.href = h; p.append(a); } more.replaceWith(p); }
  return { top: top.map((c) => ({ cell: c.key, state: c.cell.state, missed: c.missed.length, why: reason(c), tasks: links(c).out.map((t) => t.id), min: links(c).min })), all: cands.map((c) => c.key) };
};
