"""General lines h+eps*chi on the data P, Q of LOCALV.md, at arrival, all rays. Phi(r) = field on the ingoing ray as a function of the area radius, Gm(Phi)=log mean e^A, A=int (r Phi_r)^2 dr/r, K=Gm(Phi).
(G2)  DGm(Phi)[Phi''] >= 0, i.e. K'' >= D^2Gm(Phi)[Phi',Phi'] (infinitesimal form of (s-b)K'(s) >= DGm(Phi_s)[Phi_s-Phi_b] on the line).
(Gb)  the same with base point b = 1/abs(db) (data without pulse) and s=0 (the data P, Q): chord form.
(G1)  added independent field chi: response of K >= <int zeta_chi^2 dr/r> (direct flux term).
Finite differences in eps and tau, evolution with Heun, fields recorded on chosen rays."""
import sys;sys.path.insert(1,'../localv');from lab import *
from gauss import pieces
from scipy.interpolate import CubicSpline as CS
from cexpar import P,Q
@nb.njit(**O)
def rec(v,h0,x0,tau,js):
    """background field h plus independent field sqrt(tau)*x. returns K on all rays at arrival, r and phi,phi_x at (cone i, ray js)"""
    N=len(v);h=h0.copy();x=x0.copy();K=np.zeros(N);M=len(js);R=np.zeros((N,M,3));Ka=np.zeros(N);D=np.zeros((2,3,N))
    for i in range(N):
        for st in range(2):
            ii=i+st
            if ii>=N: break
            if st==0: H=h;X=x;KK=K
            else:
                d=v[i+1]-v[i];H=h+d*D[0,1];X=x+d*D[0,2];KK=K+d*D[0,0]
            C=np.exp(-KK[ii]);lp=C;r=0.;p=0.;px=0.;L=0.;q0=0.;Qi=0.;w0=0.;D[st,:,ii]=0.;m=0
            while m<M and js[m]<ii: m+=1
            if st==0 and m<M and js[m]==ii: R[i,m,1]=H[ii];R[i,m,2]=X[ii];m+=1
            for j in range(ii+1,N):
                l=np.exp(-KK[j]);dr=(v[j]-v[j-1])*(l+lp)/2;r+=dr;p+=dr*(H[j]+H[j-1])/2;px+=dr*(X[j]+X[j-1])/2;t=H[j]-p/r;tx=X[j]-px/r;t2=t*t+tau*tx*tx;q=t2/r;L+=dr*(q+q0)/2;w=t2*np.exp(L);Qi+=(1/3 if j==ii+1 else .5)*dr*(w+w0);k=C*Qi/r**2
                D[st,0,j]=k;D[st,1,j]=k*t;D[st,2,j]=k*tx;lp=l;q0=q;w0=w
                if st==0 and m<M and js[m]==j: R[i,m,0]=r;R[i,m,1]=p/r;R[i,m,2]=px/r;m+=1
        if i<N-1:
            d=v[i+1]-v[i]
            for j in range(i+1,N): K[j]+=d*(D[0,0,j]+D[1,0,j])/2;h[j]+=d*(D[0,1,j]+D[1,1,j])/2;x[j]+=d*(D[0,2,j]+D[1,2,j])/2
            Ka[i+1]=K[i+1]
    return Ka,R
def ray(R,j,m):
    r=R[:j+1,m,0][::-1];return r,R[:j+1,m,1][::-1],R[:j+1,m,2][::-1]
def geom(r):  # variable x=log(r+r1), smooth at the center
    return np.log(r+r[1])
if __name__=='__main__':
    for nm,p in (('P',P),('Q',Q)) if len(sys.argv)<2 else (('Q',Q),):
        for N in (801,1601):
            v=grid(N,p['eps'],((p['c'],.003),(p['A'],p['A'])),1e-3,f=.5);_,_,ha,hb=pieces(v,p);h=p['x']*ha+p['B']*hb;c=p['x']*ha+p['db']*p['B']*hb;n=len(v);js=np.unique(np.linspace(n//6,n-1,24).astype(int));e=.02/abs(p['db'])
            Y={q:rec(v,h+q*e*c,c,0.,js) for q in (-2,-1,0,1,2)};b=1./abs(p['db']) ;Z=rec(v,h+b*c,c,0.,js);tt=min(2e-4,.2/p['db']**2);W=[rec(v,h,c,q*tt,js)[0] for q in (-1,1)];o=[]
            for m,j in enumerate(js):
                r,ph,px=ray(Y[0][1],j,m);X=geom(r)
                def at(S): rr,f,_=ray(S,j,m);u,i=np.unique(np.log(rr+r[1]),return_index=True);return CS(u,f[i])(X)
                f={q:at(Y[q][1]) for q in Y};K={q:Y[q][0][j] for q in Y}
                def slope(g):   # zeta=r g_r at midpoints
                    return np.diff(g)*(r[1:]+r[:-1])/2/np.diff(r)
                z=slope(ph);dA=2*np.diff(r)/(r[1:]+r[:-1]);A=np.r_[0,np.cumsum(z*z*dA)];E=np.exp(A);mean=lambda u:np.sum(np.diff(r)*(u[1:]*E[1:]+u[:-1]*E[:-1]))/np.sum(np.diff(r)*(E[1:]+E[:-1]))
                DG=lambda g:mean(np.r_[0,np.cumsum(2*z*slope(g)*dA)])
                K2=(K[1]+K[-1]-2*K[0])/e**2;K2b=(K[2]+K[-2]-2*K[0])/(2*e)**2;g2=DG((f[1]+f[-1]-2*f[0])/e**2);g2b=DG((f[2]+f[-2]-2*f[0])/(2*e)**2);K1=(K[1]-K[-1])/(2*e)
                fb=at(Z[1]);gb=-b*K1-DG(ph-fb);resp=(W[1][j]-W[0][j])/(2*tt);dirr=mean(np.r_[0,np.cumsum(slope(px)**2*dA)])
                Gm=np.log(np.sum(np.diff(r)*(E[1:]+E[:-1])/2)/r[-1]);o.append((v[j],K[0],Gm-K[0],K1,K2,g2,g2b,-b*K1,gb,resp,dirr))
            o=np.array(o)
            print(nm,N,'rays',n,'max |Gm-K| %.1e'%abs(o[:,2]).max())
            print('   v',['%.2g'%t for t in o[:,0]]);print('   K',o[:,1].round(4).tolist())
            print("   K''",['%.3g'%t for t in o[:,4]]);print("   (G2) DGm[Phi''], step e",['%.3g'%t for t in o[:,5]]);print("   (G2) step 2e",['%.3g'%t for t in o[:,6]])
            print("   (Gb) (s-b)K'",['%.3g'%t for t in o[:,7]]);print("   (Gb) (s-b)K'-DGm[Phi_s-Phi_b]",['%.3g'%t for t in o[:,8]])
            print("   (G1) response",['%.4g'%t for t in o[:,9]]);print("   (G1) response-direct",['%.3g'%t for t in o[:,9]-o[:,10]],flush=True)
