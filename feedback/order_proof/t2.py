"""(a) min generalized eigenvalue of D_h relative to the weak form D_0 (h=0) at labels (y,v); (b) weights for the target -r(Y,V)"""
import sys,scipy.linalg as sl;from two import *;from wt import fwd
N=int(sys.argv[1]);v=np.linspace(0,3,N);n=11
F=np.array([np.cos(np.pi*q*v/3) for q in range(1,n+1)])
c,K0,k0=resp(v,0*v,F)
S=np.linspace(0,3,61);M=61;Z=np.linspace(0,3,M);src=np.array([(i,j) for i in range(M-1) for j in range(i+1,M)])
for nm,f in FAM.items():
    s0=thr(v,f(v));t0=thr(Z,f(Z))
    for x in (.3,.9,.99,.999):
        c,K,k=resp(v,f(v)*s0*x,F)
        if c: continue
        w=(9,0,0,0);wa=(9,0,0,0);we=(9,0,0,0)
        for i in range(N//20,N,max(1,N//40)):
            for j in range(max(i,N//15),N,max(1,N//40)):
                A,B=mat(k[:,i,j],n),mat(k0[:,i,j],n);s,Q=np.linalg.eigh(B);ok=s>1e-7*s[-1];Q=Q[:,ok]/np.sqrt(s[ok]);z=np.linalg.eigvalsh(Q.T@A@Q)[0]
                if z<w[0]: w=(z,v[i],v[j],K[i,j])
                if i==j and z<wa[0]: wa=(z,v[i],v[j],K[i,j])
                q=z/np.exp(K[i,j])
                if q<we[0]: we=(q,v[i],v[j],K[i,j])
        out=[]
        for Y in (M//4,M//2,3*M//4):
            kk=fwd(Z,f(Z)*t0*x,src,Y);h=f(Z)*t0*x
            # background K at Y
            Kb=np.zeros(M);hb=h.copy();o=np.zeros(3);a1,b1,a2,b2=np.zeros((4,M))
            for i in range(Y):
                d=Z[i+1]-Z[i];dn.rhs(Z,hb,Kb,i,M,a1,b1,o);dn.rhs(Z,hb+d*b1,Kb+d*a1,i+1,M,a2,b2,o);hb[i+1:]+=d*(b1+b2)[i+1:]/2;Kb[i+1:]+=d*(a1+a2)[i+1:]/2
            l=np.exp(-Kb)*kk;R=np.zeros_like(kk);R[:,Y+1:]=np.cumsum((l[:,Y+1:]+l[:,Y:-1])/2*(Z[1]-Z[0]),1)
            for V in ((Y+M)//2,M-1):
                ww=R[:,V];neg=ww<-1e-12*ww.max();q=src[ww.argmin()];out.append('%.1e/%.4f(%.2f,%.2f)'%(ww.min()/ww.max(),-ww[neg].sum()/np.abs(ww).sum(),Z[q[0]],Z[q[1]]))
        print(nm,x,'min D_h/D_0: all %.4f (y %.2f v %.2f K %.2e) arrival %.4f (y %.2f v %.2f K %.2e)'%(w+wa),'/e^K %.4f (%.2f %.2f %.2g)'%we,'| r-weights',*out,flush=True)
