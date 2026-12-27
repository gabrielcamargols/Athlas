import { createRequire } from 'module'; import fs from 'fs';
const { chromium } = createRequire(process.env.PLAYWRIGHT_DIR || process.cwd() + '/')('playwright');
const three = fs.readFileSync(process.env.PROJETO + '/lib/three.module.min.js');
const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const errs = [];
async function open(o) { const c = await b.newContext(o), p = await c.newPage(); p.on('pageerror', e => errs.push('ERR ' + e.message)); p.on('console', m => /error|warn/i.test(m.type()) && !/GPU stall|fonts|ERR_/.test(m.text()) && errs.push(m.text().slice(0, 400)));
  await p.route('**/three.module.min.js', r => r.fulfill({ body: three, contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } })); await p.route('**/fonts.g*', r => r.abort());
  await p.goto((process.env.URLJ || 'http://localhost:8140/index.html')); await p.waitForFunction(() => window.DEBUG, null, { timeout: 60000 }); /* Atualização 02.1: a aventura nova começa com o portão fechado. Os testes de antes dela precisam da floresta: abrem o portão sem aviso logo depois da primeira arma. PORTAO=1 deixa como o jogo é. */ if (!process.env.PORTAO) await p.evaluate(() => { const D = DEBUG, T = D.Treino, f = T?.concluir; if (!D.Portao || !f) return; T.concluir = function (...a) { const r = f.apply(this, a), Q = D.Portao; if (!Q.antigo && !Q.aberto) { Q.aberto = true; Q.sinc(); Q.store(); D.Missoes.agora(); } return r; }; });
  await p.evaluate(() => { const D = DEBUG; D.renderer.setAnimationLoop(null); D.adv = (s) => { for (let i = 0; i < s * 60; i++) { D.step(1 / 60); D.Hud.update(1 / 60); } }; D.draw = () => D.renderer.render(D.scene, D.camera); }); return p; }
const shot = async (p, n) => { await p.evaluate(() => DEBUG.draw()); await p.screenshot({ path: `${process.env.SAIDA}/${n}.png` }); };
