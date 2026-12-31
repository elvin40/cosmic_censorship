"""Zero modes at converged solutions g_eps and g_2 (background refined at degree n first)."""
from kernel import *; from exact import setup; import glob
for kind,p,al in (('eps',.3,.3),('eps',.6,.3)):
    for n in (8,10,12,14):
        S=Solver(n,True,over=5); c,_=setup(S,kind,p,al); c,h=S.newton(c,it=60,stall=15); s=summary(S,c); q,k=zero_modes(S,c); print('g_eps start',p,'n',n,'residual %.1e'%h[-1],'eps now %.4f'%np.tan(s['phase']),'gauge dim',k,'q',np.array2string(q[:6],precision=2),flush=True)
for f in ('runs/sol/ref_B1_716.npy','runs/sol/B0_445.npy'):
    c=np.load(f); P=None
    for n in (6,8,10,12,14):
        for tw in (False,True):
            if Basis(n,tw).N==len(c): P=(n,tw)
    A=Solver(P[0],P[1])
    for n in range(P[0],15,2):
        T=Solver(n,P[1],over=5); c=lift(A,T,c); c,h=T.newton(c,it=60,stall=15); A=T; s=summary(T,c); q,k=zero_modes(T,c); print(f[9:],'n',n,'residual %.1e'%h[-1],'psi %.5f'%s['psi'],'gauge dim',k,'q',np.array2string(q[:6],precision=2),flush=True)
