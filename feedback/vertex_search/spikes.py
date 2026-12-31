"""Flagged seeds that approach flat space with a spike: refine to n=16, report the size of tr Q (zero in vacuum) and the curvature inside |y|<0.8."""
from inv import *
def trQ(U):
    W,g,_=riem_all(U); Gi=np.linalg.inv(g); return np.abs(np.einsum('pabcd,pac,pbd->p',W,Gi,Gi))
for sd in (230,484,550,245,383,623):
    c=np.load(f'runs/sol/ref_B1_{sd}.npy'); n0=[n for n in (6,8,10,12) if Basis(n,True).N==len(c)][0]; A=Solver(n0,True)
    for n in range(n0,17,2):
        T=Solver(n,True); c=lift(A,T,c); A=T
        if n>n0: c,h=T.newton(c,it=60,stall=15)
        U=T.Jf@c; I,J,V=IJ(U); r=np.hypot(T.xf,T.zf); a=np.sqrt(np.abs(I/6))*np.abs(V); k=np.argmax(a); ks=r<.8
        print(sd,'n',n,'residual %.1e fine %.1e'%(T.merit(c),T.fine(c)),'max sqrt|I/6||V| %.3g at |y|=%.2f z=%.2f'%(a[k],r[k],T.zf[k]),'inside 0.8: %.2g'%a[ks].max(),'|scalar curvature|/sqrt|I| there %.2g'%(trQ(U)[k]/np.sqrt(np.abs(I[k]))),flush=True)
