exec(open('ras.py').read().replace("__name__=='__main__'","False"))
import base64
lum=np.load('lum.npy'); cen=pos[idx].mean(1)
def pw(ns): return sum((w*(jo==ix[n])).sum(1) for n in ns)[idx].mean(1)
ore=pw(['ear.L','ear.L_01','ear.L_02','ear.R','ear.R_01','ear.R_02']); cb=pw(['head'])
pele=(lum>=41)&(ore<.35)&(cb>.5)&(cen[:,2]>.22)&(cen[:,1]>.49)
# tira ilhas: pele cercada de cabelo
nb={}
for t,f_ in enumerate(F):
    for a in range(3): nb.setdefault(tuple(sorted((f_[a],f_[(a+1)%3]))),[]).append(t)
V=[[] for _ in idx]
for L in nb.values():
    for a in L:
        for b in L:
            if a!=b: V[a].append(b)
for _ in range(3):
    n=np.array([np.mean([pele[b] for b in v]) if v else 0 for v in V]); reg=(cb>.5)&(ore<.35)&(cen[:,2]>.22)
    pele=np.where(reg&(n>.6),True,np.where(n<.34,False,pele))
crina=(lum<41)&(cen[:,1]>.3)&(cen[:,2]>.02)&(ore<.2)&(comp!=3686)
np.save('pele.npy',pele); np.save('crina.npy',crina)
if __name__=='__main__':
    print(pele.sum(),crina.sum(), len(base64.b64encode(np.packbits(pele).tobytes())))
    Image.fromarray(np.hstack([view(0,(0,.62,.33),mask=pele)[0],view(60,(0.02,.62,.33),mask=pele)[0],view(-60,(0,.62,.33),mask=pele)[0]])).save('m.png')
    Image.fromarray(np.hstack([view(90,(0,.55,.2),1400,mask=crina)[0],view(-90,(0,.55,.2),1400,mask=crina)[0],view(0,(0,.55,.2),1400,mask=crina)[0]])).save('m2.png')
    # pesos da crina e camadas atras da franja
    from collections import defaultdict
    vs=np.unique(idx[crina]); d=defaultdict(float)
    for k in range(4):
        for i in vs: d[nm[jo[i,k]]]+=w[i,k]
    print({k:round(v) for k,v in d.items() if v>1})
    for x in (-.0405,.0405):
        P_=pos[idx]; o=np.array([x,.625]); A,B,C=P_[:,0],P_[:,1],P_[:,2]; D=(B[:,0]-A[:,0])*(C[:,1]-A[:,1])-(C[:,0]-A[:,0])*(B[:,1]-A[:,1]); D=np.where(abs(D)<1e-12,np.nan,D); s=((x-A[:,0])*(C[:,1]-A[:,1])-(C[:,0]-A[:,0])*(.625-A[:,1]))/D; t=((B[:,0]-A[:,0])*(.625-A[:,1])-(x-A[:,0])*(B[:,1]-A[:,1]))/D; k=np.where((s>=0)&(t>=0)&(s+t<=1))[0]; z=(A[:,2]+s*(B[:,2]-A[:,2])+t*(C[:,2]-A[:,2]))[k]
        for q in np.argsort(-z): n_=np.cross(B[k[q]]-A[k[q]],C[k[q]]-A[k[q]]); print(x,round(z[q],4),(n_/np.linalg.norm(n_)).round(2),round(lum[k[q]]),pele[k[q]])
