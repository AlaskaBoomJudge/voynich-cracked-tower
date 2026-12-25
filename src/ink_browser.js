// Ink and layout measurement on the archive.org page images, run inside a browser.
//
// There is no image library in this project's Python, so the pixels are read in
// the browser: open one page image directly, e.g.
//   https://archive.org/download/TheVoynichManuscript/page/n190.jpg
// paste this file into the console, then call for example
//   const r = await analyze2(190)        // lines and words of leaf 190
//   const c = await coreLines(190, 4)    // word starts from the x-height band only
// Other leaves load from the same host, so the canvas stays readable.
//
// What it does: finds the page tilt, finds text lines from the row profile, cuts
// each line into words at gaps of 6 px or more, fits the left margin as a straight
// line, and measures each word's ink against the vellum immediately around it.
//
// What was learned (2026-11-20, leaves 182-204, 1,009 lines):
//   * Mid-line segmentation is sound (checked by drawing the boxes over the page).
//   * Ink darkness is NOT usable from these scans. Shading near the binding
//     dominates and flips between left and right pages, and it is worst at line
//     starts and ends.
//   * Word and gap sizes at line edges are unreliable for the same reason.
//   * coreLines was first run with an earlier version of the line finder (same
//     method); here it calls analyze2.

window.analyze2 = async (leaf) => {
  const url = location.href.replace(/page=n\d+\.jpg/, 'page=n' + leaf + '.jpg');
  const img = new Image(); img.src = url; await img.decode();
  const W = img.naturalWidth, H = img.naturalHeight;
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d'); g.drawImage(img, 0, 0);
  const d = g.getImageData(0, 0, W, H).data;
  const L = new Float32Array(W * H);
  for (let i = 0; i < W * H; i++) L[i] = 0.299 * d[4 * i] + 0.587 * d[4 * i + 1] + 0.114 * d[4 * i + 2];
  // vellum brightness from the middle of the page; ink is 42 levels darker
  const hist = new Uint32Array(256);
  for (let y = (H * 0.3) | 0; y < H * 0.7; y += 2) for (let x = (W * 0.3) | 0; x < W * 0.7; x += 2) hist[L[y * W + x] | 0]++;
  let tot = 0; hist.forEach(v => tot += v); let acc = 0, bg = 0;
  for (let v = 0; v < 256; v++) { acc += hist[v]; if (acc >= tot * 0.6) { bg = v; break; } }
  const thr = bg - 42, xc = W / 2;
  const ink = new Uint8Array(W * H);
  for (let i = 0; i < W * H; i++) ink[i] = (L[i] < thr && L[i] > 25) ? 1 : 0;
  // rough left and right limits of the text block from column density
  const col = new Float32Array(W);
  for (let x = 0; x < W; x++) { let n = 0; for (let y = (H * 0.05) | 0; y < H * 0.95; y++) n += ink[y * W + x]; col[x] = n; }
  const sm = new Float32Array(W);
  for (let x = 0; x < W; x++) { let s = 0, k = 0; for (let j = -4; j <= 4; j++) if (x + j >= 0 && x + j < W) { s += col[x + j]; k++; } sm[x] = s / k; }
  const mid = Array.from(sm.slice((W * 0.35) | 0, (W * 0.65) | 0)).sort((a, b) => a - b); const med = mid[mid.length >> 1];
  let xL = 0, xR = W - 1;
  for (let x = (W * 0.04) | 0; x < W * 0.6; x++) { let ok = true; for (let j = 0; j < 15; j++) if (sm[x + j] < 0.3 * med) { ok = false; break; } if (ok) { xL = x; break; } }
  for (let x = (W * 0.97) | 0; x > W * 0.4; x--) { let ok = true; for (let j = 0; j < 15; j++) if (sm[x - j] < 0.3 * med || sm[x - j] > 3 * med) { ok = false; break; } if (ok) { xR = x; break; } }
  const xa = Math.max(0, xL - 24), xb = Math.min(W - 1, xR + 14);
  const x0s = (xa + (xb - xa) * 0.15) | 0, x1s = (xa + (xb - xa) * 0.85) | 0;
  // tilt: the shear that makes the row profile sharpest
  const profile = (s) => { const r = new Float32Array(H); for (let x = x0s; x < x1s; x++) { const off = s * (x - xc); for (let y = 0; y < H; y++) { const yy = Math.round(y + off); if (yy >= 0 && yy < H && ink[yy * W + x]) r[y]++; } } return r; };
  let best = 0, bestV = -1;
  for (let s = -0.06; s <= 0.0601; s += 0.004) { const r = profile(s); let m = 0, v = 0; for (let y = 0; y < H; y++) m += r[y]; m /= H; for (let y = 0; y < H; y++) v += (r[y] - m) ** 2; if (v > bestV) { bestV = v; best = s; } }
  const s = best, row = profile(s);
  const rs = new Float32Array(H); for (let y = 2; y < H - 2; y++) rs[y] = (row[y - 2] + row[y - 1] + row[y] + row[y + 1] + row[y + 2]) / 5;
  const sorted = Array.from(rs).sort((a, b) => a - b); const p90 = sorted[(H * 0.9) | 0];
  const findPeaks = (half) => { const pk = []; for (let y = half; y < H - half; y++) { if (rs[y] < 0.25 * p90) continue; let mx = true; for (let j = -half; j <= half; j++) if (rs[y + j] > rs[y]) { mx = false; break; } if (mx && (!pk.length || y - pk[pk.length - 1] > half)) pk.push(y); } return pk; };
  const p0 = findPeaks(8); const g0 = p0.slice(1).map((p, i) => p - p0[i]).sort((a, b) => a - b); const pitch = g0[g0.length >> 1] || 24;
  const peaks = findPeaks(Math.round(pitch * 0.42));
  // darkest 30% of a blob's ink pixels
  const dark = (arr) => { arr.sort((a, b) => a - b); const k = Math.max(1, Math.round(arr.length * 0.3)); let t = 0; for (let i = 0; i < k; i++) t += arr[i]; return t / k; };
  let lines = [];
  for (let i = 0; i < peaks.length; i++) {
    const y0 = Math.round(i && peaks[i] - peaks[i - 1] < 1.6 * pitch ? (peaks[i - 1] + peaks[i]) / 2 : peaks[i] - pitch / 2);
    const y1 = Math.round(i < peaks.length - 1 && peaks[i + 1] - peaks[i] < 1.6 * pitch ? (peaks[i] + peaks[i + 1]) / 2 : peaks[i] + pitch / 2);
    const cols = [];
    for (let x = xa; x <= xb; x++) { const off = s * (x - xc); const il = []; let bs = 0, bn = 0; for (let y = y0; y < y1; y++) { const yy = Math.round(y + off); if (yy < 0 || yy >= H) continue; const v = L[yy * W + x]; if (ink[yy * W + x]) il.push(v); else if (v > 25) { bs += v; bn++; } } cols.push({ il, bs, bn }); }
    const subs = []; let st = -1;
    for (let k = 0; k <= cols.length; k++) { const on = k < cols.length && cols[k].il.length > 0; if (on && st < 0) st = k; if (!on && st >= 0) { let il = [], bs = 0, bn = 0; for (let j = st; j < k; j++) { il = il.concat(cols[j].il); bs += cols[j].bs; bn += cols[j].bn; } if (il.length >= 3) subs.push({ x0: st + xa, x1: k - 1 + xa, il, bs, bn }); st = -1; } }
    const words = []; const G = 6;
    for (const b of subs) { const w = words[words.length - 1]; if (w && b.x0 - w.x1 - 1 < G) { w.x1 = b.x1; w.subs.push(b); } else words.push({ x0: b.x0, x1: b.x1, subs: [b] }); }
    const ws = [];
    for (const w of words) {
      let il = [], bs = 0, bn = 0; for (const b of w.subs) { il = il.concat(b.il); bs += b.bs; bn += b.bn; }
      if (il.length < 8 || w.x1 - w.x0 >= 220 || bn < 5) continue;
      const lb = bs / bn;                                   // vellum brightness around this word
      const o = { x0: w.x0, x1: w.x1, n: il.length, con: lb - dark(il.slice()), nsub: w.subs.length };
      const f = w.subs[0];
      if (w.subs.length >= 2 && f.il.length >= 6 && f.x1 - f.x0 >= 2) { let rest = []; for (const b of w.subs.slice(1)) rest = rest.concat(b.il); if (rest.length >= 6) { o.first = lb - dark(f.il.slice()); o.rest = lb - dark(rest); o.fw = f.x1 - f.x0 + 1; } }
      ws.push(o);
    }
    if (ws.length >= 3) lines.push({ y: peaks[i], words: ws });
  }
  // left margin: the straight line x = a + b*y that most word starts sit on
  let bb = 0, ba = 0, bn = -1;
  const cand = []; for (const l of lines) for (const w of l.words.slice(0, 3)) cand.push([w.x0, l.y]);
  for (let b = -0.06; b <= 0.0601; b += 0.004) { const h = new Map(); for (const [x, y] of cand) { const k = Math.round((x - b * y) / 4); h.set(k, (h.get(k) || 0) + 1); } for (const [k, n] of h) { const n2 = n + (h.get(k + 1) || 0); if (n2 > bn) { bn = n2; bb = b; ba = (k + 0.5) * 4; } } }
  for (const l of lines) { const m = ba + bb * l.y; let i = l.words.findIndex(w => w.x0 > m - 10); if (i < 0) i = 0; l.star = i > 0; l.words = l.words.slice(i); l.indent = l.words.length ? l.words[0].x0 - m : 0; }
  lines = lines.filter(l => l.words.length >= 4);
  return { leaf, W, H, bg, skew: s, pitch, margin: [ba, bb], lines, ink, L };
};

