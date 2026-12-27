exec(open('masc2.py').read().replace("__name__=='__main__'","False"))
import heapq
fran=np.zeros(len(pos),bool)
hw=(w*(jo==ix['head'])).sum(1)
va=np.zeros(len(u_),bool); vn=np.zeros(len(u_),bool); mane=crina.copy()
for t,f_ in enumerate(F): (va if mane[t] else vn)[f_]=True
sk=va&vn; so=va&~vn
adj=[[] for _ in u_]
for t in np.where(mane)[0]:
    a,b,c=F[t]
    for p,q in((a,b),(b,c),(c,a)): d=np.linalg.norm(u_[p]-u_[q]); adj[p].append((q,d)); adj[q].append((p,d))
D=np.full(len(u_),9.); h=[]
for i in np.where(sk)[0]: D[i]=0; heapq.heappush(h,(0,i))
while h:
    d,i=heapq.heappop(h)
    if d>D[i]: continue
    for q,l in adj[i]:
        if d+l<D[q]: D[q]=d+l; heapq.heappush(h,(d+l,q))
D[~va]=0; D[D>8]=0
k=np.clip((D[inv]-.012)/.09,0,1); k=k*k*(3-2*k); k[hw>.25]=0
print('crina verts',(k>.02).sum(),'max d',D.max()); q=(k*255).round().astype(np.uint8); m=q>4
b64=lambda a: base64.b64encode(np.asarray(a,np.uint8).tobytes()).decode()
o={'nT':len(idx),'nV':len(pos),'pele':b64(np.packbits(pele)),'onde':b64(np.packbits(m)),'quanto':b64(q[m])}
bn_={}
for kk in range(4):
    for i in np.where(m)[0]: bn_[nm[jo[i,kk]]]=bn_.get(nm[jo[i,kk]],0)+w[i,kk]*k[i]
print({a:round(b,1) for a,b in bn_.items() if b>.5}); print({a:len(b) if isinstance(b,str) else b for a,b in o.items()}); json.dump(o,open('potro_masc.json','w'))
# cor do pelo junto ao olho e no focinho, na textura
for c_,r in (((.0405,.625,.337),.02),((0,.539,.41),.02)):
    s_=(np.linalg.norm(cen-np.array(c_),axis=1)<r)&pele; print(c_,np.median(med_[s_],0) if 'med_' in globals() else np.median(fc[s_],0))
tl=[n for n in nm if 'tail' in n]; print([(n,round(float((w*(jo==ix[n])).sum()),1),bind[ix[n]][:3,3].round(3).tolist()) for n in tl]); print([(n,bind[ix[n]][:3,3].round(3).tolist()) for n in ('head','neck2','neck1','neck_01','chest','ear.L_01','ear.L_02','frontLeg.L_02','frontUpr.L','frontLwr.L','frontHorselink.L','rearUpr.L','rearLeg.L_02','rearLwr.L','rearLeg.L_04','hips')])
