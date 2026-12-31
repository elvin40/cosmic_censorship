"""Corrected parts A and B of leave.py. A: U1 = d theta/d sigma at the ray v=1 (s=1); fit log|U1-U1*| against t, U1*=(1-K^2)/(k^3(1-2K)) the smooth self-similar value; prediction 2K-1.
B: center slope S(d), d=1-y, compared with the UNSMOOTHED datum on the same grid; exit label = largest d where |S/S0-1|>.2; exit radius = r on the ray v=1 at that cone, against w."""
from leave import *
def job(a):
    K,w,N=a;kap=K/(1-K);R=1.6;v=dn.grid(R,N,1.,w*.3,.85);n=int(np.argmin(abs(v-1)));v[n]=1.;fs=mol(K,w);f0=kfam(K);h1=float(f0(np.array([1.]))[0])
    hs=fs(v);h0=np.where(v<=1,f0(np.minimum(v,1.)),h1-2*np.minimum(1,(np.maximum(v-1,0)/.3)**kap));ys=np.unique([int(np.argmin(abs(1-v[:n]-d))) for d in np.geomspace(.6,.3*w,60)])
    Rr,H,T,Kc=cones(v,hs,ys,n);K0=cones(v,h0,ys[:1],n)[3];U=(1-K*K)/(K**1.5*(1-2*K));A=[]
    for q,i in enumerate(ys):
        if not Rr[q,n]>0 or n-i<8: continue
        s=np.log(Rr[q,n-2:n+3]/Rr[q,n]);A.append((-np.log(Rr[q,n]),np.polyfit(s,T[q][n-2:n+3],2)[1]-U,1-v[i],T[q,n]))
    A=np.array(A);g=(A[:,2]>5*w)&(A[:,2]<.3);sl=np.polyfit(A[g,0],np.log(abs(A[g,1])),1)[0]
    d=np.geomspace(.3,.1*w,150);l=-np.log(d);S,S0=[np.gradient(np.interp(1-d,v[:n+1],k[:n+1]),l) for k in (Kc,K0)];b=np.where(abs(S/S0-1)>.2)[0];de=d[b[0]] if len(b) else np.nan
    re=np.exp(-np.interp(-np.log(de),-np.log(A[:,2]),A[:,0])) if len(b) else np.nan
    return K,w,N,sl,A[0,1],de/w,re,S0[70]
if __name__=='__main__':
    J=[(K,w,N) for N in (800,1600) for K in (.1,.2) for w in (1e-2,3e-3,1e-3,3e-4,1e-4)]
    with get_context('fork').Pool(8) as P: o=P.map(job,J)
    with open('exit.log','w') as fh:
        for x in o: print('K %.1f w %.0e N %d | slope of U1-U1*: %.3f, first value %.1f | exit label/w %.2f, r_C at exit %.3e | S0 middle %.4f'%x,file=fh)
        for N in (800,1600):
            for K in (.1,.2): q=np.array([x for x in o if x[0]==K and x[2]==N]);print('N %d K %.1f: d log r_exit/d log w = %.3f, predicted %.3f; pred slope U1 %.2f'%(N,K,np.polyfit(np.log(q[:,1]),np.log(q[:,6]),1)[0],1/(1-K),2*K-1),file=fh)
