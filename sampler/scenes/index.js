// sampler/scenes/index.js — single style-study frame: figure + mug at a dusk window.
// Rendered at several styles to compare house-look candidates.
import {
  E, V, registerShot, layer, mood, key, ease, text, FONTS,
  backdrop, linGrad, alpha, glow, circle, rr, seg, fillRect, S, shade, veil,
} from '/kit/engine/core.js';
import { drawFigure, breathe, autoBlink, COATS } from '/kit/engine/rig2d.js';
import { beam, motes, haze } from '/kit/engine/fx2d.js';

registerShot('s01', {
  draw(g, t, _st, info) {
    const cam = {
      x: key(t, [[0, -14], [info.dur, 14]], ease.sine),
      y: 0,
      z: key(t, [[0, 1.0], [info.dur, 1.05]], ease.sine),
    };
    const room = mood('interiorWarm');
    const sky = mood('dusk');
    const gy = 880;
    const wx = 250, wy = 150, ww = 440, wh = 580; // window rect

    // ---- far plane: wall, window, sky ----
    layer(g, cam, 0.25, () => {
      backdrop(g, [shade(room.wall, 0.06), room.dark]);
      // window opening with dusk sky
      g.save();
      rr(g, wx - 14, wy - 14, ww + 28, wh + 28, 10);
      g.fillStyle = shade(room.dark, -0.15); g.fill();
      g.restore();
      g.fillStyle = linGrad(g, 0, wy, 0, wy + wh, sky.sky);
      g.fillRect(wx, wy, ww, wh);
      // distant hills silhouette in the window
      g.fillStyle = alpha(sky.dark, 0.85);
      g.beginPath();
      g.moveTo(wx, wy + wh * 0.72);
      g.quadraticCurveTo(wx + ww * 0.3, wy + wh * 0.6, wx + ww * 0.55, wy + wh * 0.7);
      g.quadraticCurveTo(wx + ww * 0.8, wy + wh * 0.78, wx + ww, wy + wh * 0.66);
      g.lineTo(wx + ww, wy + wh); g.lineTo(wx, wy + wh); g.closePath(); g.fill();
      // window glow into the room
      glow(g, wx + ww * 0.5, wy + wh * 0.42, 620, sky.practical, 0.38);
      // mullions
      const bar = shade(room.dark, -0.2);
      seg(g, [[wx + ww / 2, wy], [wx + ww / 2, wy + wh]], 10, bar);
      seg(g, [[wx, wy + wh * 0.44], [wx + ww, wy + wh * 0.44]], 10, bar);
      seg(g, [[wx - 14, wy - 14], [wx + ww + 14, wy - 14]], 14, bar);
      seg(g, [[wx - 14, wy + wh + 14], [wx + ww + 14, wy + wh + 14]], 14, bar);
      seg(g, [[wx - 14, wy - 14], [wx - 14, wy + wh + 14]], 14, bar);
      seg(g, [[wx + ww + 14, wy - 14], [wx + ww + 14, wy + wh + 14]], 14, bar);
    });

    // ---- mid plane: floor + rug + side table ----
    layer(g, cam, 0.6, () => {
      fillRect(g, -E.W, gy, E.W * 3, E.H * 2, room.floor);
      seg(g, [[-E.W, gy], [E.W * 2, gy]], 5, alpha(room.dark, 0.7));
      // rug
      g.fillStyle = alpha(shade(room.floor, 0.14), 0.85);
      g.beginPath(); g.ellipse(E.W * 0.58, gy + 130, 560, 96, 0, 0, Math.PI * 2); g.fill();
      g.strokeStyle = alpha(room.practical, 0.25); g.lineWidth = 3;
      g.beginPath(); g.ellipse(E.W * 0.58, gy + 130, 500, 80, 0, 0, Math.PI * 2); g.stroke();
      // side table + practical lamp (right)
      const tx = 1500, ty = gy - 4;
      rr(g, tx - 90, ty - 150, 180, 18, 8); g.fillStyle = shade(room.floor, 0.2); g.fill();
      seg(g, [[tx - 70, ty - 132], [tx - 70, ty]], 10, shade(room.floor, 0.1));
      seg(g, [[tx + 70, ty - 132], [tx + 70, ty]], 10, shade(room.floor, 0.1));
      // lamp stem + shade
      seg(g, [[tx, ty - 150], [tx, ty - 260]], 8, shade(room.dark, 0.1));
      g.fillStyle = room.practical;
      g.beginPath(); g.moveTo(tx - 52, ty - 260); g.lineTo(tx + 52, ty - 260);
      g.lineTo(tx + 34, ty - 330); g.lineTo(tx - 34, ty - 330); g.closePath(); g.fill();
      glow(g, tx, ty - 250, 260, room.practical, 0.75);
      circle(g, tx, ty - 268, 14, '#fff6dd');
    });

    // ---- stage plane: light beam, figure with mug, plant, motes ----
    layer(g, cam, 1.0, () => {
      // volumetric beam from window
      beam(g, wx + ww * 0.6, wy + 90, 0.62, 0.5, 1150, sky.practical, 0.20);
      beam(g, wx + ww * 0.3, wy + 240, 0.72, 0.34, 1050, sky.key, 0.14);

      // hero figure holding a mug, gazing at the window
      const fig = {
        x: E.W * 0.60, y: gy, s: 1.28,
        pose: breathe('idle', t),
        expr: 'thinking',
        facing: -1,
        coat: COATS.cream,
        outfit: { top: 'coat', shirtColor: COATS.slate },
        rim: { color: sky.rim, dir: [-1, -0.3], w: 3.6 },
        prop: 'mug',
        blink: autoBlink(t, 4),
        brow: 0.15,
        look: [-0.2, -0.06],
        headTilt: -0.03,
      };
      drawFigure(g, fig);

      // potted plant far right for depth
      g.save();
      g.translate(1800, gy + 6);
      g.fillStyle = shade(room.dark, 0.08);
      g.beginPath(); g.moveTo(-46, -70); g.lineTo(46, -70); g.lineTo(30, 0); g.lineTo(-30, 0); g.closePath(); g.fill();
      g.restore();

      // dust motes drifting in the beam
      motes(g, t, {
        n: 40, color: sky.practical, glow: true,
        area: [wx, wy, wx + ww + 700, gy], speed: 12, drift: 8, size: [1.4, 4.2], seed: 21,
      });

      // atmospheric haze near the floor
      haze(g, gy - 160, gy + 60, sky.fog, 0.14);
    });

    // ---- in-frame style label ----
    const st = S();
    text(g, (st.name || 'Style').toUpperCase(), E.W * 0.5, V(120, 160), {
      size: 64, font: FONTS.serif, weight: 600, color: st.ui?.text || '#fff', spacing: 10, alpha: 0.95,
    });
    text(g, 'A U T E U R   S T Y L E   S T U D Y', E.W * 0.5, V(190, 236), {
      size: 24, font: FONTS.ui, weight: 700, color: st.ui?.accent || '#f29a58', spacing: 6, alpha: 0.9,
    });

    // gentle vignette breath so the still feels alive
    veil(g, '#000000', 0.05 + 0.02 * Math.sin(t * 0.8));
  },
});
