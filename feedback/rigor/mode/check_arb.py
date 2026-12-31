"""Independent check of cols.verify: the same residual e-U(lam,x) from exact integers (exact.py, full reference) and Arb recursion for O^-1, 300 bits. args: cfg"""
import sys; sys.path.insert(1,'..')
from cols import *
import cols, exact, flint
from exact import residual
flint.ctx.prec=600; cfg=json.load(open(sys.argv[1])); s=Cols(cfg); s.setcore(cfg['core']); z=np.load(cfg['ref']); e=300; Qz=np.vectorize(lambda x:round(Fr(float(x))*2**e),otypes=[object]); w=[(Qz(c.real),Qz(c.imag)) for c in z['w']]; mi=int(Fr(float(z['mu']))*2**e); M,N=w[0][0].shape; hh_=np.pad(z['a'],((0,0),(0,M-z['a'].shape[1]),(0,N-z['a'].shape[2]))); s_=flint.arb(float(z['s'])); keep={}
v0=Cols.verify
def v(self,j,m0,n0,ph,x,lam,we): keep.update(x=x.copy(),lam=lam); return v0(self,j,m0,n0,ph,x,lam,we)
Cols.verify=v; A=[(Qz(c.real),Qz(c.imag)) for c in hh_]; arb=flint.arb; acb=flint.acb; k1,k2=arb(s.N.k1),arb(s.N.k2); mu=arb(flint.fmpq(mi,2**e))
for j,m0,n0,ph in ((1,16,41,0),(3,1,0,0),(3,1,7,1)):
    r=s.column(j,m0,n0,ph); x=keep['x']; lam=Fr(keep['lam']); K=x.shape[2]; Nx=x.shape[1]; assert Nx<=N and 2*K<=M+1
    X=[(np.zeros((M,N),object),np.zeros((M,N),object)) for _ in range(4)]; q=Fr(s.N.k2)
    for i in range(4):
        for n in range(Nx):
            f=q**(n0-n)
            for k in range(K):
                for h in (0,1):
                    if x[i,n,k,h]: X[i][h][2*k+SM[i],n]=int(round(Fr(x[i,n,k,h])*f*2**e))
    P=residual([(a+c,b+t) for (a,b),(c,t) in zip(w,X)],mi,e); Q=residual([(a-c,b-t) for (a,b),(c,t) in zip(w,X)],mi,e); den=8*2**(2*e); L_=int(round(lam*2**e)); tot=arb(0)
    for i in range(4):
        MM,NN=P[i][0].shape; sp=2 if i==0 else 1
        for m in range(int(SM[i]),min(MM,200),2):
            t=[acb(0)]*(NN+3); yp=[acb(0)]*(NN+3); hh=arb(m)/2; line=arb(0)
            for n in range(NN-1,-1,-1):
                re=int(P[i][0][m,n]-Q[i][0][m,n]); im=int(P[i][1][m,n]-Q[i][1][m,n]); y=acb(arb(flint.fmpq(re,den)),arb(flint.fmpq(im,den)))
                if m<M and n<N and L_: y+=acb(arb(flint.fmpq(int(A[i][0][m,n])*L_,2**(2*e))),arb(flint.fmpq(int(A[i][1][m,n])*L_,2**(2*e))))
                y+=s_*acb(arb(flint.fmpq(int(X[i][0][m,n]),2**e)),arb(flint.fmpq(int(X[i][1][m,n]),2**e))) if m<M and n<N else 0; yp[n]=y; LL=acb(mu*(n+1)+s_,hh); t[n]=(y-yp[n+sp])/LL-acb(mu*(n+(sp==2))-s_,-hh)/LL*t[n+sp]; c=t[n]
                if (i,m,n)==(j,m0,n0): c-=acb(0,1) if ph else 1
                line+=(abs(c.real)+abs(c.imag))*k2**(n-n0)*(1 if n==0 else 2)
            tot+=line*k1**(m-m0)*(1 if m==0 else 2)*arb(s.N.g[i])/arb(s.N.g[j])
    tot/=(1 if m0==0 else 2)*(1 if n0==0 else 2); print(j+1,m0,n0,ph,'cols.py bound %.12f'%r['Z'],'exact value',tot.str(12),'steps',r['it'],flush=True); assert float(tot)<=r['Z']*(1+1e-9)
