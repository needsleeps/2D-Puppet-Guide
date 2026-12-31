// Paste this whole file once into the page that plays the clip (javascript tool of the browser). It downloads nothing.
// Then: await clipReady()                       -> size, length, advert?, tab hidden?
//       await sheet(span(12, 20, 1), 4)         -> one picture per second, 4 columns; take a screenshot
//       await sheet(span(12.4, 12.9, 1/30), 5, [.3,.05,.4,.5])   crop = left, top, width, height as shares 0..1
//       await cap(12.4, 13.2, 30)               -> keeps grey frames in memory for measuring
//       trk(410, 220, 40, 40)                   -> path of a 40x40 patch whose corner is at 410,220 of the FIRST kept frame
//       sheetOff()                              -> takes the sheet off the page
// Everything lives on window, because variables are lost between two calls. At most about 25 cells per call.
(() => {
  const V = () => document.querySelector('video'), wait = ms => new Promise(r => setTimeout(r, ms));
  window.clipReady = async () => {
    const v = V(); if (!v) return 'no video on this page';
    v.muted = true;
    for (let i = 0; i < 40 && (!v.videoWidth || v.readyState < 2); i++) await wait(500); // up to 20 s for the first picture
    v.pause();
    try { document.getElementById('movie_player').setPlaybackQualityRange('hd1080') } catch (e) {}
    return { advert: !!document.querySelector('.ad-showing'), length: v.duration, size: [v.videoWidth, v.videoHeight], ready: v.readyState, tabHidden: document.hidden, window: [innerWidth, innerHeight] };
  };
  // goes to t and gives back the time of the picture that is really shown (media), or null when the browser does not tell it
  window.seekTo = async (t, again) => {
    const v = V(); if (!v.paused) v.pause(); let media = null, done = false;
    if (v.requestVideoFrameCallback) v.requestVideoFrameCallback((n, m) => { media = m.mediaTime });
    const p = new Promise(r => { v.addEventListener('seeked', () => { done = true; r() }, { once: true }); setTimeout(r, 6000) });
    v.currentTime = t; await p;
    for (let i = 0; i < 40 && media === null && !document.hidden; i++) await wait(25);
    if (!again && !(done && v.readyState >= 2)) return seekTo(t, true); // the clip was still loading: once more
    return { media, ok: done && v.readyState >= 2 };
  };
  window.span = (a, b, step) => { const o = []; for (let i = 0; a + i * step <= b + 1e-6; i++) o.push(+(a + i * step + .004).toFixed(4)); return o };
  window.sheet = async (times, cols = 4, crop = [0, 0, 1, 1], width = innerWidth) => {
    const v = V(), [x, y, w, h] = crop, vw = v.videoWidth, vh = v.videoHeight; if (!vw) return 'no picture yet: call clipReady() again'; let o = document.getElementById('zz_sheet');
    if (!o) { o = document.createElement('canvas'); o.id = 'zz_sheet'; o.style.cssText = 'position:fixed;left:0;top:0;z-index:2147483647;background:#111'; document.body.appendChild(o) }
    let cw = Math.floor(width / cols), ch = Math.round(cw * h * vh / (w * vw)); const rows = Math.ceil(times.length / cols);
    o.width = cw * cols; o.height = ch * rows; const g = o.getContext('2d'), bad = [], same = []; let last = null;
    const s = document.createElement('canvas'); s.width = 64; s.height = 64; const q = s.getContext('2d', { willReadFrequently: true });
    for (let i = 0; i < times.length; i++) {
      const r = await seekTo(times[i]); if (!r.ok) bad.push(times[i]);
      const X = i % cols * cw, Y = (i / cols | 0) * ch; g.drawImage(v, x * vw, y * vh, w * vw, h * vh, X, Y, cw, ch);
      q.drawImage(v, x * vw, y * vh, w * vw, h * vh, 0, 0, 64, 64); const d = q.getImageData(0, 0, 64, 64).data;
      if (last) { let n = 0; for (let j = 0; j < d.length; j += 4) n += Math.abs(d[j] - last[j]) + Math.abs(d[j + 1] - last[j + 1]) + Math.abs(d[j + 2] - last[j + 2]); if (n / 12288 < .05) same.push(times[i]) }
      last = d; const T = (r.media ?? v.currentTime).toFixed(2) + (r.media === null ? '?' : ''); g.fillStyle = '#000'; g.fillRect(X, Y, 62, 16); g.fillStyle = '#ff0'; g.font = '13px sans-serif'; g.fillText(T, X + 3, Y + 12);
    }
    return { sheet: [o.width, o.height], fitsWindow: o.height <= innerHeight, cell: [cw, ch], failedSeeks: bad, sameAsBefore: same, advert: !!document.querySelector('.ad-showing') };
  };
  window.sheetOff = () => document.getElementById('zz_sheet')?.remove();
  // frames for measuring: grey, width W (960 = about 2 px error on a 1920 clip)
  window.cap = async (a, b, fps = 30, W = 960) => {
    const v = V(), H = Math.round(W * v.videoHeight / v.videoWidth), c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true });
    window.K = { W, H, fps, t: [], f: [], repeat: [], bad: 0 };
    const N = Math.round((b - a) * fps);
    for (let i = 0; i < N; i++) {
      const t = a + (i + .5) / fps, r = await seekTo(t); if (!r.ok) K.bad++; g.drawImage(v, 0, 0, W, H);
      const d = g.getImageData(0, 0, W, H).data, F = new Float32Array(W * H); for (let j = 0; j < F.length; j++) F[j] = .3 * d[j * 4] + .59 * d[j * 4 + 1] + .11 * d[j * 4 + 2];
      const p = K.f[K.f.length - 1]; if (p) { let s = 0; for (let j = 0; j < F.length; j += 11) s += Math.abs(F[j] - p[j]); if (s / (F.length / 11) < .05) K.repeat.push(+t.toFixed(3)) }
      K.f.push(F); K.t.push(+(r.media ?? t).toFixed(3));
    }
    const gaps = K.t.slice(1).map((q, i) => q - K.t[i]).filter(q => q > .004).sort((p, q) => p - q);
    return { frames: K.f.length, size: [W, H], clipFps: gaps.length ? +(1 / gaps[gaps.length >> 1]).toFixed(1) : null, repeated: K.repeat, failedSeeks: K.bad };
  };
  // patch path: rows [time, dx, dy, score]. score 1 = same picture; below .6 throw the row away. R = how far it may move from one frame to the next
  window.trk = (x, y, w = 40, h = 40, R = 30) => {
    const { W, H, f, t } = K, A = f[0], step = Math.max(1, Math.round(Math.sqrt(w * h / 900))), P = []; for (let j = 0; j < h; j += step) for (let i = 0; i < w; i += step) P.push([i, j]);
    const a = P.map(([i, j]) => A[(y + j) * W + x + i]), ma = a.reduce((s, q) => s + q, 0) / a.length, sa = Math.sqrt(a.reduce((s, q) => s + (q - ma) ** 2, 0)); let cx = 0, cy = 0; const out = [];
    if (sa / Math.sqrt(a.length) < 4) return 'patch too plain to follow, take one with an edge or a corner';
    f.forEach((F, n) => {
      let B = -2, bx = cx, by = cy; const at = (dx, dy) => { let s = 0, m = 0, k = 0; const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X + w > W || Y + h > H) return -2; for (const [i, j] of P) m += F[(Y + j) * W + X + i]; m /= P.length; for (let q = 0; q < P.length; q++) { const e = F[(Y + P[q][1]) * W + X + P[q][0]] - m; s += e * (a[q] - ma); k += e * e } return s / (sa * Math.sqrt(k) + 1e-6) };
      for (let dy = -R; dy <= R; dy += 2) for (let dx = -R; dx <= R; dx += 2) { const s = at(cx + dx, cy + dy); if (s > B) { B = s; bx = cx + dx; by = cy + dy } }
      const gx = bx, gy = by; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const s = at(gx + dx, gy + dy); if (s > B) { B = s; bx = gx + dx; by = gy + dy } }
      if (B > .6) { cx = bx; cy = by } out.push([t[n], bx, by, +B.toFixed(2)]);
    }); return out;
  };
  return 'ready: clipReady, sheet, span, cap, trk, sheetOff';
})();
