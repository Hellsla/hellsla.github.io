(() => { const s = document.querySelector('.tile-start[data-state=doing]'); if (!s || innerWidth >= 600) return;
  const li = document.querySelector('.tiles>li'); li.classList.add('is-here');
  const d = document.createElement('div'); d.className = 'mock-go';
  d.innerHTML = '<a href="fy1-2.html#selita">Jatka</a><span><strong>Luku 2 · Suureet, yksiköt ja SI-järjestelmä</strong>vaihe 4/7 Teoria</span>'; li.append(d); })();
