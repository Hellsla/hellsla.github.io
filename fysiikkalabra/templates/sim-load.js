/* Loads a lesson page's simulation later (work queue 117.6, UX-14): p5.min.js is over 200 kB compressed and was asked for
   before the page was usable. Inline in the sim section (scripts/simload.py); data-sim lists the files in the order they
   run. They load when the simulation comes near the screen, at once for ?demo, and otherwise when the page has finished
   loading and the browser is idle, so the picture is ready before the reader gets there. window.flSimLoaded resolves when
   they have run (inquiry.js and offline.js wait for it). Until the picture is there the card keeps its measured height
   (--sim-h, site.css and scripts/simload.py), so nothing under it jumps; a file that fails gives the room back. Nothing is
   stored or sent. */
(() => {
  const tag = document.currentScript, files = tag.dataset.sim.split(' '), sim = tag.closest('section');
  const root = sim.querySelector('#sim-root'), release = () => root && root.removeAttribute('style');   // nothing to hold room for
  let started = false, done;
  window.flSimLoaded = new Promise((resolve) => { done = resolve; });
  const load = () => {
    if (started) return;
    started = true;
    files.forEach((src, i) => {
      const s = document.createElement('script');
      s.src = src; s.async = false;                              // downloaded together, run in this order
      s.onerror = release;
      if (i === files.length - 1) { s.onload = () => done(); s.onerror = () => { release(); done(); }; }
      document.body.appendChild(s);
    });
  };
  const idle = () => (window.requestIdleCallback ? window.requestIdleCallback(load, { timeout: 2000 }) : setTimeout(load, 200));
  if (/[?&]demo\b/.test(location.search) || !('IntersectionObserver' in window)) return load();
  new IntersectionObserver((seen, observer) => { if (seen.some((e) => e.isIntersecting)) { observer.disconnect(); load(); } }, { rootMargin: '1500px 0px' }).observe(sim);
  if (document.readyState === 'complete') idle(); else window.addEventListener('load', idle);
})();
