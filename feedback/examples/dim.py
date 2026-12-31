"""Continuation of the threshold solution in the spacetime dimension D (real). Saves sol/thr_D*.npz (u,nt,nx,D) and data/dim.jsonl. Skips finished D."""
from dss import *; import json,os,sys,time
def go(Ds,g,u0,q0,tag=''):
    prev=None; DL=None; u=u0; q=q0
    for D in Ds:
        fn='sol/thr_D%.2f%s.npz'%(D,tag); p=Prob(*g,N=D-2.)
        if os.path.exists(fn): v=np.load(fn)['u']; ok=True; r=0
        else:
            w=resample(q,u,p); w=2*w-prev[0] if prev is not None and abs(D-2*prev[2]+prev[1])<1e-9 else w; v,r,ok=p.newton(w,tol=1e-10,it=40)
            if not ok: v,r,ok=p.newton(resample(q,u,p),tol=1e-10,it=60)
        if not ok: print('stop at D',D,r); return
        np.savez(fn,u=v,nt=g[0],nx=g[1],D=D,alt=True); w,l=floquet(p,v); i=info(p,v); o=dict(D=D,grid=g,F=float(r),**{k:float(x) for k,x in i.items()},mult=[str(np.round(z,4)) for z in w[:7]],rates=[round(float(z),4) for z in l[:7]]); print(json.dumps(o),flush=True); open('data/dim.jsonl','a').write(json.dumps(o)+'\n')
        prev=(resample(q,u,p),DL,D) if DL is not None else None; DL=D; u,q=v,p
if __name__=='__main__':
    z=np.load('sol/thr_raw.npz'); q=Prob(int(z['nt']),int(z['nx'])); g=(32,56)
    if sys.argv[1]=='up': go([4.]+[4.25+.25*k for k in range(48)],g,z['u'],q)
    else: go([3.9-.1*k for k in range(9)],(40,64),z['u'],q)
