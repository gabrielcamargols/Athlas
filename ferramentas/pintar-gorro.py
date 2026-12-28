"""Gorro piloto: reduz a malha do Meshy, corta as faces nas linhas do desenho e pinta cores chapadas por vértice.
Saída no padrão glTF (Y para cima, frente em +Z), origem no centro da aba e em metros do jogo."""
import trimesh, numpy as np, fast_simplification as fs, json, struct, sys
ENT, SAI, ALVO = sys.argv[1], sys.argv[2], int(sys.argv[3])
m = trimesh.load(ENT, force='mesh'); m.merge_vertices(merge_norm=True, merge_tex=True)
V, F = fs.simplify(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.int32), 1 - ALVO / len(m.faces)); V = V.astype(float)
C = np.array([.0056, 0, .035]); G = np.array([-.087, -.118, -.195, -.198, -.21, -.202, -.163, -.122]); co = np.fft.rfft(G) / 8
def ang(P): return np.arctan2(P[:, 0] - C[0], P[:, 2] - C[2])
def h(P):
    t = ang(P); y = co[0].real + 0 * t
    for k in (1, 2, 3): y = y + 2 * (co[k].real * np.cos(k * t) - co[k].imag * np.sin(k * t))
    return P[:, 1] - y
def zig(P):
    t = np.degrees(ang(P)) / 60; d = np.abs(t - np.round(t)) * 2      # 0 no pico (frente), 1 no vale
    return .175 - .125 * d
rabo = lambda P: P[:, 2] + .30
f_aba = lambda P: h(P) - .013
f_sup = lambda P: h(P) - zig(P)
f_inf = lambda P: h(P) - zig(P) + .052
f_ponta = lambda P: np.maximum((P[:, 1] - .03) - .55 * (P[:, 2] + .40), P[:, 2] + .37)
def corta(V, F, f):
    d = f(V); V = list(V); novo = {}; out = []
    d = np.where(abs(d) < 2e-3, 0, d)
    def meio(a, b):
        k = (min(a, b), max(a, b))
        if k not in novo: s = d[a] / (d[a] - d[b]); novo[k] = len(V); V.append(V[a] + (V[b] - V[a]) * s)
        return novo[k]
    for t in F:
        s = np.sign(d[t])
        if not (s.max() > 0 and s.min() < 0): out.append(t); continue
        if (s == 0).any(): i = int(np.where(s == 0)[0][0]); a, b, c = t[i], t[(i+1) % 3], t[(i+2) % 3]; q = meio(b, c); out += [[a, b, q], [a, q, c]]; continue
        i = next(i for i in range(3) if s[i] != s[(i+1) % 3] and s[i] != s[(i+2) % 3]); a, b, c = t[i], t[(i+1) % 3], t[(i+2) % 3]
        p, q = meio(a, b), meio(a, c); out += [[a, p, q], [p, b, c], [p, c, q]]
    return np.array(V), np.array(out)
for f in (f_aba, f_sup, f_inf, f_ponta): V, F = corta(V, F, f)
P = V[F].mean(1); n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ar = np.linalg.norm(n, axis=1); ok = ar > 1e-9; F, P, n, ar = F[ok], P[ok], n[ok], ar[ok]
r = np.hypot(P[:, 0] - C[0], P[:, 2] - C[2]); corpo = rabo(P) > 0
Z = np.zeros(len(F), int)                                            # 0 verde
Z[(f_sup(P) < 0) & (f_inf(P) > 0) & corpo] = 1                       # faixa
Z[(f_aba(P) < 0) & corpo] = 2                                        # aba
Z[f_ponta(P) < 0] = 1                                                # ponta
Z[(n[:, 1] / ar < -.6) & corpo & (P[:, 1] < -.15) & (r < .325)] = 3    # forro
COR = ['#71824a', '#eeae52', '#ecd0ae', '#3d4526']
lin = lambda c: [((x / 255 + .055) / 1.055) ** 2.4 for x in bytes.fromhex(c[1:])]
N = np.zeros_like(V); np.add.at(N, F.ravel(), np.repeat(n, 3, 0)); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
V = (V - [C[0], -.17, .125]) * .8
U, I = np.unique(F.ravel() * 4 + np.repeat(Z, 3), return_inverse=True)
pos, nor = V[U // 4].astype('<f4'), N[U // 4].astype('<f4'); cor = np.array([[round(x * 255) for x in lin(c)] + [255] for c in COR], 'u1')[U % 4]; idx = I.astype('<u2')
parts = [pos.tobytes(), nor.tobytes(), cor.tobytes(), idx.tobytes()]; B = b''; bv = []
for i, p in enumerate(parts): bv.append({'buffer': 0, 'byteOffset': len(B), 'byteLength': len(p), 'target': 34963 if i == 3 else 34962}); B += p + b'\0' * (-len(p) % 4)
j = {'asset': {'version': '2.0', 'generator': 'ATHLAS pintar.py (malha: Meshy)'}, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'name': 'gorro_explorador'}],
 'meshes': [{'primitives': [{'attributes': {'POSITION': 0, 'NORMAL': 1, 'COLOR_0': 2}, 'indices': 3, 'material': 0}]}], 'materials': [{'name': 'tecido', 'pbrMetallicRoughness': {'metallicFactor': 0, 'roughnessFactor': 1}}],
 'accessors': [{'bufferView': 0, 'componentType': 5126, 'count': len(pos), 'type': 'VEC3', 'min': pos.min(0).tolist(), 'max': pos.max(0).tolist()}, {'bufferView': 1, 'componentType': 5126, 'count': len(nor), 'type': 'VEC3'}, {'bufferView': 2, 'componentType': 5121, 'normalized': True, 'count': len(cor), 'type': 'VEC4'}, {'bufferView': 3, 'componentType': 5123, 'count': len(idx), 'type': 'SCALAR'}], 'bufferViews': bv, 'buffers': [{'byteLength': len(B)}]}
J = json.dumps(j, separators=(',', ':')).encode(); J += b' ' * (-len(J) % 4)
open(SAI, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(J) + len(B)) + struct.pack('<I4s', len(J), b'JSON') + J + struct.pack('<I4s', len(B), b'BIN\0') + B)
print('triângulos', len(F), 'vértices', len(pos), 'KB', round((28 + len(J) + len(B)) / 1024), 'caixa', pos.min(0).round(3), pos.max(0).round(3))
