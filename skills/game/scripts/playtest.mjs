#!/usr/bin/env node
// Local replacement for openmotion_game_playtest + capture_cover (headless Chromium via Playwright).
//   node playtest.mjs GAME_DIR [--keys "ArrowLeft:600,ArrowRight:600"] [--seconds 6] [--out DIR] [--cover]
// Serves GAME_DIR over http on 127.0.0.1, opens index.html headless (never the user's browser),
// clicks #start if present, plays the key script, and reports console errors, failed requests,
// window.__omGame state/stats before/after, FPS, horizontal overflow at 390x844, and screenshots.
// --cover writes OUT/cover.png: the game canvas only, at 1280x720.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let chromium; try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require(require.resolve('playwright', { paths: ['/usr/lib/node_modules', '/usr/local/lib/node_modules', process.cwd()] }))); }
const a = process.argv.slice(2); const dir = path.resolve(a[0]); const opt = (k, d) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : d; };
const out = path.resolve(opt('out', path.join(dir, 'playtest'))); fs.mkdirSync(out, { recursive: true });
const seconds = Number(opt('seconds', 6)); const keys = (opt('keys', 'ArrowLeft:700,ArrowRight:700,Space:100')).split(',').filter(Boolean).map(s => { const [k, ms] = s.split(':'); return [k, Number(ms || 300)]; });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary', '.json': 'application/json', '.wav': 'audio/wav', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, r) => { const p = path.join(dir, decodeURIComponent(new URL(q.url, 'http://x').pathname)); const f = fs.existsSync(p) && fs.statSync(p).isDirectory() ? path.join(p, 'index.html') : p; if (!f.startsWith(dir) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
await new Promise(res => srv.listen(0, '127.0.0.1', res)); const url = `http://127.0.0.1:${srv.address().port}/index.html`;
const browser = await chromium.launch(); const report = { url, consoleErrors: [], failedRequests: [], assertions: {} };
async function run(viewport, label) {
  const page = await browser.newPage({ viewport });
  page.on('console', m => { if (m.type() === 'error') report.consoleErrors.push(`${label}: ${m.text()}`); });
  page.on('pageerror', e => report.consoleErrors.push(`${label}: ${e.message}`));
  page.on('requestfailed', r => report.failedRequests.push(`${label}: ${r.url()}`));
  await page.goto(url); await page.waitForTimeout(800);
  return page;
}
const page = await run({ width: 1280, height: 720 }, 'desktop');
const hook = async () => page.evaluate(() => { const g = window.__omGame; if (!g) return null; try { return { state: JSON.parse(JSON.stringify(g.getState(), (k, v) => (k === 'objects' || k === 'events') ? (Array.isArray(v) ? v.length : v) : v)), stats: g.getStats?.() }; } catch (e) { return { error: String(e) }; } });
report.before = await hook(); report.assertions.testHook = report.before !== null;
await page.screenshot({ path: path.join(out, 'start.png') });
const start = await page.$('#start'); if (start && await start.isVisible()) await start.click({ force: true, timeout: 3000 }).catch(() => {});
const t0 = Date.now(); let i = 0;
while (Date.now() - t0 < seconds * 1000) { const [k, ms] = keys[i++ % keys.length]; await page.keyboard.down(k); await page.waitForTimeout(ms); await page.keyboard.up(k); }
report.after = await hook(); await page.screenshot({ path: path.join(out, 'play.png') });
const px = s => s?.state?.players ? Object.values(s.state.players).map(p => [p.x, p.z]) : null;
if (px(report.before) && px(report.after)) { const d = px(report.after).map((p, j) => Math.hypot(p[0] - px(report.before)[j][0], (p[1] ?? 0) - (px(report.before)[j][1] ?? 0))); report.assertions.netDisplacement = d.map(v => +v.toFixed(2)); report.assertions.moved = d.every(v => v > 0.5); }
report.assertions.ticksAdvanced = (report.after?.state?.tick ?? 0) > (report.before?.state?.tick ?? 0);
report.fps = report.after?.stats?.fps ?? null;
if (a.includes('--cover')) { const c = await page.$('canvas#game, #game canvas, canvas'); if (c) { const p2 = await browser.newPage({ viewport: { width: 1280, height: 720 } }); await p2.goto(url); await p2.waitForTimeout(600); const s2 = await p2.$('#start'); if (s2 && await s2.isVisible()) await s2.click({ force: true, timeout: 3000 }).catch(() => {}); await p2.waitForTimeout(2500); const cv = await p2.$('canvas#game, #game canvas, canvas'); await cv.screenshot({ path: path.join(out, 'cover.png') }); report.cover = path.join(out, 'cover.png'); } }
const mob = await run({ width: 390, height: 844 }, 'mobile');
report.assertions.noHorizontalOverflow = await mob.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1);
await mob.screenshot({ path: path.join(out, 'mobile.png') });
report.assertions.noConsoleErrors = report.consoleErrors.length === 0;
report.screenshots = ['start.png', 'play.png', 'mobile.png'].map(f => path.join(out, f));
await browser.close(); srv.close();
console.log(JSON.stringify(report, null, 2));
const ok = Object.values(report.assertions).every(v => v === true || Array.isArray(v));
process.exit(ok ? 0 : 1);
