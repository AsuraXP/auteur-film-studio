// Shared 2D scene language for Why Silence Has a Pitch.
// Every shot is deterministic in shot-local time; the red point is one object at a time.
import {
  E, COATS, mood, S, backdrop, fillRect, rr, circle, seg, poly,
  alpha, linGrad, radGrad, glow, text, FONTS, clamp, ease, prog,
} from '/kit/engine/core.js';
import { drawFigure, breathe, autoBlink, mixPose, POSES } from '/kit/engine/rig2d.js';

const W = E.W;
const H = E.H;
const M = () => mood('night');
const RED = () => S().ui.accent;
const WHITE = () => S().feature;
const COLD = () => M().key;

const VISUALS = [
  'city', 'room', 'recorder', 'room', 'radiator', 'split', 'profile', 'blinds', 'wave', 'city',
  'quiet', 'ear', 'radiator-wave', 'cochlea', 'signal', 'brain', 'wave', 'signal', 'quiet', 'room',
  'ear', 'source', 'spectrum', 'pair', 'spectrum', 'window', 'mask', 'profile', 'brain', 'quiet',
  'pair', 'window', 'brain', 'signal', 'radiator', 'room', 'recorder', 'city', 'room', 'final',
];

function camera(g, t, dur, amount = 0.035, drift = 0) {
  const k = ease.sine(clamp(t / Math.max(0.1, dur)));
  g.translate(W / 2 + drift * k, H / 2);
  g.scale(1 + amount * k, 1 + amount * k);
  g.translate(-W / 2, -H / 2);
}

function redPoint(g, x, y, r = 8, a = 1) {
  if (a <= 0.01) return;
  const rr0 = r * 1.45;
  glow(g, x, y, rr0 * 7, RED(), 0.27 * a);
  circle(g, x, y, rr0, alpha(RED(), a));
  circle(g, x, y, Math.max(1.8, rr0 * 0.28), alpha(WHITE(), 0.92 * a));
}

function drawRain(g, t, seed = 0, count = 34) {
  const M0 = M();
  g.save();
  for (let i = 0; i < count; i++) {
    const x = ((i * 173 + seed * 71 + t * (42 + (i % 5) * 11)) % (W + 120)) - 60;
    const y = (i * 97 + seed * 29) % H;
    seg(g, [[x, y], [x - 13, y + 42]], 1.4, alpha(M0.key, 0.11 + (i % 4) * 0.018));
  }
  g.restore();
}

function drawCity(g, t, seed = 0) {
  const P = M();
  backdrop(g, P.sky);
  // Distant rooftops establish depth without introducing a second warm practical.
  fillRect(g, 0, 720, W, 360, P.dark);
  for (let i = 0; i < 13; i++) {
    const x = i * 158 - 72;
    const bw = 115 + (i * 37 % 72);
    const bh = 280 + (i * 103 + seed * 41) % 530;
    const top = H - bh;
    fillRect(g, x, top, bw, bh, i % 3 === 0 ? P.wall : P.dark);
    fillRect(g, x + 8, top + 12, bw - 16, bh - 12, alpha(S().ink, 0.40));
    for (let row = 0; row < Math.floor(bh / 72); row++) {
      for (let col = 0; col < 3; col++) {
        const lit = Math.sin((i + 1) * 11 + row * 4 + col * 7 + seed) > 0.15;
        if (lit) {
          const wx = x + 18 + col * 31;
          const wy = top + 34 + row * 67;
          fillRect(g, wx, wy, 14, 26, alpha(P.key, 0.10 + 0.04 * (1 + Math.sin(t * 0.3 + i + row))));
        }
      }
    }
  }
  // Wet street reflections are silver-blue; the only warm pixel is the one recorder light.
  fillRect(g, 0, 900, W, 180, alpha(S().ink, 0.84));
  for (let i = 0; i < 14; i++) {
    const x = i * 155 + ((t * 8 + i * 29) % 46);
    seg(g, [[x, 935 + (i % 4) * 24], [x + 54 + (i % 3) * 22, 935 + (i % 4) * 24]], 2, alpha(P.key, 0.10));
  }
  drawRain(g, t, seed, 22);
  const wx = 1190 + (seed % 3) * 18;
  const wy = 318 + (seed % 2) * 20;
  rr(g, wx - 15, wy - 22, 82, 104, 5);
  g.fillStyle = alpha(P.key, 0.17);
  g.fill();
  redPoint(g, wx + 27, wy + 23, 7, 0.92 + 0.08 * Math.sin(t * 2.0));
  // Horizon haze gives the cold city a soft, breathing separation.
  g.fillStyle = linGrad(g, 0, 720, 0, 1000, [alpha(P.fog, 0), alpha(P.fog, 0.12), alpha(P.fog, 0)]);
  g.fillRect(0, 700, W, 330);
}

