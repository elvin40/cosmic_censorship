"""Echoing deformation of Kasner (-1,2,2)/3: smallest residual / echo size at small prescribed echo size and frequency (linear regime). Bounded below = no bifurcation."""
from pins import *
from pinscan import ompin
import echo,json
L=[Solver(Axi(n,refl=True),M=1) for n in (6,8,10,12)]
for S in L: S.sc[:]=np.append(np.outer(.75**S.md,.9**S.B.deg).ravel(),.3)
for om in (.5,1.,1.5,2.,3.,4.,6.,8.,11.):
    out=[]
    for sd in (0,1):
        rng=np.random.default_rng(sd); S=L[0]; u=S.fit(diagcone([1/3,1/3,4/3],[3.15,3.15,1.6]),om); u[S.B.N:-1]+=.01*rng.normal(size=2*S.B.N)*S.sc[S.B.N:-1]; o=[]
        for i,S in enumerate(L):
            if i: u=lift(L[i-1],S,u)
            for E in ((.01,) if i else (.01,)):
                u,H=S.newton(u,it=40,stall=10,ex=both(echopin(S,E,wt=3.),ompin(om)))
            a=echo.st(S,u); o.append(float('%.3g'%(S.merit(u)/max(a['dX'],1e-9))))
        out.append((o,'dX %.4f X %.3f'%(a['dX'],a['X'])))
    print(om,out,flush=True)
