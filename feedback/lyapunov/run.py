import sys,os,time; from gen import *; from data import *
import gen
def thr(f,R,cs,core,tol):
    v,vp=grid(R,801,cs or [(R/2,R/2,.8)]); reg=lambda s:(lambda q:q[4]>=800 and q[5]==801)(go(v,vp,s*f(v)+core(v))); lo=hi=1e-3
    if not reg(lo): return None
    while reg(hi) and hi<1e3: lo=hi; hi*=1.5
    while hi/lo-1>tol:
        m=(lo*hi)**.5
        if reg(m): lo=m
        else: hi=m
    return hi
fam,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs('orb',exist_ok=True)
for k in range(a,b):
    fn='orb/%s_%d.npz'%(fam,k)
    if os.path.exists(fn): continue
    t0=time.time()
    try:
        if fam=='homo':     # K=1/3 cone, bump at distance d from C, height amp*d^(1/2) in theta: past limit K=1/3, future limit K=1/3
            h0,xm=css(0); d,amp=[(1e-2,.8),(1e-3,.8),(1e-4,.8),(1e-5,.8),(1e-3,-.8),(1e-4,-.8),(1e-4,1.6),(1e-5,1.6),(1e-5,-1.6)][k]
            bump=lambda v:np.where(abs(v-(1-d))<.5*d,np.exp(4-1/np.clip(.25-((v-(1-d))/d)**2,1e-9,1)),0.); f=lambda v:h0(v)+amp*d**.5*bump(v); o=orbit(f,1.035,2401,[(1.,d/3,.8)],V=1.,verb=False)
        else:
            q=family(fam,k); f,R,cs,x=q[:4]; core=q[4] if len(q)>4 else (lambda v:0*v); s=thr(f,R,cs,core,1e-12 if fam=='near' else 1e-3)
            if s is None: print(fam,k,'core collapses',flush=True); continue
            o=orbit(lambda v:x*s*f(v)+core(v),R,2401,cs,dt=.15)
        if o is None: print(fam,k,'no collapse',flush=True); continue
        np.savez_compressed(fn,**{n:np.asarray(z,dtype=np.float32 if n in 'PFG' else np.float64) for n,z in o.items() if n!='P' or fam=='homo'}); t,c=o['t'],o['c']
        # check theta_C' = a theta_C + zeta_C
        m=len(t)//2; lhs=np.diff(c[:,1]); rhs=np.diff(t)*(c[1:,0]*c[1:,1]+c[1:,2]+c[:-1,0]*c[:-1,1]+c[:-1,2])/2
        print(fam,k,'V %.8f w %.0e t-range %.1f n %d err %.1e law-res %.1e a_C start/end %.3f %.3f max th %.2f %.0fs'%(o['V'],o['w'],np.ptp(t),len(t),o['err'],np.median(abs(lhs-rhs)),c[0,0],c[-1,0],abs(c[:,1]).max(),time.time()-t0),flush=True)
    except Exception as e: print(fam,k,'ERR',repr(e)[:200],flush=True)
