"""(A) |p(x)| <= 4 q omega(x), omega=int_0^x (1-log t)/(1-t)dt, for slope q=.2 (theorem) and for larger q (information).
(B) K >= 4 l^2 + log(1-mu_0), l=int r theta_0 dr (V=1).
(C) D^2 of G=log mean exp int Theta^2/r is >= 0 on the ray (exact quadratic form), and the size of DG[d^2H].
(D) routes 1 and 2: sign of the Hessian of -r_yv = K_y lam, of the potential -r_yv/r, and of (2m)^(1/2) at fixed labels (tents)."""
from flow import *
from gauge import fields,tents,quant,Jt,J1
from ray import Hof,G
from qsign import L as LM
from scipy.special import spence
D={**lines(),**LM}
om=lambda x:-np.log1p(-x)+np.pi**2/6-spence(x)      # spence(x)=Li2(1-x)
print('omega mean (2):',np.mean(om((np.arange(100000)+.5)/100000)))
for nm in D:
    o=[]
    for q in (.2236,1.,2.,4.):
        x=np.linspace(0,1,401);h=D[nm](x);h=h*q/abs(np.gradient(h,x)).max()
        if dn.run(x,h)[0]: o.append('q%g not regular'%q);continue
        p,K=grad(x,h);p=p/x[1];o.append('q%g max|p|/(4 q omega) %.3f'%(q,(abs(p[2:-2])/(4*q*om(x[2:-2]))).max()))
    print('(A)',nm,' | '.join(o),flush=True)
for nm in D:
    o=[]
    for s in (.5,.9,.99):
        x=np.linspace(0,1,801);h=D[nm](x);h=h*EL.thr(x,h,1e-9)*s;K=run(x,h,h)[0,-1];t=th(x,h);gg=np.exp(cu(np.r_[0,t[1:]**2/x[1:]],x[1]));mu1=cu(gg,x[1])[-1]/gg[-1];l=cu(x*t,x[1])[-1];o.append('%.4f >= %.4f'%(K,4*l*l+np.log(mu1)))
    print('(B)',nm,' | '.join(o),flush=True)
def D2G(v,H,a):
    d=v[1];t,u=th(v,H),th(v,a);A=cu(np.r_[0,t[1:]**2/v[1:]],d);A1=cu(np.r_[0,2*t[1:]*u[1:]/v[1:]],d);A2=cu(np.r_[0,2*u[1:]**2/v[1:]],d);w=np.exp(A);m=lambda f:cu(f*w,d)[-1]/cu(w,d)[-1];return m(A2)+m(A1**2)-m(A1)**2
for nm in ('control','rand1','pair','v2'):
    for s in (.6,.95):
        N=401;v=np.linspace(0,1,N);h=D[nm](v);h=h*EL.thr(v,h,1e-9)*s;H0=Hof(v,h)[0];B=[np.cos(k*np.pi*v) for k in range(1,9)];n=8;e=1e-3*abs(h).max();T=[(Hof(v,h+e*b)[0]-Hof(v,h-e*b)[0])/2/e for b in B]
        f=lambda i,j:(2 if i==j else 1)*0+2*run(v,h,B[i]+(B[j] if i!=j else 0))[2,-1];g=lambda i,j:D2G(v,H0,T[i]+(T[j] if i!=j else 0));X=np.zeros((2,n,n))
        for k,F in enumerate((f,g)):
            for i in range(n):X[k,i,i]=F(i,i)
            for i in range(n):
                for j in range(i):X[k,i,j]=X[k,j,i]=(F(i,j)-X[k,i,i]-X[k,j,j])/2
        w,U=np.linalg.eigh(X[0]);Z=U/np.sqrt(w);E=np.linalg.eigvalsh(Z.T@X[1]@Z);print('(C)',nm,s,'relative to Hess K: D2G[dH,dH] %.3f..%.3f, so DG[d2H] %.3f..%.3f'%(E[0],E[-1],1-E[-1],1-E[0]),flush=True)
for nm,s in (('control',.3),('control',.9),('rand1',.3),('v2',.9)):
    for q in (12,24):
        M=12;N=M*q+1;v=np.linspace(0,1,N);h=D[nm](v);h=h*EL.thr(v,h,1e-9)*s;B=tents(M,q);S={}
        P=[(int(a*(N-1)),int(b*(N-1))) for a,b in ((.1,.5),(.1,1),(.3,.6),(.3,1),(.6,.8),(.6,1))]
        for i in range(M+1):
            for j in range(i+1):
                O=fields(v,h,B[i]+(B[j] if i!=j else 0));K,H,r,L,k=[[Jt(*[c[a,b] for c in O[z]]) for a,b in P] for z in range(5)];o=[]
                for t in range(len(P)):
                    F=k[t]*J1(ex,K[t].s(-1));V=F*J1(inv,r[t]);a,b=P[t];rows=[]
                    Mj=quant_M(O,v,a,b) if 0 else None
                    o.append((F.a[2],V.a[2],J1(ex,L[t]).a[2]))
                S[i,j]=np.array(o)
        out=[]
        for t in range(len(P)):
            for z in range(2):
                X=np.zeros((M+1,M+1))
                for i in range(M+1):
                    X[i,i]=2*S[i,i][t,z]
                    for j in range(i):X[i,j]=X[j,i]=S[i,j][t,z]-S[i,i][t,z]-S[j,j][t,z]
                E=np.linalg.eigvalsh(X);out.append(E[0]/abs(E).max())
        print('(D)',nm,s,'N',N,'min eig/max abs eig, points',[tuple(np.round((v[a],v[b]),2).tolist()) for a,b in P],'| Hess(-r_yv):',' '.join('%.3f'%z for z in out[::2]),'| Hess(-r_yv/r):',' '.join('%.3f'%z for z in out[1::2]),flush=True)
