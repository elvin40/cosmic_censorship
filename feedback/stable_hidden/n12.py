"""Switch for n=1,2 (lam=1): b_n from ../target/hedge.py shooting, compared with P0*(al)."""
import sys; sys.path.insert(0,'../target'); from fsys import *; import hedge
def bn(al,n,lo,hi,tol):
    f=lambda b:hedge.nz(b,al,tol)[1]; 
    for _ in range(45):
        m=(lo+hi)/2; k=f(m)
        if k==0: break
        lo,hi=(m,hi) if k==f0(lo,al,tol) else (lo,m)
    return (lo+hi)/2
f0=lambda b,al,tol:hedge.nz(b,al,tol)[1]
for n,a0,a1 in ((1,.145,.158),(2,.2,.29)):
    for tol in (1e-9,1e-11):
        def h(al):
            B=np.geomspace(.05,2.5,60); S=[f0(b,al,1e-8) for b in B]; r=[i for i in range(59) if S[i]*S[i+1]<0]; r=r[::-1]; i=r[n]; return bn(al,n,B[i],B[i+1],tol)*(1-2*al)-P0star(al,1.,tol,lo=.01)
        r=brentq(h,a0,a1,xtol=1e-7); print('n',n,'tol',tol,'al',r,'k',1/r,'P0',P0star(r,1.,tol,lo=.01),flush=True)