function drawWindow(g, x, y, w, h, t, blinds = false) {
  const P = M();
  rr(g, x - 18, y - 18, w + 36, h + 36, 4);
  g.fillStyle = alpha(S().ink, 0.9);
  g.fill();
  g.fillStyle = linGrad(g, x, y, x + w * 0.35, y + h, [P.sky[0], P.sky[1], P.dark]);
  g.fillRect(x, y, w, h);
  // Distant, abstract city lights are cool and low-contrast.
  for (let i = 0; i < 9; i++) {
    const bx = x + 26 + (i * 73) % Math.max(50, w - 50);
    const by = y + h * (0.47 + (i % 4) * 0.085);
    fillRect(g, bx, by, 21, 3, alpha(P.key, 0.17));
  }
  seg(g, [[x + w * 0.5, y], [x + w * 0.5, y + h]], 8, alpha(P.rim, 0.38));
  seg(g, [[x, y + h * 0.54], [x + w, y + h * 0.54]], 7, alpha(P.rim, 0.28));
  if (blinds) {
    for (let i = 0; i < 7; i++) {
      const yy = y + 32 + i * (h - 64) / 7;
      poly(g, [[x - 4, yy], [x + w + 4, yy + 13], [x + w + 4, yy + 22], [x - 4, yy + 9]], alpha(P.key, 0.20));
    }
  }
  g.strokeStyle = alpha(P.rim, 0.46);
  g.lineWidth = 3;
  g.strokeRect(x, y, w, h);
}

function drawBlinds(g, x = 1020, y = 180, w = 610, h = 490, t = 0) {
  const P = M();
  g.save();
  for (let i = 0; i < 8; i++) {
    const yy = y + 26 + i * (h - 52) / 8 + Math.sin(t * 0.35 + i) * 2;
    poly(g, [[x, yy], [x + w, yy + 17], [x + w, yy + 26], [x, yy + 9]], alpha(P.key, 0.12));
  }
  g.restore();
}

function drawRecorder(g, x, y, s = 1, t = 0, redA = 1, mirror = false) {
  const P = M();
  const w = 330 * s, h = 170 * s;
  g.save();
  if (mirror) {
    g.translate(x + w, y);
    g.scale(-1, 1);
  } else {
    g.translate(x, y);
  }
  rr(g, 0, 0, w, h, 14 * s);
  g.fillStyle = alpha(P.dark, 0.98);
  g.fill();
  g.strokeStyle = alpha(P.rim, 0.55);
  g.lineWidth = 3 * s;
  g.stroke();
  // Reels, a speaker grille, and one recording lamp.
  circle(g, w * 0.24, h * 0.40, 30 * s, alpha(P.wall, 0.8));
  circle(g, w * 0.24, h * 0.40, 18 * s, alpha(P.key, 0.18));
  circle(g, w * 0.40, h * 0.40, 30 * s, alpha(P.wall, 0.8));
  circle(g, w * 0.40, h * 0.40, 18 * s, alpha(P.key, 0.18));
  for (let i = 0; i < 6; i++) {
    seg(g, [[w * 0.59, h * 0.25 + i * 12 * s], [w * 0.82, h * 0.25 + i * 12 * s]], 2 * s, alpha(P.key, 0.25));
  }
  rr(g, w * 0.77, h * 0.77, 34 * s, 10 * s, 4 * s);
  g.fillStyle = alpha(P.rim, 0.36);
  g.fill();
  const pulse = 0.82 + 0.18 * Math.sin(t * 2.3);
  redPoint(g, w * 0.86, h * 0.22, 8.5 * s, redA * pulse);
  g.restore();
}

