"""Fit h(center)=c-k log(u*-u) on the monotone part of tuned runs near the end of the jump line."""
from look import *; from scipy.optimize import least_squares
def J(a):
    i,j,N=a; q=crit(pt(i,j),N=N,tols=(1e-14,),A0=2.3); o=q['o']; U,C,M=o[2:5]; e=extrema(U,C); p,r=e[3],e[4]; out=[]
    for f0,f1 in ((.25,.75),(.35,.75),(.35,.85),(.3,.65)):
        s=slice(p+int(np.argmax(C[p:r]>C[p]+f0*(C[r]-C[p]))),p+int(np.argmax(C[p:r]>C[p]+f1*(C[r]-C[p])))); u,c=U[s],C[s]; best=None
        for d in np.geomspace(1e-5,.05,60):
            us=u[-1]+d; A=np.c_[np.ones(len(u)),-np.log(us-u)]; x,*_=np.linalg.lstsq(A,c,rcond=None); r2=np.sqrt(np.mean((A@x-c)**2))
            if best is None or r2<best[0]: best=(r2,us,x[1],len(u),np.log((us-u[0])/(us-u[-1])))
        out.append('k %.4f u* %.5f rms %.0e T-length %.2f'%(best[2],best[1],best[0],best[4]))
    return a,(U[p],C[p]),(U[r],C[r]),out
if __name__=='__main__':
    with get_context('fork').Pool(6) as P:
        for r in P.imap(J,[(1.9446777,1.81,600),(1.9446866,1.8223,600),(1.9446188311,1.825077,600),(1.9446188311,1.825077,1200),(1.9445785356,1.826523,600),(1.9445691409,1.8268,600)]): print(*r[:3],*r[3],sep='\n  ')
