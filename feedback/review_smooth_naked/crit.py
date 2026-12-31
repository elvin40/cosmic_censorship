"""Candidate invariants at the critical mean, one harmonic; author's march with better start; pocket at <a>>1/2 with true short periods."""
import os,sys; os.environ['OMP_NUM_THREADS']='1'; sys.path.insert(0,'../smooth_naked')
from core import *; from multiprocessing import Pool; import ext as X
import warnings; warnings.filterwarnings('ignore')
cosd=lambda m,A2,f,n=96:(-m+(2*A2)**.5*np.cos(2*np.pi*np.arange(n)/n),f*P0)
def inv(c):
    q=c['q'];a=c['a'];th=c['th'];k=1+a; sg=np.sign(th.mean()); return dict(ratio=abs(c['m'])/c['m2'],qmean=(sg*q).mean(),thmean=(sg*th).mean(),thmax=(sg*th).max(),thmin=(sg*th).min(),B0mean=(sg*c['B0']).mean(),kth2=np.sqrt((a*th*th).mean()/a.mean()),th3=(k*th*(th*th-1)*sg).mean())
def crit(q):
    f,A=q;a,b=0.,A*A*1.35+.02
    for _ in range(11):
        m=(a+b)/2;ze,P=cosd(m,A*A,f);a,b=(m,b) if rays(series(ze,P))[0]=='naked' else (a,m)
    c=series(*cosd(a,A*A,f));return f,A,c['ab'],a,inv(c)
def pk(q):
    f,m,a0=q;c=series(*cosd(m,a0-m*m,f,32),M=12);return f,m,a0,c['ab'],march(c)[0],rays(c,dt=.002,gap=.01)[0],rays(c,dt=.005,gap=.02)[0]
if __name__=='__main__':
    with Pool(12) as p:
        print('author code, zero mean, A2=.6, P0: start s0 and tolerance')
        ze,P=cosd(0,.6,1)
        for n in (48,96):
            for s0,tol in ((1e-5,1e-8),(1e-4,1e-10),(1e-3,1e-10),(1e-2,1e-10),(1e-3,1e-12)): print(n,s0,tol,X.ext(X.Cone(cosd(0,.6,1,n)[0],P),s0=s0,rtol=tol,atol=tol/100)[:3],flush=True)
        for r in p.imap(crit,[(f,A) for f in (.125,.5,1,2,4) for A in (.1,.2,.3,.4,.5)]): print('P/P0 %.3f A %.2f <a> %.4f m %.4f |'%r[:4],' '.join('%s %.3f'%x for x in r[4].items()),flush=True)
        print('pockets, true periodic data')
        for r in p.imap(pk,[(f,m,a) for f in (1/64,1/16,1/4) for m,a in ((.49,.4913),(.48,.4813),(.51,.7613),(.53,.8113),(.53,.79),(.45,.6513),(.43,.6413))]): print(*r,flush=True)