function drawListener(g, x, y, s = 2, t = 0, pose = 'sit', facing = 1) {
  const P = M();
  drawFigure(g, {
    x, y, s, facing,
    coat: COATS.charcoal,
    outfit: { top: 'coat', pants: COATS.charcoal, shoes: S().ink },
    pose: breathe(pose, t, 0.78),
    expr: 'thinking',
    blink: autoBlink(t, 4),
    rim: { color: P.rim, dir: [1, -0.32], w: 3.1 },
    shadow: true,
  });
}

function drawRoom(g, t, variant = 0, redA = 1, finalGesture = false) {
  const P = M();
  backdrop(g, [P.dark, P.wall, P.dark]);
  fillRect(g, 0, 0, W, H * 0.74, alpha(P.dark, 0.28));
  fillRect(g, 0, 845, W, 235, P.floor);
  seg(g, [[0, 845], [W, 845]], 4, alpha(P.rim, 0.22));
  drawWindow(g, 1080, 164, 505, 500, t, false);
  // One motivated shaft of cold window light; broad darkness remains the dominant shape.
  poly(g, [[1094, 630], [1570, 630], [1860, 1080], [810, 1080]], alpha(P.key, 0.055));
  if (variant % 2 === 0) drawBlinds(g, 1080, 164, 505, 500, t);
  // A cold edge on the wall makes the figure distinct without lifting the room.
  seg(g, [[700, 560], [700, 915]], 2, alpha(P.rim, 0.17));
  // Desk and recorder are on the listener's RIGHT; camera never crosses the eyeline.
  fillRect(g, 890, 755, 710, 30, alpha(P.dark, 0.96));
  fillRect(g, 925, 785, 38, 175, alpha(P.dark, 0.96));
  fillRect(g, 1530, 785, 38, 175, alpha(P.dark, 0.96));
  if (finalGesture) {
    const reach = ease.inOut(prog(t, 0.35, 1.35));
    const reachPose = mixPose('sit', { ...POSES.sit, eF: [83, -137], hF: [146, -162] }, reach);
    // The lamp is on the near edge of the mirrored recorder, within the listener's reach.
    drawRecorder(g, 890, 686, 0.88, t, redA, true);
    drawListener(g, 630, 1052, 2.05, t, reachPose, 1);
  } else {
    drawListener(g, 630 + variant * 8, 1052, 2.05, t, variant % 3 === 0 ? 'sit' : 'think', 1);
    drawRecorder(g, 1178, 686, 0.88, t, redA);
  }
}

function drawRadiator(g, t, variant = 0) {
  const P = M();
  backdrop(g, [P.dark, P.wall, P.dark]);
  fillRect(g, 0, 830, W, 250, alpha(P.dark, 0.8));
  const x = 390 + (variant % 3) * 85;
  rr(g, x - 22, 190, 930, 620, 18);
  g.fillStyle = alpha(P.dark, 0.92); g.fill();
  g.strokeStyle = alpha(P.rim, 0.35); g.lineWidth = 3; g.stroke();
  for (let i = 0; i < 11; i++) {
    const xx = x + 26 + i * 78;
    rr(g, xx, 218, 52, 560, 23);
    g.fillStyle = linGrad(g, xx, 0, xx + 52, 0, [alpha(P.key, 0.22), alpha(P.dark, 0.7), alpha(P.rim, 0.10)]);
    g.fill();
    g.strokeStyle = alpha(P.rim, 0.20); g.lineWidth = 1.5; g.stroke();
  }
  seg(g, [[x + 18, 795], [x + 890, 795]], 8, alpha(P.rim, 0.28));
  // The grille's repeating bars are the visual bridge into the hearing-system diagrams.
  drawWave(g, x - 110, 504, 1160, 38, variant % 2 ? 5.5 : 3.5, t, 0.5, alpha(P.key, 0.65), 2.8);
  redPoint(g, x + 90 + ((t * 95) % 710), 504, 7, 0.95);
}

function drawWave(g, x, y, w, amp, cycles, t, phase = 0, color = null, width = 3) {
  const pts = [];
  const col = color || alpha(COLD(), 0.74);
  for (let i = 0; i <= 120; i++) {
    const u = i / 120;
    const envelope = 0.54 + 0.46 * Math.sin(Math.PI * u);
    const yy = y + Math.sin(u * cycles * Math.PI * 2 + t * 1.35 + phase) * amp * envelope;
    pts.push([x + u * w, yy]);
  }
  seg(g, pts, width, col);
}

