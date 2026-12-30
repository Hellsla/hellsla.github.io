/* Ajastin (work queue 79.4, B 422): the page of the classroom tools that holds the ring timer, tyokalut/kehaajastin.html?tool=1,
   in a frame. The frame's page tells its height (so the page has no scroll bar of its own) and asks for full screen; this file
   makes the frame full screen and tells the frame when it is no longer. Static and local: no request, no storage. */
(() => {
  'use strict';
  const frame = document.querySelector('iframe.ajastin-kehys');
  if (!frame) return;
  const full = () => document.fullscreenElement === frame;
  const min = parseFloat(new URLSearchParams(location.search).get('min'));   // ajastin.html?min=10
  if (min > 0 && min <= 999) frame.setAttribute('src', frame.getAttribute('src').replace(/([?&]min=)[^&]*/, '$1' + min));
  let want = false;
  const settle = () => { if (!want && full() && document.exitFullscreen) document.exitFullscreen().catch(() => {}); };
  // Space and F work also before the frame has been clicked: they are passed on to the ring timer
  addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || e.repeat || (e.target !== document.body && e.target !== document.documentElement)) return;
    const key = e.key.toLowerCase();
    if (key !== ' ' && key !== 'f') return;
    e.preventDefault();
    frame.contentWindow.postMessage({ kehaajastin: 'key', key }, '*');
  });
  addEventListener('message', (e) => {
    if (e.source !== frame.contentWindow || !e.data) return;
    if (e.data.kehaajastin === 'h' && !full() && e.data.h > 0) frame.style.height = e.data.h + 'px';
    if (e.data.kehaajastin === 'fs') {
      want = !!e.data.on;   // the last word counts: a second click before the browser has gone full screen turns it off again
      if (want && !full() && frame.requestFullscreen) frame.requestFullscreen().then(settle).catch(() => {});
      else settle();
    }
  });
  document.addEventListener('fullscreenchange', () => {
    if (!full()) frame.contentWindow.postMessage({ kehaajastin: 'full', on: false }, '*');
  });
})();
