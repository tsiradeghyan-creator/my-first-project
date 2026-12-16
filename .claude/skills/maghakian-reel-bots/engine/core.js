// Shared core for style templates: data, time helpers, drawing helpers, pencil/CAD primitives, captions, boot.
const EP = /*EPISODE*/null;
const TL = /*TIMELINE*/null;
const LOGO_SRC = /*LOGO*/"";
const W = 1080, H = 1920;
const WHITE = "#fff", GRAPH = "#111111", RED = "#D90429", BLACK = "#000";
const SANS = "'MArm'", MONO = "'MonoX'";
const SAFE_L = 90, SAFE_R = 960, CX = 525, SAFE_TOP = 360, SAFE_BOT = 1420;
const cv = document.getElementById("c"), ctx = cv.getContext("2d");

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const eOut = t => 1 - Math.pow(1 - clamp(t), 3);
const eIn = t => Math.pow(clamp(t), 3);
const eIO = t => { t = clamp(t); return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
const eExpo = t => { t = clamp(t); return t === 1 ? 1 : 1 - Math.pow(2, -10 * t); };
const eBack = (t, s = 1.25) => { t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1; };
const prog = (t, start, dur) => clamp((t - start) / dur);
function rand(seed) { let x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); }

const wt = (b, i) => TL.beats[b - 1].words[Math.min(i, TL.beats[b - 1].words.length) - 1].s;
const we = (b, i) => TL.beats[b - 1].words[Math.min(i, TL.beats[b - 1].words.length) - 1].e;
const bStart = b => TL.beats[b - 1].start;
const bEnd = b => b < TL.beats.length ? TL.beats[b].start : TL.end_card_start;
function T(ref) {
  if (typeof ref === "number") return ref;
  if (typeof ref === "string") { if (ref === "end") return TL.end_card_start; const m = ref.match(/^b(\d+)(e?)$/); return m[2] ? bEnd(+m[1]) : bStart(+m[1]); }
  return ref[2] === "e" ? we(ref[0], ref[1]) : wt(ref[0], ref[1]);
}

function font(px, weight = 800, fam = SANS) { ctx.font = `${weight} ${px}px ${fam}`; }
function txt(s, x, y, col = GRAPH, align = "left", a = 1) {
  ctx.globalAlpha = a; ctx.fillStyle = col; ctx.textAlign = align; ctx.textBaseline = "alphabetic"; ctx.fillText(s, x, y); ctx.globalAlpha = 1;
}
function rrect(x, y, w, h, r) {
  ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
function tri(cx, cy, size, col = RED, a = 1, ang = -35) {
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang * Math.PI / 180); ctx.globalAlpha = a;
  const h = size * Math.sqrt(3) / 2; ctx.beginPath(); ctx.moveTo(0, -2 * h / 3); ctx.lineTo(size / 2, h / 3); ctx.lineTo(-size / 2, h / 3); ctx.closePath();
  ctx.fillStyle = col; ctx.fill(); ctx.restore();
}

