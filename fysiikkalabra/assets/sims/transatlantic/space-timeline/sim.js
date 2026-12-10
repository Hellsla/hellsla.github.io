// Interactive space timeline (Transatlantic Space Camp, lesson 1). Seven events; each is a button that opens a picture, a short
// text and a credit line under it (one open at a time; aria-expanded). No canvas, no motion, no request outside the page, nothing
// stored or sent. The texts are English only (the course page is English). The static figure #fig-timeline stays in the page as
// the no-JS fallback and is hidden once this script has built the list. Dates are the ones on the lesson page or on the NASA pages
// it lists under Sources; the Artemis I photo credit is from NASA's Artemis I page.
new p5((p) => {
  const NASA = 'NASA content is generally not subject to copyright in the United States; NASA is acknowledged as the source. ';
  const EV = [
    { y: '1969', n: 'Apollo 11', s: 'First people land on the Moon', img: 'apollo-11.svg', w: 320, h: 180,
      t: 'Apollo 11 landed on the Moon on 20 July 1969. It carried three people, and it was the first crewed landing on the Moon.',
      c: 'Drawing made for this course, not a photo. Facts: NASA, “Apollo 11 Mission Overview”.' },
    { y: '1972', n: 'Apollo 17', s: 'Last Apollo mission to land', img: 'apollo-17.svg', w: 320, h: 180,
      t: 'Apollo 17, in December 1972, was the last Apollo mission to land. Seven Apollo missions set out to land on the Moon between 1969 and 1972, and six landed. Apollo 13 did not.',
      c: 'Drawing made for this course, not a photo. Facts: NASA, “Apollo 17”.' },
    { y: '1990', n: 'Hubble', s: 'Space telescope is launched', img: 'hubble.svg', w: 320, h: 180,
      t: 'Hubble was launched on 24 April 1990. It is a telescope with instruments that orbits Earth, so the air does not blur what it sees.',
      c: 'Drawing made for this course, not a photo. Facts: NASA, “Hubble Space Telescope”.' },
    { y: '1998', n: 'Space station', s: 'First piece is launched', img: 'iss.webp', w: 640, h: 246,
      alt: 'The International Space Station seen from above: a long horizontal truss with large brown solar panel wings on both sides, over white clouds and dark land.',
      t: 'The first piece of the International Space Station was launched in 1998. More pieces followed. The photo shows the station in 2011, when many of them had been joined.',
      c: 'Photo: NASA, taken from Space Shuttle Endeavour (STS-134), 29 May 2011. Source: nasa.gov, “International Space Station” (image article). Resized and cropped. ' + NASA },
    { y: '2000', n: 'Space station', s: 'People live there without a break', img: 'iss.webp', w: 640, h: 246,
      alt: 'The International Space Station seen from above, with its long truss and large brown solar panel wings.',
      t: 'Since November 2000, people have lived on the space station without a break. Today there are usually seven people on board, from several countries.',
      c: 'Photo: NASA, taken from Space Shuttle Endeavour (STS-134), 29 May 2011. Source: nasa.gov, “International Space Station” (image article). Resized and cropped. ' + NASA },
    { y: '2021', n: 'Ingenuity', s: 'First powered flight on Mars', img: 'perseverance.webp', w: 560, h: 476,
      alt: 'A six-wheeled Mars rover standing on pale, rocky orange ground under a hazy salmon-coloured sky.',
      t: 'On 19 April 2021, the robot helicopter Ingenuity made the first powered flight on another planet. The photo does not show Ingenuity. It shows Perseverance, a rover that works on Mars today.',
      c: 'Photo: NASA/JPL-Caltech/MSSS. Perseverance self-portrait at “Lac de Charmes”, 11 March 2026. Source: nasa.gov, “Perseverance Stuns in New Selfie”. Resized. ' + NASA },
    { y: '2022', n: 'Artemis I', s: 'Uncrewed test flight to the Moon', img: 'artemis-launch.webp', w: 640, h: 450,
      alt: 'At night, a tall orange and white rocket lifts off between lightning towers, with bright flame and smoke clouds under it.',
      t: 'Artemis I was a test flight with no people on board. It was launched on 16 November 2022 and flew until 11 December 2022. The rocket and its Orion spacecraft lifted off from Launch Complex 39B in Florida.',
      c: 'Photo: NASA/Bill Ingalls, 16 November 2022. Source: nasa.gov, “Artemis I”. Cropped and resized. ' + NASA },
  ];
  p.setup = () => {
    p.noCanvas(); p.noLoop();
    const root = document.getElementById('sim-root');
    const base = root.dataset.base || '';
    const list = document.createElement('ol'); list.className = 'stl';
    const btns = [];
    const state = (open) => { window.simState = { open: open < 0 ? '' : EV[open].y + ' ' + EV[open].n, index: open }; };
    const set = (i) => {
      btns.forEach((b, k) => {
        const on = k === i;
        b.setAttribute('aria-expanded', on ? 'true' : 'false');
        b.parentElement.querySelector('.stl-panel').hidden = !on;
        b.parentElement.classList.toggle('is-open', on);
      });
      state(i);
    };
    EV.forEach((e, i) => {
      const li = document.createElement('li'); li.className = 'stl-item';
      const b = document.createElement('button'); b.type = 'button'; b.className = 'stl-btn';
      b.id = 'stl-b' + i; b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', 'stl-p' + i);
      b.innerHTML = '<span class="stl-dot" aria-hidden="true"></span><span class="stl-year"></span><span class="stl-txt"><strong></strong><span></span></span>';
      b.querySelector('.stl-year').textContent = e.y; b.querySelector('strong').textContent = e.n; b.querySelector('.stl-txt > span').textContent = e.s;
      const pan = document.createElement('div'); pan.className = 'stl-panel'; pan.id = 'stl-p' + i; pan.hidden = true;
      pan.setAttribute('role', 'region'); pan.setAttribute('aria-labelledby', b.id);
      const fig = document.createElement('figure'); fig.className = 'stl-fig';
      const img = document.createElement('img'); img.src = base + 'img/' + e.img; img.width = e.w; img.height = e.h; img.loading = 'lazy'; img.decoding = 'async';
      img.alt = e.alt || (e.img.endsWith('.svg') ? '' : ''); if (e.img.endsWith('.svg')) img.alt = ({ 'apollo-11.svg': 'A drawing of a lander standing on the grey Moon, with Earth in the black sky.', 'apollo-17.svg': 'A drawing of a small two-seat rover on the grey Moon beside tracks in the dust.', 'hubble.svg': 'A drawing of a telescope with two solar panels in orbit above the curved edge of Earth.' })[e.img];
      const cap = document.createElement('figcaption'); cap.textContent = e.c;
      fig.append(img, cap);
      const tx = document.createElement('p'); tx.className = 'stl-text'; tx.textContent = e.t;
      pan.append(fig, tx);
      b.addEventListener('click', () => set(b.getAttribute('aria-expanded') === 'true' ? -1 : i));
      b.addEventListener('keydown', (ev) => {
        const d = ev.key === 'ArrowDown' ? 1 : ev.key === 'ArrowUp' ? -1 : 0;
        if (d) { ev.preventDefault(); btns[(i + d + btns.length) % btns.length].focus(); }
      });
      btns.push(b); li.append(b, pan); list.append(li);
    });
    root.append(list); state(-1);
    const f = document.getElementById('fig-timeline'); if (f) f.hidden = true;
  };
  p.draw = () => {};
});
