from fk import *
import io
from PIL import Image
from collections import Counter
idx=acc(P['indices']).reshape(-1,3).astype(int); uv=acc(A_['TEXCOORD_0']).astype(float); nor=acc(A_['NORMAL']).astype(float)
im=j['images'][0]; v=j['bufferViews'][im['bufferView']]; T=np.array(Image.open(io.BytesIO(bn[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']])).convert('RGB'))
H,W=T.shape[:2]; col=T[np.clip((uv[:,1]*H).astype(int),0,H-1),np.clip((uv[:,0]*W).astype(int),0,W-1)]
fc=T[np.clip((uv[idx].mean(1)[:,1]*H).astype(int),0,H-1),np.clip((uv[idx].mean(1)[:,0]*W).astype(int),0,W-1)]
key=np.round(pos,5); u_,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); F=inv[idx]
par_=list(range(len(u_)))
def f(x):
    while par_[x]!=x: par_[x]=par_[par_[x]]; x=par_[x]
    return x
for a,b,c in F:
    a,b,c=f(a),f(b),f(c); par_[b]=a; par_[f(c)]=f(a)
comp=np.array([f(x) for x in range(len(u_))])[F[:,0]]
if __name__=='__main__':
    print('verts',len(pos),'tris',len(idx),'texture',T.shape)
    for k,n in Counter(comp).most_common(20):
        m=pos[idx[comp==k]].reshape(-1,3); print(k,n,m.min(0).round(3),m.max(0).round(3),np.median(fc[comp==k],0))
    e=Counter()
    for a,b,c in F:
        for p,q in((a,b),(b,c),(c,a)): e[(min(p,q),max(p,q))]+=1
    print('edges',len(e),'bord',sum(v==1 for v in e.values()),'nonman',sum(v>2 for v in e.values()))
    h=pos[:,1]>.5; h&=pos[:,2]>.15
    for n in ['head','neck2','neck1','neck_01','ear.L_01','ear.R_01','ear.L_02','ear.L','ear.R']:
        k=ix.get(n)
        if k is None: print('sem',n); continue
        W_=(w*(jo==k)).sum(1); m=W_>.4; print(n,int(m.sum()),pos[m].min(0).round(3) if m.any() else '',pos[m].max(0).round(3) if m.any() else '')
    print(nm)
