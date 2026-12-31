"""Far ray at fixed radius, close to the threshold: P_r, M_r, kappa_r on three grids with nested points (N-1 doubled), Richardson value. One ray per run: v given as fraction. rdeep.log"""
from radius2 import *
def job(z):
    k,eps,V=z;c,ex=centre(k,eps);out=[]
    X=None
    for N in (601,1201,2401):
        R=L[k][0];v=dn.grid(R,N,c,.3*eps**ex,.7);h=L[k][1](v+1e-300);h=h*thr(v,h,1e-15)*(1-eps);C,K,kap,A,S=d(v,h,h,True)
        s=(N-1)//600;j=int(np.searchsorted(v[::s],V))*s;q=np.arange(0,j-4,1);kd,X1,r,mu,KK,ka=(S[a][q,j] for a in (0,3,5,6,7,8));kr=ka-mu/(1-mu)*X1/2/kd;del S
        # common radii: interpolate kappa_r in r
        g=np.linspace(v[j]*.995,v[j]*.02,1500);o=np.interp(-g,-r,kr);out.append(o);x=np.diff(np.r_[0,kr]);P=np.cumsum(np.maximum(x,0));M=np.cumsum(np.maximum(-x,0));w=M/np.maximum(P,1e-300);i=int(np.argmax(w[5:]))+5;out.append('N %d rho_r %.4f (r/v %.3f K %.3g kr %.4g) rho_y %.4f'%(N,w[i],r[i]/v[j],KK[i],kr[i],A[0,j]));last=(v[j],r,KK)
    a,b,e=out[0],out[2],out[4];q=(4*e-b)/3;f=lambda k:(lambda x:np.max(np.cumsum(np.maximum(-x,0))[3:]/np.maximum(np.cumsum(np.maximum(x,0)),1e-300)[3:]))(np.diff(np.r_[0,k]))
    return '%-16s eps %.0e ray v %.3f vstar %.4f | '%(k,eps,last[0],c)+'; '.join(out[1::2])+' | Richardson rho_r %.4f (from 601,1201: %.4f); lowest kappa_r/K(first grid radii excluded) %.3f; convergence ratio %.2f'%(f(q),f((4*b-a)/3),float((q/np.interp(-g,-last[1],last[2]))[3:].min()),np.abs(a-b).max()/np.abs(b-e).max())
if __name__=='__main__':
    with get_context('fork').Pool(3) as p:
        for r in p.imap(job,[(k,e,V) for k,V in (('ker_0.05_1_1.5',2.23),('ker_0.05_1_1.5',.6),('dbl3_-0.001',10.5),('far_9_0.4_0.1',9.),('echo1',1.9)) for e in (1e-4,1e-6,1e-8,1e-9)]): print(r,flush=True)
