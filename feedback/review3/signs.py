"""SS_EXTERIOR 3.1-3.3, own derivation. Start: Christodoulou 1994 (0.27a,b), beta=q rho, theta=H, ds=rho dL. Then sign pattern on the exceptional exterior."""
import sympy as S
k,r,H,P,z=S.symbols('k rho H P z',positive=True); q=1-k**2; be=k/(1+k); kap=k**2/q
rL=S.expand(r/q*(q-((H+k)**2+q)*q*r)); HL=S.expand(r*(k/(q*r)*(k*H-1)+((H+k)**2-1-k**2)*H))
d=lambda F:S.diff(F,r)*rL+S.diff(F,H)*HL+S.diff(F,P)*2*r*P+S.diff(F,z)*z
B=2*r*P/z; D=B*(H-1); C=be*B+d(B)
print('identities (all 0):',S.simplify(d(D)-kap*D+C),S.simplify(d(C)/z+(k*B*C+k*C*D+(1+k)*(1+kap)*B*D+((be+1)/2+kap)*D**2)/P))
from mpmath import mp,mpf,sqrt,exp
def orbit(kap,dps=80,order=None):
    mp.dps=dps; kap=mpf(kap); K=kap/(1+kap); k=sqrt(K); q=1-K; be=k/(1+k); n=int(kap); N=order or n+4
    lam=(k/q-sqrt(K/q**2+4/q))/2; r0=1/(2*(1+k)); e=mpf(10)**(-dps//3)      # stable direction at S- : from the (rho,H) linear part [[-1,-r0],[2k,..]]
    y=[r0-e*r0/(1+lam),1+e,mpf(0)]                                              # rho,H,log r
    f=lambda y:[y[0]*(1-y[0]*(1+2*k*y[1]+y[1]**2)),(k/q)*(k*y[1]-1)+y[0]*y[1]*(y[1]**2+2*k*y[1]-1),y[0]]
    def tay(y,h,M=40):
        a=[[v] for v in y]; cv=lambda u,v,m:mp.fsum(u[i]*v[m-i] for i in range(m+1))
        HH=[];Nn=[];rN=[];G=[]
        for m in range(M):
            R,X,_=a; HH.append(cv(X,X,m)); Nn.append((1 if m==0 else 0)+2*k*X[m]+HH[m]); rN.append(cv(R,Nn,m)); G.append(HH[m]+2*k*X[m]-(1 if m==0 else 0))
            XG=[cv(X,G,j) for j in range(m+1)]
            a[0].append((R[m]-cv(R,rN,m))/(m+1)); a[1].append(((k/q)*(k*X[m]-(1 if m==0 else 0))+cv(R,XG,m))/(m+1)); a[2].append(R[m]/(m+1))
        return [mp.polyval(u[::-1],h) for u in a]
    L=mpf(0); O=[(L,y)]; h=-mpf(1)/12
    while y[0]>mpf(10)**-7: y=tay(y,h); L+=h; O.append((L,y))
    # z scaled with rho ~ z at the cone; P=exp(2(log r - log r_C)), log r - log r_C ~ rho
    s0=y[2]-y[0]; L0=L-mp.log(y[0]); bad=0; mn=mpf(1)
    for L,y in O[::9]:
        z=exp(L-L0); P=[exp(2*(y[2]-s0))]; b=[2*y[0]*P[0]/z]; D=[b[0]*(y[1]-1)]; c=[b[0]*(be+y[0]*(1-2*k*y[1]-y[1]**2))]; V=[1/P[0]]; cv=lambda u,v,m:mp.fsum(u[i]*v[m-i] for i in range(m+1))
        for m in range(N):
            W=[k*cv(b,c,j)+k*cv(c,D,j)+(1+k)*(1+kap)*cv(b,D,j)+((be+1)/2+kap)*cv(D,D,j) for j in range(m+1)]
            P.append(b[m]/(m+1)); c1=-cv(V,W,m)/(m+1); V1=-mp.fsum(cv(V,V,j)*b[m-j] for j in range(m+1))/(m+1)
            b.append((c[m]-be*b[m]-m*b[m])/((m+1)*z)); D.append((kap*D[m]-c[m]-m*D[m])/((m+1)*z)); c.append(c1); V.append(V1)
        for u in (b,D,c,V):
            for i in range(N+1): t=(-1)**i*u[i]*z**i/u[0]; bad+=(t<=0); mn=min(mn,t)
        last=(z,D[n+1]*mp.factorial(n+1))
    return n,N,len(O[::9]),bad,mn,last
for kap in ('0.7','2','3.6'):
    n,N,p,bad,mn,(z,Dn)=orbit(kap); print('kappa',kap,'n',n,'orders 0..%d'%N,'points',p,'wrong signs',bad,'smallest scaled value',mp.nstr(mn,3),'| D^(n+1) at z=%s: %s, times z^(n+1-kappa): %s'%(mp.nstr(z,2),mp.nstr(Dn,4),mp.nstr(Dn*z**(n+1-mpf(kap)),5)),flush=True)
