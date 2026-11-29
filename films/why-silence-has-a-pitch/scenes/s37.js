import { registerShot } from '/kit/engine/core.js';
import { drawBeat } from './film.js';

registerShot('s37', {
  draw(g, t, _state, info) { drawBeat(g, t, info, 36); },
});
