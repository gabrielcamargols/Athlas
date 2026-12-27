#!/usr/bin/env python3
"""Monta o ATHLAS em um arquivo só, para abrir com dois cliques no PC, sem servidor e sem internet.
   python3 ferramentas/montar-pc.py saida.html      (o jogo em si, index.html, não muda)"""
import base64, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIME = {'.webp': 'image/webp', '.glb': 'model/gltf-binary', '.json': 'application/json', '.woff2': 'font/woff2', '.js': 'text/javascript', '.png': 'image/png', '.svg': 'image/svg+xml'}
arq = {}
for pasta in ('assets', 'lib'):
    for d, _, F in os.walk(os.path.join(R, pasta)):
        for f in F:
            p = os.path.join(d, f); e = os.path.splitext(f)[1]
            if e in MIME: arq[os.path.relpath(p, R).replace(os.sep, '/')] = (MIME[e], open(p, 'rb').read())
b64 = lambda b: base64.b64encode(b).decode()
s = open(os.path.join(R, 'index.html'), encoding='utf-8').read()
s, n = re.subn(r"url\((['\"]?)((?:lib|assets)/[\w./-]+)\1\)", lambda m: f"url(data:{arq[m[2]][0]};base64,{b64(arq[m[2]][1])})" if m[2] in arq else m[0], s); assert n >= 5, n
for lib in ('lib/three.module.min.js', 'lib/GLTFLoader.js'):
    a = f"new URL('{lib}', document.baseURI).href"; assert s.count(a) == 1, lib; s = s.replace(a, f"ATHLAS_PC.modulo('{lib}')")
itens = ''.join(f'<script type="text/plain" data-arq="{k}" data-mime="{m}">{b64(b)}</script>\n' for k, (m, b) in sorted(arq.items()) if not k.startswith('lib/fontes/'))
pre = itens + """<script>
/* Só na versão de PC: entrega os arquivos que vão dentro desta página. */
window.ATHLAS_PC = (() => { const M = new Map(), U = {}; for (const e of document.querySelectorAll('script[data-arq]')) { M.set(e.dataset.arq, [e.dataset.mime, e.textContent]); e.remove(); }
  const bytes = k => { const t = atob(M.get(k)[1]), b = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) b[i] = t.charCodeAt(i); return b; };
  const modulo = k => { if (U[k]) return U[k]; const s = new TextDecoder().decode(bytes(k)).replace(/from '\\.\\/([\\w.]+)'/g, (_, f) => `from '${modulo('lib/' + f)}'`); return U[k] = URL.createObjectURL(new Blob([s], { type: 'text/javascript' })); };
  const f0 = window.fetch.bind(window); window.fetch = (u, o) => { const k = typeof u === 'string' ? u.replace(/^\\.\\//, '') : ''; if (M.has(k)) return Promise.resolve(new Response(bytes(k), { headers: { 'content-type': M.get(k)[0] } })); if (/^assets\\//.test(k)) return Promise.resolve(new Response('', { status: 404 })); return f0(u, o); };
  return { modulo }; })();
</script>
"""
i = s.index('<script type="module">'); s = s[:i] + pre + s[i:]
open(sys.argv[1], 'w', encoding='utf-8').write(s); print(os.path.getsize(sys.argv[1]), 'bytes,', len(arq), 'arquivos dentro')
