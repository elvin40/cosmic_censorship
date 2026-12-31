"""quick_barrier.py / quick_barrier2.py checked with exact third-order jets of s4. concavity of e^{-K} in s: min over rays (arrival) and over all labels of (K_ss-K_s^2)/K_ss; barrier ratio |K_sss|/K_ss^1.5 on the critical ray, and its largest value over all rays with K_ss resolved.
Critical ray found on a domain long enough to contain it. Unresolved log data of RATIO 5.4 at the end."""
from s4 import *;import sys;from c_ratio import f as ker;from scipy.interpolate import CubicSpline as CS
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
z2,z3=[np.load(p) for p in ('../convex_proof_2/echo.npz','echo3.npz')]
def ec(z,t): C=CS(z['x'],z['h'][t]);a,b=float(C(1.)),float(C(1.,1));return lambda r:np.where(r<=1,C(np.minimum(r,1.)),a+b*(r-1)*np.exp(-2*(r-1)**2))
F={'one pulse':(4.5,lambda v:v*G(v,1.2,.35)),'two opposite':(5.,lambda v:G(v,1.,.3)-.7*G(v,2.,.25)),'packet':(5.,lambda v:np.sin(6*v)*G(v,1.5,.6)),'far shells':(5.,lambda v:G(v,.5,.12)+.9*G(v,2.5,.12)),'core+weak far':(4.,lambda v:G(v,.4,.15)+.15*G(v,2.3,.4)),
 'high freq':(5.,lambda v:np.sin(25*v)*G(v,1.5,.5)),'tent':(4.,lambda v:np.maximum(0,1-np.abs(v-1.3)/.4)),'steps':(4.5,lambda v:np.tanh(40*(v-1))*G(v,1.2,.5)),'ker':(3.,ker),'echo2':(2.,ec(z2,0)),'echo2b':(2.,ec(z2,4)),'echo3':(2.,ec(z3,0)),'echo3b':(2.,ec(z3,3)),'echo3c':(2.,ec(z3,6))}
def grid(R,f,eps,N,ex=.23):
    v,vp=lin(R,801);t=thr(v,vp,f(v),1e-6);K=run(v,vp,t*f(v)[None],False,False)[2][0];c=v[np.nanargmax(K[:-3])];e=1e-3
    for q in (1e-2,1e-4,1e-6,1e-8):
        if q<eps*.99: break
        v,vp=sinhgrid(R,801,c,.1*q**ex*c,.7);t=thr(v,vp,f(v),1e-14);K=run(v,vp,t*(1-q)*f(v)[None],False,False)[2][0];c=v[np.nanargmax(K[:-3])]
    v,vp=sinhgrid(R,N,c,.1*eps**ex*c,.7);t=thr(v,vp,f(v),1e-15);return v,vp,t,c
def ana(v,vp,h,s,j0):
    KK,SS,Kc,q=run(v,vp,ser(h,h/s,0*h,0*h));K,a,b,c=Kc;N=len(v);g=np.arange(N)[None]>=np.arange(0,N,2)[:,None]+2;g[:,:j0]=False;a2,b2=KK[:,1],2*KK[:,2]
    J=np.arange(j0,N);co=1-a[J]**2/(2*b[J]);g&=(KK[:,0]>1e-12)&(b2>1e-8*b2.max(1,keepdims=True));lab=np.where(g,1-a2**2/np.where(g,b2,1),9.)
    p=j0+np.argmax(K[J]);r=abs(6*c)/(2*b)**1.5;w=np.unravel_index(lab.argmin(),lab.shape);E=np.where(g&(KK[:,0]>1e-9),s*a2/(2*np.expm1(KK[:,0])),9)
    return q,v[p],K[p],r[p],co.min(),v[J[co.argmin()]],lab.min(),v[2*w[0]],v[w[1]],r[J].max(),v[J[r[J].argmax()]],E.min(),b[J].min()/b[J].max()
if __name__=='__main__':
    from multiprocessing import get_context
    def jb(a):
        n,e,N=a
        try:
            R,f=F[n];ex=.23 if n[:4]!='echo' else (1-.661)/2.877 if n[4]=='2' else (1-.768)/3.09;v,vp,t,c=grid(R,f,e,N,ex);s=t*(1-e);o=ana(v,vp,s*f(v),s,N//20);return '%s|%.0e|%d| code %d crit ray %.4f K %.3f barrier ratio there %.4f | arrival: min 1-K_s^2/K_ss %.5f at v %.3f | all labels: %.5f at (%.3f,%.3f) | largest ratio on any ray %.2f at v %.3f | min kappa/(2(e^K-1)) %.5f | minK_ss/max %.1e'%(*a,*o)
        except Exception as x: return '%s|%.0e|%d| error %r'%(*a,x)
    import os;P='c_conc.csv';done={'|'.join(l.split('|')[:3]) for l in open(P)} if os.path.exists(P) else set()
    J=[(n,e,N) for N in (401,801,1601) for e in (.5,1e-1,1e-2,1e-3,1e-4,1e-6,1e-8) for n in F];J=[a for a in J if '%s|%.0e|%d'%a not in done]
    with get_context('fork').Pool(4) as p,open(P,'a') as fh:
        for r in p.imap(jb,J): fh.write(r+'\n');fh.flush()
