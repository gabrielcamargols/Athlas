import { createRequire } from 'module'; import fs from 'fs';
const { chromium } = createRequire('/home/claude/.npm-global/lib/node_modules/')('playwright');
const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const URLJ = process.env.URLJ || 'http://localhost:8140/index.html', errs = []; let okN = 0, malN = 0;
const ok = (n, c, x = '') => { c ? okN++ : malN++; console.log(c ? 'OK  ' : 'FALHA', n, typeof x === 'string' ? x : JSON.stringify(x)); };
async function open(o = {}, ls = null, rede = false) { const c = await b.newContext({ viewport: { width: 1138, height: 711 }, ...o }), p = await c.newPage(); p.on('pageerror', e => errs.push('ERR ' + e.message)); p.on('console', m => /error|warn/i.test(m.type()) && !/GPU stall|fonts|ERR_/.test(m.text()) && errs.push(m.text().slice(0, 400)));
  if (!rede) await p.route(u => !u.href.startsWith('http://localhost'), r => r.abort()); await c.addInitScript(() => { localStorage.getItem('athlas-menu') || localStorage.setItem('athlas-menu', '{"pular":true}'); }); if (ls) await c.addInitScript(ls => { if (!sessionStorage.getItem('ok')) { sessionStorage.setItem('ok', '1'); for (const k in ls) localStorage.setItem(k, ls[k]); } }, ls);
  await p.goto(URLJ); await p.waitForFunction(() => window.DEBUG && !document.getElementById('load'), null, { timeout: 90000 }).catch(e => { console.log('NAO CARREGOU', errs.slice(0, 4)); process.exit(1); });
  await p.evaluate(() => { const D = DEBUG; D.renderer.setAnimationLoop(null); D.adv = (s, dt = 1 / 60) => { for (let i = 0; i < s / dt - 1e-6; i++) { D.step(dt); D.Hud.update(dt); } }; D.draw = () => D.renderer.render(D.scene, D.camera); }); p.ev = (f, a) => p.evaluate(f, a); return p; }
const shot = async (p, n) => { await p.evaluate(() => DEBUG.draw()); await p.screenshot({ path: `/home/claude/at46/${n}.png` }); };
const fim = async () => { console.log('TOTAL', okN, 'ok', malN, 'falhas; erros de página', errs.length, errs.slice(0, 4)); await b.close(); };
