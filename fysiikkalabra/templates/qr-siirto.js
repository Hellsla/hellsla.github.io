/* QR transfer of progress between devices (work queue 80.2, teacher 2026-12-13, B 392). Everything runs in this browser: the
   data is made into QR codes on this screen and read by the camera of the other device; no network request, nothing stored,
   nothing in an address. The libraries are local files (vendor/qr/: qrcode.js MIT, jsQR.js Apache-2.0) fetched from this same
   site only when the student presses a button. The core is siirto.js (flTransfer): the packet is the same progress file,
   so the scanned text goes through the same checks (validate, verify, plan) and the same preview and approval as a file.

   Packet: the file's { schema, created, scope, data } as JSON, deflated when the browser can (CompressionStream), then base64url.
   One code carries one frame:  RL1.<pid>.<i>.<n>.<part>   pid = the first 8 hex of the sha-256 of the whole payload (also its
   checksum); i = 1…n; the part is at most PART characters, so that each code stays sparse enough for a phone to read.
   At most MAX_FRAMES codes; a bigger packet is not made (the student picks one course or the file). */
(() => {
  const PART = 260, MAX_FRAMES = 10, PREFIX = 'RL1', LEVEL = 'M';
  const b64 = (u8) => { let s = ''; for (let i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000)); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
  const unb64 = (t) => { const s = atob(t.replace(/-/g, '+').replace(/_/g, '/')), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; };
  const hasCS = () => typeof CompressionStream === 'function' && typeof DecompressionStream === 'function' && typeof Response === 'function';
  const pipe = async (u8, stream) => new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(stream)).arrayBuffer());
  const hex8 = async (s) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].slice(0, 4).map((b) => b.toString(16).padStart(2, '0')).join('');

  // payload text: 'Z' + base64url(deflate-raw) or 'J' + base64url(utf-8 JSON)
  const pack = async (obj) => {
    const raw = new TextEncoder().encode(JSON.stringify(obj));
    if (hasCS()) { try { return 'Z' + b64(await pipe(raw, new CompressionStream('deflate-raw'))); } catch (e) { /* plain */ } }
    return 'J' + b64(raw);
  };
  // the inflated size is capped while reading, so that a small hostile packet cannot grow without limit
  const unpack = async (text, max) => {
    const kind = text[0], bytes = unb64(text.slice(1));
    if (kind === 'J') { if (bytes.length > max) throw new Error('big'); return new TextDecoder('utf-8', { fatal: true }).decode(bytes); }
    if (kind !== 'Z' || !hasCS()) throw new Error('broken');
    const reader = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader(), parts = [];
    let n = 0;
    for (;;) { const r = await reader.read(); if (r.done) break; n += r.value.length; if (n > max) { reader.cancel(); throw new Error('big'); } parts.push(r.value); }
    const all = new Uint8Array(n); let o = 0; parts.forEach((p) => { all.set(p, o); o += p.length; });
    return new TextDecoder('utf-8', { fatal: true }).decode(all);
  };
  const frames = async (obj) => {
    const payload = await pack(obj), n = Math.ceil(payload.length / PART);
    if (n > MAX_FRAMES) return null;
    const pid = await hex8(payload), out = [];
    for (let i = 0; i < n; i++) out.push([PREFIX, pid, i + 1, n, payload.slice(i * PART, (i + 1) * PART)].join('.'));
    return out;
  };
  const parseFrame = (t) => {
    const m = /^RL1\.([0-9a-f]{8})\.(\d{1,2})\.(\d{1,2})\.([A-Za-z0-9_-]{1,400})$/.exec(t);
    if (!m) return null;
    const i = +m[2], n = +m[3];
    return i >= 1 && i <= n && n <= MAX_FRAMES ? { pid: m[1], i, n, part: m[4] } : null;
  };

  const base = (() => { try { return document.currentScript.src.replace(/[^/]*$/, '') + 'vendor/qr/'; } catch (e) { return 'vendor/qr/'; } })();
  const loaded = {};
  const load = (name) => loaded[name] || (loaded[name] = new Promise((ok, no) => {
    const s = document.createElement('script'); s.src = base + name; s.onload = ok; s.onerror = () => { delete loaded[name]; no(new Error('load')); }; document.head.append(s);
  }));

  // one code as a canvas: black modules on white with a quiet zone of four, whatever the colour scheme of the page
  const draw = (text, size) => {
    const q = window.qrcode(0, LEVEL); q.addData(text, 'Byte'); q.make();
    const n = q.getModuleCount(), total = n + 8, px = Math.max(3, Math.floor(size / total)), cv = document.createElement('canvas');
    cv.width = cv.height = total * px;
    const c = cv.getContext('2d'); c.fillStyle = '#fff'; c.fillRect(0, 0, cv.width, cv.height); c.fillStyle = '#000';
    for (let r = 0; r < n; r++) for (let k = 0; k < n; k++) if (q.isDark(r, k)) c.fillRect((k + 4) * px, (r + 4) * px, px, px);
    return cv;
  };

  const mount = (ctx) => {
    const { X, S, el, btn, row, body, say, fail, status, getScope, show } = ctx;
    const showB = btn(S('siirto_qr_show')), scanB = btn(S('siirto_qr_scan'));
    row.append(showB, scanB);
    body.insertBefore(Object.assign(el('p', 'siirto-note', S('siirto_qr_note'))), status);
    const panel = el('div', 'siirto-qr'); panel.hidden = true; body.insertBefore(panel, status.nextSibling);
    // session: which press of a button the panel belongs to; a camera granted or a library loaded for an earlier one is dropped
    let stream = null, timer = 0, session = 0;
    const stopCam = () => { session++; if (timer) { clearInterval(timer); timer = 0; } if (stream) { stream.getTracks().forEach((t) => t.stop()); stream = null; } };
    const close = () => { stopCam(); panel.hidden = true; panel.replaceChildren(); };
    window.addEventListener('pagehide', stopCam);

    // ---- show: the codes one at a time, with Edellinen / Seuraava ----
    showB.addEventListener('click', async () => {
      if (ctx.busy()) return; close();
      const mine = session;
      try {
        const scope = getScope(), data = X.collect(scope, true);
        if (!data) { say(S('siirto_empty'), 'no'); return; }
        await load('qrcode.js');
        const fr = await frames({ schema: X.SCHEMA, created: new Date().toISOString(), scope: scope ? [...scope] : 'all', data });
        if (mine !== session) return;
        if (!fr) { say(S('siirto_qr_big'), 'no'); return; }
        say('');
        let i = 0;
        const head = el('h3', null), help = el('p', 'siirto-qr-help', S('siirto_qr_how', { n: fr.length })), holder = el('div', 'siirto-qr-code');
        const prev = btn(S('siirto_qr_prev')), next = btn(S('siirto_qr_next')), done = btn(S('siirto_qr_close')), nav = el('div', 'work-row');
        nav.append(prev, next, done);
        const paint = () => {
          const t = S('siirto_qr_title', { i: i + 1, n: fr.length }); head.textContent = t;
          const cv = draw(fr[i], Math.min(320, Math.max(200, Math.floor(panel.clientWidth) || 280)));
          cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', S('siirto_qr_alt', { i: i + 1, n: fr.length }));
          holder.replaceChildren(cv); prev.disabled = i === 0; next.disabled = i === fr.length - 1;
        };
        prev.addEventListener('click', () => { if (i > 0) { i--; paint(); } });
        next.addEventListener('click', () => { if (i < fr.length - 1) { i++; paint(); } });
        done.addEventListener('click', close);
        panel.replaceChildren(head, holder, nav, help); panel.hidden = false; paint();
      } catch (e) { fail(e); }
    });

    // ---- scan: the camera starts only now; frames are read in memory and never kept ----
    scanB.addEventListener('click', async () => {
      if (ctx.busy()) return; close();
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { say(S('siirto_qr_nocamera'), 'no'); return; }
      say('');
      const info = el('p', 'siirto-qr-help', S('siirto_qr_scan_help')), prog = el('p', 'siirto-qr-progress'), video = el('video', 'siirto-qr-video');
      video.setAttribute('playsinline', ''); video.muted = true; video.setAttribute('aria-hidden', 'true');
      const stop = btn(S('siirto_qr_stop')); stop.addEventListener('click', close);
      panel.replaceChildren(info, video, prog, stop); panel.hidden = false; prog.setAttribute('aria-live', 'polite');
      const mine = session;
      let cam;
      try {
        await load('jsQR.js');
        if (mine !== session) return;
        cam = await navigator.mediaDevices.getUserMedia({ video: { facingMode: { ideal: 'environment' } }, audio: false });
      } catch (e) { if (mine !== session) return; close(); say(S(e && e.message === 'load' ? 'siirto_failed' : 'siirto_qr_denied'), 'no'); return; }
      if (mine !== session) { cam.getTracks().forEach((t) => t.stop()); return; }
      stream = cam;
      video.srcObject = stream; try { await video.play(); } catch (e) { /* the frames still arrive */ }
      const cv = document.createElement('canvas'), c = cv.getContext('2d', { willReadFrequently: true });
      let pid = '', total = 0, got = {}, busyDecode = false;
      const finish = async () => {
        stopCam();
        try {
          const payload = Array.from({ length: total }, (_, k) => got[k + 1]).join('');
          if (await hex8(payload) !== pid) throw new Error('broken');
          const obj = X.parse(await unpack(payload, X.MAX_BYTES));
          if (!X.is.obj(obj) || !X.is.obj(obj.data)) throw new Error('broken');
          const sha = await X.sha256(JSON.stringify(obj.data));
          const text = JSON.stringify({ format: X.FORMAT, schema: obj.schema, created: obj.created, scope: obj.scope, sha256: sha, data: obj.data });
          panel.hidden = true; panel.replaceChildren();
          await show(async () => text, S('siirto_qr_name'));
        } catch (e) { close(); say(S(e && e.message === 'big' ? 'siirto_big' : 'siirto_qr_bad'), 'no'); }
      };
      timer = setInterval(() => {
        if (busyDecode || !video.videoWidth) return;
        busyDecode = true;
        try {
          const w = Math.min(720, video.videoWidth), h = Math.round(video.videoHeight * w / video.videoWidth);
          cv.width = w; cv.height = h; c.drawImage(video, 0, 0, w, h);
          const r = window.jsQR(c.getImageData(0, 0, w, h).data, w, h, { inversionAttempts: 'dontInvert' });
          if (r && /^RL([2-9]|[1-9]\d+)\./.test(r.data)) { prog.textContent = S('siirto_newer'); return; }
          const f = r && parseFrame(r.data);
          if (!f) return;
          if (pid && (f.pid !== pid || f.n !== total)) { prog.textContent = S('siirto_qr_mismatch'); return; }
          if (!pid) { pid = f.pid; total = f.n; }
          if (got[f.i]) return;
          got[f.i] = f.part;
          const have = Object.keys(got).length;
          prog.textContent = S('siirto_qr_progress', { got: have, n: total });
          if (have === total) { clearInterval(timer); timer = 0; finish(); }
        } catch (e) { /* a frame that cannot be read is skipped */ } finally { busyDecode = false; }
      }, 160);
    });
  };

  window.flQR = { mount, frames, unpack, parseFrame, PART, MAX_FRAMES };
})();
