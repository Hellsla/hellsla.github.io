/* Luokkahuonetyökalut, PR 3 (work queue 79.3): helpers shared by the lucky wheel, the group maker and the team scores.
   No request, no storage. window.LuokkaUI = { LANG, el, esc, say, big }.
   say(text): speaks to the page's polite live region (one for the page). big(root, button): the large-screen view of a
   tool: the tool's own root fills the screen (a fixed layer over the bar and the footer), the settings are hidden by
   CSS (.big .panel), and the browser's full screen is asked for as well when it exists. Escape and the Sulje button close it. */
(() => {
  'use strict';
  const LANG = document.documentElement.lang === 'en' ? 'en' : 'fi';
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const el = (tag, attrs, html) => { const e = document.createElement(tag); for (const k in attrs || {}) e.setAttribute(k, attrs[k]); if (html != null) e.innerHTML = html; return e; };

  let live = null;
  function say(text) {
    if (!live) { live = el('div', { class: 'sr', role: 'status', 'aria-live': 'polite', 'aria-atomic': 'true' }); document.body.appendChild(live); }
    live.textContent = '';
    setTimeout(() => { live.textContent = text; }, 30);          // a changed text is read again, also when the same
  }

  function big(root, openBtn, closeBtn, onChange) {
    const set = (on) => {
      root.classList.toggle('big', on);
      document.body.classList.toggle('has-big', on);
      openBtn.setAttribute('aria-expanded', on ? 'true' : 'false');
      if (on) closeBtn.focus(); else openBtn.focus();
      if (onChange) onChange(on);
    };
    openBtn.addEventListener('click', () => {
      set(true);
      try { const p = document.documentElement.requestFullscreen && document.documentElement.requestFullscreen(); if (p && p.catch) p.catch(() => {}); } catch (e) { /* the fixed layer is enough */ }
    });
    const close = () => {
      if (!root.classList.contains('big')) return;
      set(false);
      try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) { /* ignore */ }
    };
    closeBtn.addEventListener('click', close);
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
    document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && root.classList.contains('big')) set(false); });
  }

  // eight colours (name fi/en, fill, the text colour that reads on it at 4.5:1): the team colours and the table colours.
  // A colour is only a help: whatever carries one also carries a name or a symbol.
  const COLOURS = [
    ['punainen', 'red', '#c62d4a', '#ffffff'], ['oranssi', 'orange', '#f28c28', '#0b1638'], ['keltainen', 'yellow', '#f2c94c', '#0b1638'], ['vihreä', 'green', '#1f7a45', '#ffffff'],
    ['turkoosi', 'teal', '#0e7c86', '#ffffff'], ['sininen', 'blue', '#1d4fd8', '#ffffff'], ['violetti', 'purple', '#6b3fa0', '#ffffff'], ['vaaleanpunainen', 'pink', '#fca5c7', '#0b1638'],
  ];
  // the shared bar can be one row or several (it holds every tool): the wheel is sized from what is left of the screen
  const bar = document.querySelector('.luokka-bar');
  if (bar) {
    const setBar = () => document.documentElement.style.setProperty('--bar-h', bar.offsetHeight + 'px');
    setBar();
    if (window.ResizeObserver) new ResizeObserver(setBar).observe(bar); else addEventListener('resize', setBar);
  }

  // the browser asks before a reload, a link or closing throws away what is only on this page (nothing is stored)
  const keepWork = (has) => addEventListener('beforeunload', (e) => { if (has()) { e.preventDefault(); e.returnValue = ''; } });

  window.LuokkaUI = { LANG, el, esc, say, big, keepWork, COLOURS };
})();
