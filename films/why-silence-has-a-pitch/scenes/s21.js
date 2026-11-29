import { registerShot } from '/kit/engine/core.js';
import { drawBeat } from './film.js';

registerShot('s21', {
  draw(g, t, _state, info) { drawBeat(g, t, info, 20); },
});