function drawQuiet(g, t, variant = 0) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  fillRect(g, 0, 842, W, 238, alpha(P.floor, 0.78));
  // A dim room remains legible, while most of the frame falls away into silence.
  drawWindow(g, 1290, 175, 360, 445, t, false);
  seg(g, [[0, 760], [W * 0.50, 605], [W, 760]], 2, alpha(P.rim, 0.13));
  seg(g, [[0, 830], [W * 0.50, 655], [W, 830]], 2, alpha(P.rim, 0.08));
  const side = variant % 2;
  const px = side ? 1190 : 960;
  const py = 500 + Math.sin(t * 0.34) * 8;
  for (let i = 0; i < 4; i++) {
    const r = 28 + i * 44 + Math.sin(t * 0.8 + i) * 2;
    g.strokeStyle = alpha(P.key, 0.14 - i * 0.022);
    g.lineWidth = 2;
    g.beginPath(); g.arc(px, py, r, Math.PI * 1.08, Math.PI * 1.92); g.stroke();
  }
  drawListener(g, side ? 1570 : 360, 1055, 1.72, t, 'sit', side ? -1 : 1);
  redPoint(g, px, py, 7, 0.9);
}

function drawProfile(g, t, variant = 0) {
  const P = M();
  backdrop(g, [P.dark, P.wall, P.dark]);
  fillRect(g, 0, 835, W, 245, P.floor);
  drawWindow(g, 1080, 164, 505, 500, t, false);
  drawBlinds(g, 1080, 164, 505, 500, t);
  // One close silhouette in the left third; the look-room faces the cold window.
  drawListener(g, 470 + (variant % 3) * 42, 1080, 3.2, t, 'stand', 1);
  fillRect(g, 880, 760, 550, 24, alpha(P.dark, 0.96));
  drawRecorder(g, 1100, 641, 0.72, t, 0.92);
}

function drawBlindFrame(g, t, variant = 0) {
  const P = M();
  backdrop(g, [P.dark, P.wall, P.dark]);
  fillRect(g, 0, 760, W, 320, P.floor);
  drawWindow(g, 470 + variant * 40, 160, 830, 560, t, false);
  drawBlinds(g, 470 + variant * 40, 160, 830, 560, t);
  for (let i = 0; i < 6; i++) {
    const x = 220 + i * 305 + Math.sin(t * 0.2 + i) * 5;
    poly(g, [[x, 710], [x + 38, 710], [x + 280, 1080], [x + 172, 1080]], alpha(P.key, 0.045));
  }
}

function drawSplit(g, t) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  const panelW = 500;
  const xs = [150, 710, 1270];
  for (let i = 0; i < 3; i++) {
    rr(g, xs[i], 230, panelW, 590, 8);
    g.fillStyle = alpha(P.wall, 0.16); g.fill();
    g.strokeStyle = alpha(P.rim, 0.25); g.lineWidth = 2; g.stroke();
  }
  // Street window, radiator grille, and ear contour: three plausible frames, no labels.
  drawWindow(g, 236, 300, 330, 250, t, false);
  const rx = 793;
  for (let i = 0; i < 7; i++) seg(g, [[rx + i * 48, 310], [rx + i * 48, 690]], 10, alpha(P.key, 0.28));
  drawWave(g, 770, 514, 385, 22, 4.2, t, 0.1, alpha(P.rim, 0.62), 2.4);
  drawEarShape(g, 1485, 514, 0.62, t, false);
  redPoint(g, 660, 520, 7, 0.92);
}

function drawEarShape(g, cx, cy, s = 1, t = 0, withPoint = true) {
  const P = M();
  g.save();
  g.translate(cx, cy); g.scale(s, s);
  // Stylized outer ear: an iconographic contour, not a medical diagram.
  g.beginPath();
  g.moveTo(-95, -220);
  g.bezierCurveTo(75, -285, 174, -128, 118, 32);
  g.bezierCurveTo(92, 104, 125, 179, 56, 232);
  g.bezierCurveTo(-26, 293, -153, 236, -164, 125);
  g.bezierCurveTo(-174, 35, -135, -114, -95, -220);
  g.strokeStyle = alpha(P.rim, 0.68); g.lineWidth = 14; g.stroke();
  g.beginPath();
  g.moveTo(-72, -133);
  g.bezierCurveTo(50, -205, 104, -72, 49, 35);
  g.bezierCurveTo(26, 79, 53, 141, -6, 162);
  g.bezierCurveTo(-58, 181, -95, 123, -71, 67);
  g.bezierCurveTo(-48, 21, -26, 9, -22, -20);
  g.strokeStyle = alpha(P.key, 0.44); g.lineWidth = 8; g.stroke();
  g.restore();
  if (withPoint) {
    const a = -2.6 + 2.1 * prog(t, 0.4, 4.0);
    redPoint(g, cx + Math.cos(a) * 76 * s, cy + Math.sin(a) * 124 * s, 7, 0.95);
  }
}

