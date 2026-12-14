/* Luokkahuonetyökalut (classroom tools): the one place that knows the tools (work queue 79.1, named B 400, teacher 2026-12-13).
   Every page of the tools loads this file. It draws, from the list TOOLS below, the shared bar (home link, a link to every tool
   that works now, FI/EN) into <header data-luokka-bar>, the footer into <footer data-luokka-foot> and, on the start page,
   the cards into <div data-luokka-home>. A later pull request adds a tool by changing its row (state "soon" -> "now",
   href) and adding its page; nothing else in the bar or the cards is written by hand.
   Static and local: no request, no storage here (the tool pages store only lesson-pacing templates, see aika.js; not even the language: the language is the page's own address, fi in
   tyokalut/luokka/, en in tyokalut/luokka/en/), no analytics. Without JavaScript the page shows a plain link list. */
(() => {
  'use strict';
  const BASE = new URL('.', document.currentScript ? document.currentScript.src : location.href);   // tyokalut/luokka/
  const LANG = document.documentElement.lang === 'en' ? 'en' : 'fi';

  // state: now = works (a link) / soon = not yet (plain text, "Pian"); href: a page of the tools (local, one file per language)
  // or a tool outside this folder that already exists (ext, relative to tyokalut/luokka/; the same in both languages).
  // pr = the pull request of the plan (work queue 79, SUUNNITELMA.md in docs/audits) that makes it work.
  const TOOLS = [
    { id: 'ruukkitaulu', group: 'screen', state: 'now', ext: '../luokkanaytto.html', icon: 'screen',
      fi: ['Ruukkitaulu', 'Taulut, kello, laskin'], en: ['Ruukkitaulu', 'Boards, clock, calculator'] },
    { id: 'ajastin', group: 'time', state: 'now', icon: 'ring', fi: ['Ajastin', '5 min, 1–45 min tai oma aika, koko näyttö'], en: ['Timer', '5 min, 1–45 min or any time, full screen'] },
    { id: 'sekuntikello', group: 'time', state: 'now', icon: 'stopwatch', fi: ['Sekuntikello', 'Väliajat ja CSV, koenäkymä'], en: ['Stopwatch', 'Laps and CSV, experiment view'] },
    { id: 'rytmitys', group: 'time', state: 'now', icon: 'phases', fi: ['Oppitunnin rytmitys', 'Vaiheet ja jäljellä oleva aika'], en: ['Lesson pacing', 'Phases and the time left'] },
    { id: 'onnenpyora', group: 'groups', state: 'now', icon: 'wheel', fi: ['Onnenpyörä', 'Numerot ja tehtävät'], en: ['Lucky wheel', 'Numbers and tasks'] },
    { id: 'ryhmajako', group: 'groups', state: 'now', icon: 'groups', fi: ['Ryhmäjako', 'Ryhmät ja pöytäkartta'], en: ['Group maker', 'Groups and table map'] },
    { id: 'joukkueet', group: 'groups', state: 'now', icon: 'score', fi: ['Joukkueiden pisteet', 'Tulostaulu'], en: ['Team scores', 'Scoreboard'] },
    { id: 'tyopistekierto', group: 'groups', state: 'soon', pr: 4, icon: 'rotate', fi: ['Työpistekierto'], en: ['Station rotation'] },
    { id: 'tyoskentelytila', group: 'groups', state: 'soon', pr: 4, icon: 'mode', fi: ['Työskentelytila'], en: ['Work mode'] },
    { id: 'aanitaso', group: 'groups', state: 'soon', pr: 8, icon: 'level', fi: ['Äänitasomittari'], en: ['Sound level'] },
    { id: 'kysymykset', group: 'teach', state: 'soon', pr: 7, icon: 'question', fi: ['Kysymyspankki'], en: ['Question bank'] },
    { id: 'aanestys', group: 'teach', state: 'soon', pr: 7, icon: 'bars', fi: ['Äänestys'], en: ['Class poll'] },
    { id: 'qr', group: 'teach', state: 'soon', pr: 6, icon: 'qr', fi: ['QR-koodi'], en: ['QR code'] },
    { id: 'ohjelma', group: 'teach', state: 'soon', pr: 6, icon: 'agenda', fi: ['Oppitunnin ohjelma'], en: ['Lesson plan'] },
    { id: 'luokkanaytto', group: 'screen', state: 'soon', pr: 5, icon: 'panels', fi: ['Luokkanäyttö'], en: ['Class display'] },
  ];
  const GROUPS = ['time', 'groups', 'teach', 'screen'];

  const UI = {
    fi: { title: 'Luokkahuonetyökalut', lead: 'Avaa työkalu ja aloita. Ei kirjautumista.',
      now: 'Käytössä nyt', soon: 'Tulossa', soonTag: 'Pian', open: 'Avaa',
      group: { time: 'Aika', groups: 'Ryhmät ja työskentely', teach: 'Opetus', screen: 'Näyttö' },
      tools: 'Työkalut', lang: 'Kieli', skip: 'Siirry sisältöön', home: 'Luokkahuonetyökalujen etusivu',
      note: 'Mitään ei lähetetä. Valinnat tallentuvat vain tähän selaimeen, kun painat Tallenna.', privacy: 'Tietosuoja', priv_href: '../../tietosuoja.html',
      ruukkilabra: 'Ruukkilabra', r_href: '../../index.html', tools_page: 'Opettajan työkalut', t_href: '../../tyokalut.html',
      nojs: 'Tämä sivu tarvitsee JavaScriptin. Ruukkitaulu:' },
    en: { title: 'Classroom tools', lead: 'Open a tool and start. No login.',
      now: 'Ready to use', soon: 'Coming', soonTag: 'Soon', open: 'Open',
      group: { time: 'Time', groups: 'Groups and work', teach: 'Teaching', screen: 'Display' },
      tools: 'Tools', lang: 'Language', skip: 'Skip to content', home: 'Classroom tools home',
      note: 'Nothing is sent. Choices are saved only in this browser, when you press Save.', privacy: 'Privacy', priv_href: '../../../en/tietosuoja.html',
      ruukkilabra: 'Ruukkilabra', r_href: '../../../en/index.html', tools_page: 'Teacher tools', t_href: '../../../en/tyokalut.html',
      nojs: 'This page needs JavaScript. Ruukkitaulu:' },
  }[LANG];

  // icons: 24 x 24, stroke = currentColor, one pink accent; the same drawing style as the site's module icons
  const A = 'fill="#fca5c7" stroke="none"';
  const ICONS = {
    screen: `<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/><path d="M7 9h5M7 12h8" /><circle cx="17" cy="9" r="1.4" ${A}/>`,
    ring: `<circle cx="12" cy="12" r="8.5"/><path d="M12 12V7.5"/><path d="M12 3.5a8.5 8.5 0 0 1 8.5 8.5" stroke="#e0679f" stroke-width="3"/>`,
    timer: `<circle cx="12" cy="13" r="7.5"/><path d="M12 13V9M10 3h4M12 3v2.5"/><circle cx="12" cy="13" r="2" ${A}/>`,
    stopwatch: `<circle cx="12" cy="13.5" r="7"/><path d="M12 13.5l3-3M10 3h4M12 3v3.5M19 6l1.5 1.5"/><circle cx="12" cy="13.5" r="1.6" ${A}/>`,
    phases: `<rect x="3" y="6" width="5" height="12" rx="1.5"/><rect x="9.5" y="6" width="8" height="12" rx="1.5" ${A}/><rect x="9.5" y="6" width="8" height="12" rx="1.5" fill="none"/><rect x="19" y="6" width="2.5" height="12" rx="1.2"/>`,
    wheel: `<circle cx="12" cy="13" r="8"/><path d="M12 13V5M12 13l6.9 4M12 13l-6.9 4"/><path d="M12 13l6.9-4A8 8 0 0 0 12 5z" ${A}/><path d="M12 2.5v3" stroke-width="2.6"/>`,
    groups: `<rect x="3" y="3.5" width="8" height="8" rx="2"/><rect x="13" y="3.5" width="8" height="8" rx="2" ${A}/><rect x="13" y="3.5" width="8" height="8" rx="2" fill="none"/><rect x="3" y="12.5" width="8" height="8" rx="2" ${A}/><rect x="3" y="12.5" width="8" height="8" rx="2" fill="none"/><rect x="13" y="12.5" width="8" height="8" rx="2"/>`,
    score: `<path d="M4 20V12M10 20V6M16 20V9M22 20H2" /><path d="M13 5.5h6M16 2.5v6" stroke="#e0679f" stroke-width="2.4"/>`,
    rotate: `<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 4v5h-5M5 20v-5h5"/><circle cx="12" cy="12" r="2" ${A}/>`,
    mode: `<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M7 9h10M7 13h6"/><circle cx="17" cy="16" r="1.8" ${A}/>`,
    level: `<path d="M5 20v-5M9 20v-9M13 20V7M17 20v-7M21 20v-3"/><path d="M13 7v13" stroke="#e0679f" stroke-width="3"/>`,
    question: `<path d="M5 4h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-6l-5 4v-4H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M10 9.2a2.2 2.2 0 1 1 3 2c-.7.3-1 .8-1 1.5"/><circle cx="12" cy="14.8" r=".9" fill="currentColor" stroke="none"/>`,
    bars: `<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/><rect x="8.5" y="4" width="3" height="16" ${A}/><path d="M10 20V4" />`,
    qr: `<rect x="3.5" y="3.5" width="7" height="7" rx="1.2"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.2"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.2"/><rect x="6" y="6" width="2" height="2" ${A}/><path d="M14 14h2.5v2.5M20.5 14v0M14 20.5h2.5M20.5 17v3.5h-2"/>`,
    agenda: `<rect x="4" y="3.5" width="16" height="17" rx="2.5"/><path d="M8 8h8M8 12h8M8 16h5"/><circle cx="6" cy="8" r=".8" fill="currentColor" stroke="none"/><path d="M15 15.2l1.4 1.4 2.4-2.8" stroke="#e0679f" stroke-width="2.2"/>`,
    panels: `<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M12 4v14M12 11h9"/><rect x="12.6" y="4.6" width="7.8" height="6" ${A}/><path d="M8 21h8"/>`,
  };
  const icon = (n) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${ICONS[n] || ''}</svg>`;

  const here = (() => { const p = location.pathname.split('/').pop(); return p || 'index.html'; })();
  const name = (t) => t[LANG][0];
  const href = (t) => new URL(t.ext ? t.ext : (LANG === 'en' ? 'en/' : '') + t.id + '.html', BASE).href;
  const el = (tag, attrs, html) => { const e = document.createElement(tag); for (const k in attrs || {}) e.setAttribute(k, attrs[k]); if (html != null) e.innerHTML = html; return e; };
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const current = document.body.getAttribute('data-tool') || '';

  function bar(host) {
    const homeHref = new URL((LANG === 'en' ? 'en/' : '') + 'index.html', BASE).href;
    const switchHref = new URL((LANG === 'en' ? '' : 'en/') + here, BASE).href;
    const links = TOOLS.filter((t) => t.state === 'now').map((t) =>
      `<li><a href="${esc(href(t))}"${t.id === current ? ' aria-current="page"' : ''}>${icon(t.icon)}<span>${esc(name(t))}</span></a></li>`).join('');
    // the start page shows the tools once, as cards, and its title once, as the heading: its bar has only the mark and the language (work queue 79.4, B 422)
    const isHome = document.body.getAttribute('data-page') === 'home';
    host.innerHTML =
      `<a class="luokka-home" href="${esc(homeHref)}"${current ? '' : ' aria-current="page"'}${isHome ? ` aria-label="${esc(UI.home)}"` : ''}><img src="${esc(new URL('brand/luokka-merkki.svg', BASE).href)}" alt="" width="36" height="36">${isHome ? '' : `<b>${esc(UI.title)}</b>`}</a>` +
      (isHome ? '' : `<nav class="luokka-tools" aria-label="${esc(UI.tools)}"><ul>${links}</ul></nav>`) +
      `<nav class="luokka-lang" aria-label="${esc(UI.lang)}"><a href="${LANG === 'fi' ? '#' : esc(switchHref)}" lang="fi"${LANG === 'fi' ? ' aria-current="true"' : ''}>FI</a>` +
      `<a href="${LANG === 'en' ? '#' : esc(switchHref)}" lang="en"${LANG === 'en' ? ' aria-current="true"' : ''}>EN</a></nav>`;
    // the current language is not a link to itself
    host.querySelectorAll('.luokka-lang a[aria-current]').forEach((a) => { a.removeAttribute('href'); });
  }

  function home(host) {
    const now = TOOLS.filter((t) => t.state === 'now');
    const cards = now.map((t) => `<li><a href="${esc(href(t))}"><span class="ico">${icon(t.icon)}</span><span><h3>${esc(name(t))}</h3><p>${esc(t[LANG][1] || '')}</p></span><span class="go" aria-hidden="true">→</span></a></li>`).join('');
    const soon = '<div class="soon-groups">' + GROUPS.map((g) => {
      const items = TOOLS.filter((t) => t.state === 'soon' && t.group === g);
      if (!items.length) return '';
      return `<div class="group"><h3>${esc(UI.group[g])}</h3><ul class="soon">` +
        items.map((t) => `<li><span class="ico">${icon(t.icon)}</span><span><b>${esc(name(t))}</b><span class="tag">${esc(UI.soonTag)}</span></span></li>`).join('') + '</ul></div>';
    }).join('') + '</div>';
    host.innerHTML =
      `<section class="sec" aria-labelledby="h-now"><h2 id="h-now">${esc(UI.now)}</h2><ul class="now">${cards}</ul></section>` +
      `<section class="sec" aria-labelledby="h-soon"><h2 id="h-soon">${esc(UI.soon)}</h2>${soon}</section>`;
  }

  function foot(host) {
    host.innerHTML = `<p>${esc(UI.note)}</p><a href="${esc(UI.r_href)}">${esc(UI.ruukkilabra)}</a><a href="${esc(UI.t_href)}">${esc(UI.tools_page)}</a><a href="${esc(UI.priv_href)}">${esc(UI.privacy)}</a>`;
  }

  const b = document.querySelector('[data-luokka-bar]'), h = document.querySelector('[data-luokka-home]'), f = document.querySelector('[data-luokka-foot]');
  if (b) bar(b);
  if (h) home(h);
  if (f) foot(f);
  window.Luokka = { lang: LANG, title: UI.title, tools: TOOLS, icon, href };
})();
