/* Luokkahuonetyökalut, PR 3 (work queue 79.3): the randomness and the splitting of the lucky wheel and the group
   maker, in one small file with no dependencies. Pure functions; nothing is stored and nothing is sent.
   Without a seed the numbers come from the browser's crypto.getRandomValues. A test (and only a test) fixes the seed
   with LuokkaRandom.use(seed): the same seed gives the same draw, so a draw can be checked exactly (mulberry32).
   This is Luokkahuonetyökalut's own code. The wheel of Ruukkitaulu (tyokalut/luokkanaytto.html) is left as it is and is not shared
   with this file: sharing would change a file that other tools and test_onnenpyora.py depend on. */
(() => {
  'use strict';

  function mulberry32(seed) {
    let a = seed >>> 0;
    return () => {
      a = (a + 0x6D2B79F5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function cryptoFloat() {
    const c = typeof crypto !== 'undefined' && crypto.getRandomValues ? crypto : null;
    if (!c) return Math.random();
    const u = new Uint32Array(1);
    c.getRandomValues(u);
    return u[0] / 4294967296;
  }

  let source = cryptoFloat;
  const use = (seed) => { source = seed == null ? cryptoFloat : mulberry32(seed); };
  const float = () => source();
  const int = (n) => Math.floor(source() * n);              // 0 .. n-1

  // Fisher–Yates on a copy: every order is equally likely
  function shuffle(list) {
    const a = list.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = int(i + 1);
      const t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  // Sizes of the groups of n people: by number of groups, or by size. The sizes differ by at most one (the larger groups
  // come first): 10 people in 3 groups -> 4, 3, 3; by size 4 -> 3 groups -> 4, 3, 3.
  // Returns null when the request is impossible (a group would be empty).
  function sizes(n, o) {
    n = Math.floor(n);
    let g = o.groups != null ? Math.floor(o.groups) : Math.ceil(n / Math.max(1, Math.floor(o.size)));
    if (!(n >= 1) || !(g >= 1) || g > n) return null;
    const base = Math.floor(n / g), extra = n % g;
    return Array.from({ length: g }, (_, i) => base + (i < extra ? 1 : 0));
  }

  // items shuffled and dealt into groups of the given sizes
  function deal(items, sz) {
    const mixed = shuffle(items);
    const out = []; let k = 0;
    for (const s of sz) { out.push(mixed.slice(k, k + s)); k += s; }
    return out;
  }

  // m people over tables with the given seat counts (caps), as evenly as the seats allow: a table is given one more only while
  // it has the fewest. Which of equal tables gets the extra one is random. Returns sizes per table, or null if m > seats.
  function spread(m, caps) {
    const total = caps.reduce((a, b) => a + b, 0);
    if (m > total || m < 0) return null;
    const order = shuffle(caps.map((_, i) => i)), sz = caps.map(() => 0);
    for (let k = 0; k < m; k++) {
      let best = -1;
      for (const i of order) if (sz[i] < caps[i] && (best < 0 || sz[i] < sz[best])) best = i;
      sz[best]++;
    }
    return sz;
  }

  // the wheel: which option (index into n) is drawn, and where the wheel stops. The drawn option is decided first (all
  // equally likely); the angle is then chosen inside its segment, never on an edge. angle = degrees clockwise from the top.
  function wheelStop(n, current, spins) {
    const k = int(n), seg = 360 / n;
    const inside = (0.12 + 0.76 * float()) * seg;            // 12 %..88 % of the segment
    const target = -(k * seg + inside);                      // wheel angle that puts the point at the top
    const delta = (((target - current) % 360) + 360) % 360;
    return { index: k, angle: current + spins * 360 + delta };
  }
  // the segment under the pointer when the wheel stands at angle (the inverse of wheelStop)
  function wheelAt(n, angle) {
    const a = (((-angle) % 360) + 360) % 360;
    return Math.min(n - 1, Math.floor(a / (360 / n)));
  }

  window.LuokkaRandom = { mulberry32, use, float, int, shuffle, sizes, spread, deal, wheelStop, wheelAt };
})();