function drawEar(g, t, variant = 0) {
  const P = M();
  backdrop(g, [P.dark, P.sky[0], P.dark]);
  // Large ear contour enters from the right; sound approaches from an unoccupied black field.
  drawEarShape(g, 1140 + (variant % 3) * 35, 535, 1.45, t, true);
  drawWave(g, 90, 530, 710, 54, 2.4 + (variant % 2) * 1.5, t, 0.4, alpha(P.key, 0.60), 3.4);
  for (let i = 0; i < 5; i++) {
    const x = 400 + i * 110;
    seg(g, [[x, 305], [x, 755]], 1.3, alpha(P.rim, 0.10));
  }
}

function drawCochlea(g, t, variant = 0) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  // Spiral derived from the radiator cadence: the frame itself makes the match-cut.
  const cx = 1000, cy = 545, pts = [];
  for (let i = 0; i <= 220; i++) {
    const u = i / 220;
    const a = -Math.PI * 0.35 + u * Math.PI * 4.4;
    const r = 300 * (1 - u) + 14;
    pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r * 0.84]);
  }
  seg(g, pts, 5, alpha(P.rim, 0.76));
  for (let i = 0; i < 12; i++) {
    const u = i / 12;
    const a = -Math.PI * 0.35 + u * Math.PI * 4.4;
    const r = 300 * (1 - u) + 14;
    circle(g, cx + Math.cos(a) * r, cy + Math.sin(a) * r * 0.84, 3.5, alpha(P.key, 0.48));
  }
  const u = prog(t, 0.3, 3.7);
  const a = -Math.PI * 0.35 + u * Math.PI * 4.4;
  const r = 300 * (1 - u) + 14;
  redPoint(g, cx + Math.cos(a) * r, cy + Math.sin(a) * r * 0.84, 8, 0.96);
  drawWave(g, 180, 548, 415, 32, 3.4 + variant * 0.1, t, 0, alpha(P.key, 0.40), 2.2);
}

function drawSignal(g, t, variant = 0) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  const y = 540 + (variant % 3 - 1) * 78;
  // Thin silver path and quiet nodes suggest a signal route without pretending to map anatomy.
  const nodes = [[150,y], [430,y - 140], [700,y + 85], [990,y - 90], [1300,y + 130], [1690,y - 15]];
  for (let i = 0; i < nodes.length - 1; i++) {
    seg(g, [nodes[i], nodes[i + 1]], 3, alpha(P.rim, 0.45));
  }
  nodes.forEach((n, i) => {
    circle(g, n[0], n[1], i === 0 || i === nodes.length - 1 ? 9 : 5, alpha(P.key, 0.52));
  });
  const u = prog(t, 0.2, 4.2);
  const ix = Math.min(nodes.length - 2, Math.floor(u * (nodes.length - 1)));
  const k = u * (nodes.length - 1) - ix;
  const x = nodes[ix][0] + (nodes[ix + 1][0] - nodes[ix][0]) * k;
  const yy = nodes[ix][1] + (nodes[ix + 1][1] - nodes[ix][1]) * k;
  redPoint(g, x, yy, 8, 0.96);
  drawWave(g, 240, 800, 1440, 20, 5.6, t, 1.1, alpha(P.key, 0.17), 1.6);
}

