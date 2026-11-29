#!/usr/bin/env node
// Local replacement for openmotion_game_simulate: runs a game's logic.js headlessly.
//   node simulate.mjs path/to/logic.js --scripts reference|idle [--players 1] [--ticks 6000]
// reference: replays exported referenceRoute(playerIndex) for every player (must end with winners).
// idle: sends no inputs (must end with no winners and the intended loss state). A tick-budget
// timeout is reported as "timeout", never as a loss. Prints JSON; exit 0 when the expectation holds.
import { pathToFileURL } from 'node:url';
import path from 'node:path';
const args = process.argv.slice(2);
const file = args[0];
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const mode = opt('scripts', 'reference'), players = Number(opt('players', 1)), budget = Number(opt('ticks', 6000));
const L = await import(pathToFileURL(path.resolve(file)).href);
for (const k of ['setup', 'applyAction', 'isGameOver']) if (typeof L[k] !== 'function') { console.log(JSON.stringify({ error: `logic.js must export ${k}` })); process.exit(2); }
const ids = Array.from({ length: players }, (_, i) => `player-${i + 1}`);
const ctx = { tick: 0, now: 0 };
let s = L.setup(ctx, ids);
const routes = mode === 'reference' ? ids.map((_, i) => (typeof L.referenceRoute === 'function' ? L.referenceRoute(i) : [])) : ids.map(() => []);
if (mode === 'reference' && routes.every(r => !r.length)) { console.log(JSON.stringify({ error: 'no referenceRoute export or empty route' })); process.exit(2); }
let over = { over: false, winners: [] }, tick = 0, actions = 0, rejected = 0;
for (tick = 1; tick <= budget; tick++) {
  ctx.tick = tick; ctx.now = tick * 1000 / (L.meta?.tickRate || 30);
  ids.forEach((id, i) => {
    for (const step of routes[i]) if (tick >= step.fromTick && tick <= step.toTick) {
      if (L.validateAction && !L.validateAction(s, id, step.action, ctx)) { rejected++; continue; }
      s = L.applyAction(s, id, step.action, ctx); actions++;
    }
  });
  s = L.applyAction(s, null, { type: 'tick' }, ctx);
  over = L.isGameOver(s, ctx);
  if (over.over) break;
}
const timedOut = !over.over;
const summary = typeof L.summarize === 'function' ? L.summarize(s) : null;
const ok = mode === 'reference' ? (!timedOut && over.winners.length > 0) : (!timedOut && over.winners.length === 0);
console.log(JSON.stringify({ mode, players, terminalTick: timedOut ? null : tick, outcome: timedOut ? 'timeout' : (over.winners.length ? 'win' : 'loss'), winners: over.winners, actions, rejected, summary, expectationMet: ok }, null, 2));
process.exit(ok ? 0 : 1);