// ---------- pencil primitives (storyboard): wobbly double-pass lines drawn on with progress p
function pencilLine(x1, y1, x2, y2, p, seed = 1, col = "#3b3b3b", lw = 3, passes = 2) {
  if (p <= 0) return;
  for (let k = 0; k < passes; k++) {
    const n = 12, pts = [];
    for (let i = 0; i <= n; i++) {
      const f = i / n, j = (rand(seed * 7 + k * 31 + i) - .5) * 3.2, o = (k ? 1.6 : 0);
      const nx = -(y2 - y1), ny = x2 - x1, L = Math.hypot(nx, ny) || 1;
      pts.push([lerp(x1, x2, f) + nx / L * (j + o) , lerp(y1, y2, f) + ny / L * (j + o)]);
    }
    // overshoot past the end a little, like a real stroke
    strokePts(pts, p, col, k ? lw * .7 : lw, k ? .55 : .9);
  }
}
function strokePts(pts, p, col, lw, a = 1) {
  let len = 0; const seg = [];
  for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); len += d; }
  let left = len * clamp(p); if (left <= 0) return;
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length && left > 0; i++) { const f = Math.min(1, left / seg[i - 1]); ctx.lineTo(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)); left -= seg[i - 1]; }
  ctx.globalAlpha = a; ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.stroke(); ctx.globalAlpha = 1;
}
function pencilRect(x, y, w, h, p, seed = 1, col, lw) {      // 4 sides drawn in sequence
  const q = clamp(p) * 4;
  pencilLine(x - 6, y, x + w + 6, y, clamp(q), seed, col, lw);
  pencilLine(x + w, y - 6, x + w, y + h + 6, clamp(q - 1), seed + 1, col, lw);
  pencilLine(x + w + 6, y + h, x - 6, y + h, clamp(q - 2), seed + 2, col, lw);
  pencilLine(x, y + h + 6, x, y - 6, clamp(q - 3), seed + 3, col, lw);
}
function pencilCircle(cx, cy, r, p, seed = 1, col = "#3b3b3b", lw = 3) {
  for (let k = 0; k < 2; k++) {
    const pts = [], n = 40, a0 = rand(seed + k) * 6;
    for (let i = 0; i <= n + 3; i++) { const a = a0 + i / n * Math.PI * 2, rr = r * (1 + (rand(seed * 3 + i + k * 50) - .5) * .05) + k * 2; pts.push([cx + Math.cos(a) * rr, cy + Math.sin(a) * rr]); }
    strokePts(pts, p, col, k ? lw * .7 : lw, k ? .5 : .9);
  }
}
function hatch(x, y, w, h, p, gap = 14, col = "#777", ang = 1) {  // diagonal shading inside a box, appears with p
  if (p <= 0) return;
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  const n = Math.ceil((w + h) / gap);
  for (let i = 0; i < n * clamp(p); i++) { const o = i * gap; pencilLine(x + o, y, x + o - h * ang, y + h, 1, 900 + i, col, 1.6, 1); }
  ctx.restore();
}
function marker(pts, p, lw = 10) { strokePts(pts, p, RED, lw, .92); }   // red marker stroke
function arrowHead(x, y, ang, s, col = RED, a = 1) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.globalAlpha = a; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-s, -s * .55); ctx.lineTo(-s * .8, 0); ctx.lineTo(-s, s * .55); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); ctx.restore();
}

// ---------- paper ground with fine grain
let PAPER = null;
function paper(col = "#f7f6f3", grainA = 10) {
  if (!PAPER) {
    PAPER = document.createElement("canvas"); PAPER.width = W; PAPER.height = H; const g = PAPER.getContext("2d");
    g.fillStyle = col; g.fillRect(0, 0, W, H);
    const id = g.getImageData(0, 0, W, H);
    for (let i = 0; i < id.data.length; i += 4) { const v = (rand(i * .013) - .5) * grainA; id.data[i] += v; id.data[i + 1] += v; id.data[i + 2] += v; }
    g.putImageData(id, 0, 0);
  }
  ctx.drawImage(PAPER, 0, 0);
}

// ---------- karaoke captions for light grounds
function captionsLight(t, y = 1338, size = 56) {
  if (t >= TL.end_card_start) return;
  for (const b of TL.beats) {
    if (t < b.start - .05 || t > b.start + b.dur + .1) continue;
    const ws = b.words; let i = ws.findIndex(w => t >= w.s && t < w.e); if (i < 0) i = t < ws[0].s ? 0 : ws.length - 1;
    const chunks = []; let cur = [];
    ws.forEach((w, j) => { cur.push(j); if (cur.length === 3 || /[։,՝.?՞!]$/.test(w.w)) { chunks.push(cur); cur = []; } }); if (cur.length) chunks.push(cur);
    const ch = chunks.find(c => c.includes(i)); font(size, 800);
    const parts = ch.map(j => ws[j].w.replace(/[։,՝]$/, "")), widths = parts.map(p => ctx.measureText(p + " ").width), tot = widths.reduce((a, b) => a + b, 0);
    let x = CX - tot / 2;
    // white plate keeps captions readable over drawings
    ctx.globalAlpha = .9; ctx.fillStyle = "#fff"; rrect(x - 26, y - size - 6, tot + 40, size + 34, 14); ctx.fill(); ctx.globalAlpha = 1;
    ch.forEach((j, n) => { const act = j === i, past = ws[j].s <= t; txt(parts[n], x, y, act ? RED : (past ? GRAPH : "#b5b5b5")); x += widths[n]; });
  }
}

let LOGO = null;
window.READY = (async () => {
  for (const w of [500, 600, 700, 800]) await document.fonts.load(`${w} 40px MArm`);
  await document.fonts.load("400 40px MonoX");
  for (const f of ["400 40px Mariam", "700 40px Mariam", "italic 400 40px Mariam"]) await document.fonts.load(f);
  LOGO = new Image(); LOGO.src = LOGO_SRC; await LOGO.decode();
  if (window.setup) window.setup();
  window.seek(0); return true;
})();
if (!location.search.includes("render")) window.READY.then(() => { const st = performance.now(); (function loop() { window.seek(((performance.now() - st) / 1000) % TL.total); requestAnimationFrame(loop); })(); });