// Word starts and ends using only the band of rows around each line's centre, so
// tall glyphs from the line below and tails from the line above are not counted.
window.coreLines = async (leaf, halfBand) => {
  const r0 = await window.analyze2(leaf);
  const { W, H, ink } = r0, xc = W / 2, s = r0.skew, [ba, bb] = r0.margin;
  const out = [];
  for (const l of r0.lines) {
    const xa = Math.round(ba + bb * l.y) - 6, xb = l.words[l.words.length - 1].x1 + 4;
    const on = [];
    for (let x = xa; x <= xb; x++) { const off = s * (x - xc); let n = 0; for (let y = l.y - halfBand; y <= l.y + halfBand; y++) { const yy = Math.round(y + off); if (yy >= 0 && yy < H) n += ink[yy * W + x]; } on.push(n > 0); }
    const starts = [], ends = []; let st = -1, lastEnd = -99;
    for (let k = 0; k <= on.length; k++) { const o = k < on.length && on[k]; if (o && st < 0) st = k; if (!o && st >= 0) { if (st - lastEnd - 1 >= 6 || !starts.length) { starts.push(st + xa); ends.push(k - 1 + xa); } else ends[ends.length - 1] = k - 1 + xa; lastEnd = k - 1; st = -1; } }
    const keep = starts.map((x, i) => [x, ends[i]]).filter(([a, b]) => b - a >= 5);
    out.push({ y: l.y, starts: keep.map(q => q[0]), ends: keep.map(q => q[1]) });
  }
  return { P: r0.pitch, lines: out };
};
