"""Adversarial search at interior labels, exact jets along h+t d (review_four/s4.py, order 4).
mode G: min over labels of G/(S/(v-y)), G=1-S1^2/(4 S0 S2) (sqrt S convex iff S2>=0, G>=0).
mode V: inequality (V): A=2 w2-w1 rho+w0 rho^2/2 >=0, w=1-lambda, rho=S1/S0; objective A/(|2w2|+|w1 rho|+w0 rho^2/2)/w0.
Each new best must also hold on a grid 1.5 times finer. One row per chain in adv.csv, best coefficients in best/; skip if done."""
import sys,os;sys.path.insert(0,'../review_four');from s4 import *;from opt import cma;from multiprocessing import get_context;from scipy.interpolate import CubicSpline as CS
z=np.load('../convex_proof_2/echo.npz');EX,EH=z['x'],z['h'];sig=lambda t:1/(1+np.exp(-t))
DIM=dict(cos=32,log=32,pul=24,step=24,logp=11,echo=30)
def fun(b,c,x):
    if b in('pul','step'):
        o=[0.,0.]
        for k in range(6):
            a=np.exp(-7*sig(c[4*k]));w=a*(.05+.6*sig(c[4*k+1]));p=np.exp(-((x-a)/w)**2) if b=='pul' else .5*np.tanh((x-a)/w);o=[o[0]+c[4*k+2]*p,o[1]+c[4*k+3]*p]
        return o
    if b=='logp':   # slowly varying log profile and two outer pulses, free positions (class of ATOMS 3.2)
        d1,d2=1e-5*np.exp(2*np.tanh(c[0])),10**(-2+np.tanh(c[1]));p=.5*np.log((x*x+d1*d1)/(x*x+d2*d2))+x*x*(1/(x*x+d1*d1)-1/(x*x+d2*d2));q=np.exp(-((x-.75)/(.03+.1*sig(c[2])))**2);a=.02+.5*sig(c[9]);u=np.exp(-((x-a)/(a*(.05+.4*sig(c[10]))))**2)
        return c[3]*p+c[4]*q+c[5]*u,c[6]*p+c[7]*q+c[8]*u
    n=DIM[b]//2
    if b=='cos': B=np.array([np.cos(np.pi*k*x)/k**.3 for k in range(1,n+1)])
    elif b=='log': B=np.array([np.tanh(np.log((x+1e-9)/c0)/.4) for c0 in np.geomspace(3e-4,.95,n)])
    else: e=CS(EX,EH[0])(np.minimum(x,1.));B=np.array([10*e/np.ptp(e)]+[np.cos(np.pi*k*x) for k in range(1,n)])
    return c[:n]@B,c[n:]@B
def val(c,b,m,f,N,full=0):
    lg=b in('log','pul','step','logp');v,vp=sinhgrid(1.,N,0.,1e-4,.75) if lg else lin(1.,N)
    h,d=fun(b,c,v);h=h-h[0];d=d-d[0];h=h/abs(h).max();d=d/abs(d).max();s=thr(v,vp,h,1e-3 if f<.9 else 3e-5 if f<.995 else 1e-6);KK,SS,Kc,e=run(v,vp,ser(f*s*h,.3*s*d,0*h))
    if e!=-1: return 1e3
    i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=max(3,N//40);M=(j>=i+g)&(j>=2*g)&(i>0)&(v[None]>(3e-4 if lg else 0));S0,S1,S2=SS[:,0],SS[:,1],SS[:,2];dv=v[None]-v[i]
    with np.errstate(all='ignore'):
        if m=='G': M=M&(S0>1e-4*dv)&(S0/dv>1e-3*np.max(np.where(M,S0/dv,0)));w=np.where(M,np.where(S2>0,(1-S1**2/(4*S0*S2))/(S0/dv),-1e3),1e9)
        else:
            E=np.exp(-KK[:,0]);w0=-np.expm1(-KK[:,0]);w1=E*KK[:,1];w2=E*(KK[:,2]-KK[:,1]**2/2);r=S1/S0;M=M&(w0>1e-4)&(w0>1e-3*np.max(np.where(M,w0,0)))&(S0>1e-4*dv);w=np.where(M,(2*w2-w1*r+w0*r*r/2)/(2*abs(w2)+abs(w1*r)+w0*r*r/2)/w0,1e9)
    k=np.unravel_index(np.argmin(np.where(np.isfinite(w),w,1e9)),w.shape)
    return (float(w[k]),float(v[2*k[0]]),float(v[k[1]]),float(S0[k]/(v[k[1]]-v[2*k[0]])),float(KK[k[0],0,k[1]])) if full else float(w[k])
def job(a):
    b,m,f,sd=a;Q=[1e9];g=np.random.default_rng(sd+100*len(b));c=g.normal(size=DIM[b])
    if b=='echo': c=.1*c;c[0]=1
    def F(c):
        try:
            n0=121 if b in('cos','echo') else 241;q=val(c,b,m,f,n0)
            if q<Q[0]: q=max(q,val(c,b,m,f,n0*3//2//4*4+1));Q[0]=min(Q[0],q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c,y=cma(F,c,.4 if b!='echo' else .08,GENS,12,sd);np.save('best/%s_%s_%g_%d.npy'%a,c);o=[]
    for N in ((241,481) if b in('cos','echo') else (481,961)):
        try:o.append(val(c,b,m,f,N,1))
        except Exception: o.append(None)
    return a,y,o
GENS=60
if __name__=='__main__':
    os.makedirs('best',exist_ok=True);F='adv.csv';done={l.split('|')[0] for l in open(F)} if os.path.exists(F) else set()
    J=[(b,m,f,s) for s in range(int(sys.argv[1]),int(sys.argv[2])) for f in (.9,.999,.5) for m in 'VG' for b in DIM];J=[a for a in J if '%s,%s,%g,%d'%a not in done]
    with get_context('spawn').Pool(int(sys.argv[3])) as P,open(F,'a') as fh:
        for a,y,o in P.imap_unordered(job,J): fh.write('%s,%s,%g,%d|%.4g|'%(*a,y)+' ; '.join('%.4g @(%.3g,%.3g) S/(v-y) %.2e K %.2g'%q if isinstance(q,tuple) else 'collapsed' for q in o)+'\n');fh.flush()