function drawBrain(g, t, variant = 0) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  const cx = 1060 + (variant % 3) * 25, cy = 535;
  g.save();
  g.beginPath();
  g.moveTo(cx - 330, cy + 140);
  g.bezierCurveTo(cx - 455, cy + 44, cx - 380, cy - 150, cx - 240, cy - 182);
  g.bezierCurveTo(cx - 190, cy - 354, cx + 10, cy - 339, cx + 66, cy - 232);
  g.bezierCurveTo(cx + 194, cy - 318, cx + 367, cy - 190, cx + 326, cy - 62);
  g.bezierCurveTo(cx + 444, cy + 38, cx + 314, cy + 202, cx + 175, cy + 194);
  g.bezierCurveTo(cx + 62, cy + 312, cx - 133, cy + 258, cx - 176, cy + 201);
  g.bezierCurveTo(cx - 246, cy + 232, cx - 304, cy + 209, cx - 330, cy + 140);
  g.strokeStyle = alpha(P.rim, 0.55); g.lineWidth = 5; g.stroke();
  g.restore();
  const n = [
    [cx-250,cy+80],[cx-170,cy-70],[cx-95,cy+125],[cx-28,cy-188],
    [cx+55,cy+44],[cx+124,cy-118],[cx+211,cy+93],[cx+275,cy-38],
  ];
  const links = [[0,1],[1,2],[1,3],[2,4],[3,4],[3,5],[4,5],[4,6],[5,7],[6,7]];
  links.forEach(([a,b]) => seg(g, [n[a],n[b]], 2, alpha(P.key, 0.24)));
  n.forEach((pt,i) => circle(g, pt[0], pt[1], i===4 ? 10 : 5, alpha(P.key, 0.55)));
  const u = prog(t, 0.5, 3.5);
  const idx = Math.min(n.length-2, Math.floor(u*(n.length-1)));
  const k = u*(n.length-1)-idx;
  redPoint(g, n[idx][0] + (n[idx+1][0]-n[idx][0])*k, n[idx][1] + (n[idx+1][1]-n[idx][1])*k, 8, 0.95);
}

function drawSpectrum(g, t, variant = 0) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  for (let i = 0; i < 5; i++) {
    const y = 260 + i * 135;
    seg(g, [[170,y],[1750,y]], 1.4, alpha(P.rim, 0.12));
    const cycles = 1.2 + i * 0.64 + (variant % 2) * 0.25;
    const amp = 22 + (i % 3) * 12;
    drawWave(g, 190, y, 1520, amp, cycles, t + i * 0.33, i * 0.71, alpha(P.key, 0.31 + i * 0.06), 2.2);
  }
  // One focal point glides across a single contour, not a second red signal.
  const x = 220 + prog(t, 0.2, 4.0) * 1450;
  const y = 260 + 2 * 135 + Math.sin(prog(t,0.2,4.0) * Math.PI * 2 * 2.48 + t * 1.35 + 2 * 0.71) * 38;
  redPoint(g, x, y, 7, 0.92);
}

function drawPair(g, t, variant = 0) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  seg(g, [[W/2,130],[W/2,930]], 2, alpha(P.rim, 0.24));
  // Two listeners share a location. Their differing patterns are possibilities, not a universal test.
  drawListener(g, 460, 1010, 1.68, t, 'stand', 1);
  drawListener(g, 1460, 1010, 1.68, t, 'stand', -1);
  drawWave(g, 120, 395, 710, 27, 2.1 + variant * 0.12, t, 0.3, alpha(P.key, 0.58), 2.6);
  drawWave(g, 1085, 620, 710, 35, 5.1 - variant * 0.10, t, 1.2, alpha(P.rim, 0.52), 2.6);
  redPoint(g, W/2, 515 + Math.sin(t * 0.5) * 8, 6, 0.82);
}

function drawSource(g, t) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  // The external source is visibly idle; the remaining mark is inside the listening frame.
  circle(g, 460, 530, 210, alpha(P.wall, 0.26));
  circle(g, 460, 530, 132, alpha(P.dark, 0.96));
  circle(g, 460, 530, 96, alpha(P.rim, 0.25));
  circle(g, 460, 530, 55, alpha(P.dark, 0.96));
  seg(g, [[460,300],[460,760]], 3, alpha(P.rim, 0.23));
  drawWave(g, 830, 530, 870, 34, 2.8, t, 0.5, alpha(P.key, 0.60), 3.0);
  redPoint(g, 1280 + Math.sin(t * 0.7) * 18, 530, 7, 0.95);
}

