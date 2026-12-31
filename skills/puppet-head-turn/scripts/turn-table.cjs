// NEEDS THE MiraZ PAGE (not included): it reads internal variables of that page. With another page it must be adapted.
// Shift and width of every head part at full turn and nod, relative to the collar.
// node turn-table.cjs [page.html] [yaw] [pitchUp] [pitchDown] [playwright folder]      reads the page only, writes nothing
// The mouth is a point pushed through the page's head function hw(), because the lips are drawn anew each frame.
// Replaces Reborn/tools/measure.cjs, which stops because the collar picture it looked for is gone. Collar = the page's own torso() function.
const path = require('path');
const PW = process.argv[6] || process.env.PLAYWRIGHT_DIR || 'playwright';
const { chromium } = require(PW);
const page = path.resolve(process.argv[2] || 'MiraZ.html');
const YAW = +(process.argv[3] || 34), UP = +(process.argv[4] || 21), DN = +(process.argv[5] || 19);
(async () => {
  const b = await chromium.launch({ channel: 'chrome', args: ['--use-angle=d3d11'] });
  try {
    const p = await b.newPage({ viewport: { width: 900, height: 900 } });
    p.on('pageerror', e => console.log('PAGE ERROR', e.message));
    p.setDefaultTimeout(240000); // a busy machine needs more than the usual 30 s
    await p.goto('file:///' + page.replace(/\\/g, '/'));
    await p.waitForFunction('window.ready');
    console.log(await p.evaluate(([YAW, UP, DN]) => {
      window.hold = true; auto = false;
      const NAMES = { nose: 'nose', irisL: 'irisL', irisR: 'irisR', whiteL: 'whiteL', whiteR: 'whiteR', browL: 'browL', browR: 'browR', fringe: 'fringe', crown: 'crown', side: 'side', back: 'back', bow: 'bow', bun: 'bun', catL: 'catL', catR: 'catR' };
      const bb = (m, f) => { if (!m || !m.pos) return null; let a = 1e9, z = -1e9, sx = 0, sy = 0, n = 0; for (let i = 0; i < m.n; i++) { if (f && !(m.rest && f(m.rest[2 * i], m.rest[2 * i + 1]))) continue; const x = m.pos[2 * i], y = m.pos[2 * i + 1]; if (!isFinite(x + y)) return null; a = Math.min(a, x); z = Math.max(z, x); sx += x; sy += y; n++ } return n ? { x: sx / n, y: sy / n, w: z - a } : null };
      const read = () => { const o = {}; for (const k in NAMES) o[k] = bb(V[NAMES[k]]); const F = V.face, N = V.neck; o.faceMid = bb(F, (x, y) => y > 1050 && y < 1200); o.chin = bb(F, (x, y) => y > 1500 && Math.abs(x - AX) < 30); o.neckTop = bb(N, (x, y) => y < 1500); o.neckBase = bb(N, (x, y) => y > 1640 && y < 1760); const pt = (x, y) => { const d = DEP.face(x, y), q = [0, 0]; hw(x, y, d[0] + 12, d[1], q, 3); return q }, a = pt(AX - 57, 1374), c = pt(AX, 1374), e = pt(AX + 57, 1374); o.mouth = { x: c[0], y: c[1], w: e[0] - a[0] };
        const q = [0, 0]; torso(AX, 1670, q); o.collar = { x: q[0], y: q[1], w: 1 }; return o };
      const go = q => { settle({ ...BASE, yaw: 0, pitch: 0, roll: 0, lean: 0, wind: 0, ...q }, 4); return read() };
      const z = go({}), R = { P: go({ yaw: YAW }), M: go({ yaw: -YAW }), U: go({ pitch: UP }), D: go({ pitch: -DN }) }, W = z.faceMid.w;
      const dx = (j, k) => (R[j][k].x - z[k].x - (R[j].collar.x - z.collar.x)) / W, dy = (j, k) => (z[k].y - R[j][k].y) / W, wd = (j, k) => R[j][k].w / z[k].w, f = (v, n = 3) => v.toFixed(n).padStart(8);
      const out = ['face width ' + W.toFixed(0) + ' units; collar slides ' + f((R.P.collar.x - z.collar.x) / W) + ' FW on screen at yaw +' + YAW, 'part      dx+   of nose   width     dx-   of nose   width      up    down   (FW, relative to the collar; up/down on screen, + is up)'];
      for (const k in z) { if (k == 'collar') continue; if (!z[k] || Object.values(R).some(r => !r[k])) { out.push(k.padEnd(9) + 'not in this page or hidden'); continue } out.push(k.padEnd(9) + f(dx('P', k)) + f(dx('P', k) / dx('P', 'nose'), 2) + f(wd('P', k), 2) + f(dx('M', k)) + f(dx('M', k) / dx('M', 'nose'), 2) + f(wd('M', k), 2) + f(dy('U', k)) + f(dy('D', k))) }
      return out.join('\n');
    }, [YAW, UP, DN]));
  } finally { await Promise.race([b.close(), new Promise(r => setTimeout(r, 4000))]) }
  process.exit(0)
})().catch(e => { console.error(e.message); process.exit(1) });
