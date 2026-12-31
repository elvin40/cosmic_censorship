"""Finer choice of domain for eps=4,5 and j=4 (kernel), then refinement of the control seeds near g_3."""
from kernfam import *
def pick2(kind,p):
    r=[]
    for ex in (1.015,1.025,1.04):
        for al in (.02,.05,.1,.2,.4,.8,1.2,1.6,2.,2.6,3.5,5.):
            if al*ex**2/(1+al)>=.985: continue
            for deg in (2,4,6,8,10):
                try: B,c,e=background(kind,p,al,ex,deg=deg,Nw=44)
                except Exception: continue
                x,z,w=nodes(26,18); U=B.jets(x,z)@c; g=full(U); ev=np.linalg.eigvalsh(g); sg=(ev[:,0]<0).all() and (ev[:,1]>0).all(); th=np.linspace(0,np.pi,161); bx,bz=np.sin(th),np.cos(th); gi=np.linalg.inv(full(B.jets(bx,bz)@c)); F=np.stack([0*bx,bx,0*bx,bz],1); q=np.einsum('pa,pab,pb->p',F,gi,F).max(); R=np.sqrt(((ricci_all(U)*w[:,None])**2).sum())
                r.append((not(sg and q<0 and R<1e-3),float(q),al,ex,deg,float(R),bool(sg)))
    return sorted(r)
for kind,p in (('eps',4.),('eps',5.),('j',4),('j',5)):
    r=pick2(kind,p); print(kind,p,'best',r[:3],flush=True)
    if r and not r[0][0]:
        _,q,al,ex,deg,R,_=r[0]; B,c,e=background(kind,p,al,ex,deg=deg,Nw=44)
        for nz,nw in ((8,8),(8,11),(8,14)):
            qv,gd,bg=kernel(B,c,nz,nw,True); d=dict(kind=kind,p=p,nz=nz,nw=nw,al=al,ex=ex,deg=deg,qbdry=q,bg=bg,gauge=gd,q=[float('%.3g'%v) for v in qv]); print(d,flush=True); open('kernfam.jsonl','a').write(json.dumps(d)+'\n')