function drawMask(g, t) {
  const P = M();
  fillRect(g, 0, 0, W, H, P.dark);
  // Ambient field fades to a low floor while one internal contour remains visible.
  for (let i = 0; i < 7; i++) {
    const a = 0.22 - i * 0.025;
    drawWave(g, 120, 340 + i * 60, 1680, 12 + i * 2, 2.2 + i * 0.28, t, i * 0.6, alpha(P.rim, a), 1.5);
  }
  drawWave(g, 140, 620, 1640, 54, 2.4, t, 0.8, alpha(P.key, 0.82), 3.2);
  redPoint(g, 930 + Math.sin(t * 0.65) * 320, 620, 7, 0.94);
}

function drawRecorderStage(g, t, variant = 0) {
  const P = M();
  backdrop(g, [P.dark, P.sky[0], P.dark]);
  fillRect(g, 0, 820, W, 260, alpha(P.dark, 0.9));
  const x = variant % 2 ? 880 : 710;
  drawRecorder(g, x, 425, 1.42, t, 1);
  drawWave(g, 170, 330, 620, 22, 2.5, t, 0.4, alpha(P.key, 0.26), 2);
  drawWave(g, 1130, 690, 570, 26, 2.1, t, 1.0, alpha(P.rim, 0.18), 2);
  if (variant % 2 === 1) drawBlinds(g, 1180, 195, 520, 470, t);
}

function drawBlindsScene(g, t, variant = 0) {
  drawBlindFrame(g, t, variant);
  drawListener(g, 490, 1040, 2.2, t, 'stand', 1);
  // One lamp reflected in the window, not a new prop.
  redPoint(g, 1500, 622, 6, 0.68);
}

function drawBeat(g, t, info, index) {
  const kind = VISUALS[index] || 'quiet';
  const dur = info?.dur || 4.5;
  g.save();
  if (kind !== 'final' && kind !== 'quiet') camera(g, t, dur, index % 4 === 0 ? 0.042 : 0.031, index % 2 ? -7 : 7);
  switch (kind) {
    case 'city': drawCity(g, t, index); break;
    case 'room': drawRoom(g, t, index % 3); break;
    case 'recorder': drawRecorderStage(g, t, index); break;
    case 'radiator': drawRadiator(g, t, index); break;
    case 'split': drawSplit(g, t); break;
    case 'profile': drawProfile(g, t, index); break;
    case 'blinds': drawBlindsScene(g, t, index); break;
    case 'wave': drawMask(g, t); break;
    case 'quiet': drawQuiet(g, t, index); break;
    case 'ear': drawEar(g, t, index); break;
    case 'radiator-wave': drawRadiator(g, t, index + 1); break;
    case 'cochlea': drawCochlea(g, t, index); break;
    case 'signal': drawSignal(g, t, index); break;
    case 'brain': drawBrain(g, t, index); break;
    case 'source': drawSource(g, t); break;
    case 'spectrum': drawSpectrum(g, t, index); break;
    case 'pair': drawPair(g, t, index); break;
    case 'window': drawRoom(g, t, index, 0.76); drawBlinds(g, 1080, 164, 505, 500, t); break;
    case 'mask': drawMask(g, t); break;
    case 'final': {
      const led = 1 - ease.out(prog(t, 1.35, 2.25));
      drawRoom(g, t, 0, led, true);
      // The hand reaches the recorder lamp, which dims; the final pose then holds in darkness.
      if (t > 2.3) fillRect(g, 0, 0, W, H, alpha(S().ink, 0.08));
      break;
    }
    default: drawQuiet(g, t, index);
  }

  // Blind-slash is used as a recurring composition, not as a palette change.
  if ([1, 12, 24, 35].includes(index)) drawBlinds(g, 1080, 164, 505, 500, t);

  // The first 15 seconds stay hook-first; the title arrives only after the question.
  if (index === 3) {
    g.save();
    g.fillStyle = linGrad(g, 140, 0, 1120, 0, [alpha(S().ink, 0), alpha(S().ink, 0.58), alpha(S().ink, 0)]);
    g.fillRect(130, 390, 1040, 190);
    text(g, 'WHY SILENCE HAS A PITCH', 650, 487, {
      size: 56, font: FONTS.serif, weight: 500, color: WHITE(), align: 'left', spacing: 7,
    });
    g.restore();
  }
  g.restore();
}

export { drawBeat };
