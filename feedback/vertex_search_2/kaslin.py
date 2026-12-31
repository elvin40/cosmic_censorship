"""Linearized echoing deformations of Kasner: c(om)=min |dRic h| over h~e^{i om s} with unit relative change of the central curvature X (gauge invariant, X constant). 0 = zero mode."""
from pins import *
import sys
def run(B,c,a,oms):
    S=Solver(B,M=1); S0=Solver(B); u0=S0.fit(diagcone(c,a)); u0,_=S0.newton(u0,it=20); out=[]
    J=B.jets(np.zeros((1,3)))
    for om in oms:
        u=lift(S0,S,u0) if False else np.concatenate([u0,np.zeros(2*B.N),[om]]); A,b=S.system(u); A=A[:,B.N:-1]
        # dX/X for mode 1: X=K f^4/16, f'+f=a
        U=S.U(u,J); K,D=lin(U,1); a0=np.sqrt(-U[0,0]); dK=S.chain(D,u,J)[:,B.N:-1]/K[0,0]; Du=np.zeros((S.nt,1,D.shape[2])); Du[:,0,0]=-.5/a0; da=S.chain(Du,u,J)[:,B.N:-1]/a0
        th=np.arange(S.nt)*2*np.pi/S.nt; z=2/S.nt*np.exp(-1j*th); L=z@dK+4*(z@da)/(1+1j*om); L=np.array([L.real,L.imag])
        n=np.linalg.norm(A,axis=0)+1e-9; Q=A/n; U_,s,Vt=np.linalg.svd(Q,full_matrices=False); LL=(L/n)@Vt.T; good=s>1e-9*s[0]; g=np.linalg.norm(LL[:,~good]); M=(LL[:,good]/s[good]); out.append((1/np.linalg.svd(M,compute_uv=False)[0],g))
    return out
if __name__=='__main__':
    oms=[.25,.5,1.,1.5,2.,3.,4.,6.,8.,11.,15.]; print('om',oms)
    for n in (6,8,10,12): r=run(Axi(n),np.array([1/3,1/3,4/3]),np.array([3.4,3.4,1.7]),oms); print('u=1 axisym n',n,['%.3f'%x for x,_ in r],'null part %.0e'%max(y for _,y in r),flush=True)
    for uu in (1.7,3.):
        c=1-kas(uu); a=1.08/np.sqrt(c.min()*c)
        for n in (6,8,10): r=run(Cub(n,'D2h'),c,a,oms); print('u=%.1f D2h n'%uu,n,['%.3f'%x for x,_ in r],'null part %.0e'%max(y for _,y in r),flush=True)
