#!/usr/bin/env python3
"""Troca só a textura de um GLB por WebP (EXT_texture_webp), reduzindo até --max px.
uso: otimizar-textura-glb.py ENTRADA.glb SAIDA.glb [--fonte ORIGINAL.glb] [--max 1024] [--q 85]
--fonte: pega a imagem de outro GLB (o PNG original), para não recomprimir um WebP já comprimido.
Todos os outros bufferViews ficam byte a byte iguais."""
import argparse, io, json, struct, shutil, subprocess, tempfile
import numpy as np
from PIL import Image

def ler(f):
    d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]
    return json.loads(d[20:20+n]), d[28+n:]
def fatia(j, b, i):
    v = j['bufferViews'][i]; o = v.get('byteOffset', 0); return b[o:o+v['byteLength']]

a = argparse.ArgumentParser(); a.add_argument('entrada'); a.add_argument('saida'); a.add_argument('--fonte')
a.add_argument('--max', type=int, default=1024); a.add_argument('--q', type=int, default=85); A = a.parse_args()
j, b = ler(A.entrada)
assert len(j['images']) == 1 and len(j['textures']) == 1, 'script feito para 1 imagem'
jf, bf = ler(A.fonte) if A.fonte else (j, b)
I = Image.open(io.BytesIO(fatia(jf, bf, jf['images'][0]['bufferView'])))
I = I.convert('RGBA' if 'A' in I.mode and I.getextrema()[-1][0] < 255 else 'RGB')
k = min(1, A.max / max(I.size))
if k < 1: I = I.resize((round(I.width*k), round(I.height*k)), Image.LANCZOS)
if shutil.which('cwebp'):  # sharp_yuv preserva linhas finas e saturadas (manta, fivelas)
    with tempfile.TemporaryDirectory() as t_:
        I.save(f'{t_}/i.png'); subprocess.run(['cwebp', '-quiet', '-q', str(A.q), '-m', '6', '-sharp_yuv', f'{t_}/i.png', '-o', f'{t_}/o.webp'], check=True)
        novo = open(f'{t_}/o.webp', 'rb').read()
else:
    print('AVISO: cwebp ausente, usando Pillow (sem sharp_yuv)')
    o = io.BytesIO(); I.save(o, 'WEBP', quality=A.q, method=6); novo = o.getvalue()
vi = j['images'][0]['bufferView']; out = bytearray(); bs = []
for i, x in enumerate(j['bufferViews']):
    p = novo if i == vi else fatia(j, b, i)
    out += b'\0' * (-len(out) % 4); x['byteOffset'] = len(out); x['byteLength'] = len(p); out += p
out += b'\0' * (-len(out) % 4)
j['images'][0]['mimeType'] = 'image/webp'
if j['images'][0].get('name', '').endswith('.png'): j['images'][0]['name'] = j['images'][0]['name'][:-4] + '.webp'
t = j['textures'][0]; e = t.get('extensions', {}).get('EXT_texture_webp', {})
s = t.pop('source', e.get('source', 0)); t.setdefault('extensions', {})['EXT_texture_webp'] = {'source': s}
for c in ('extensionsUsed', 'extensionsRequired'):
    j[c] = sorted(set(j.get(c, []) + ['EXT_texture_webp']))
j['buffers'] = [{'byteLength': len(out)}]
J = json.dumps(j, separators=(',', ':')).encode(); J += b' ' * (-len(J) % 4)
open(A.saida, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28+len(J)+len(out)) + struct.pack('<I4s', len(J), b'JSON') + J + struct.pack('<I4s', len(out), b'BIN\0') + out)
x = np.asarray(I, float); y = np.asarray(Image.open(io.BytesIO(novo)).convert(I.mode), float)
psnr = 10*np.log10(255**2 / ((x-y)**2).mean())
print(f'{A.saida}: {I.width}x{I.height} q{A.q} textura {len(novo)} B, PSNR {psnr:.1f} dB, p99,9 do erro {np.percentile(abs(x-y), 99.9):.0f}')
