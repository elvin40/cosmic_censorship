"""Independent test of the polar matrices of pver.py with a RANDOM certificate: dE/dt from the collocation generator of polar.py (which reproduces the known rates) against the integral of the matrices. Also measures the speed."""
import time; from pver import *
import polar as PL
from numpy.polynomial.legendre import leggauss
PL.BR=('bp','np'); l=3; L=12; rng=np.random.default_rng(1); nh,dw=1,3; nc=48; w=np.empty(21,object)
for i,p in enumerate(PAR): w[i]=rng.normal(size=(dw+1,2*nh+1 if p else 2*nh))
t=tie(L); np.savez('/tmp/rnd.npz',w=w,xi=rng.normal(size=(nc,t['Nu'].shape[1])),k=rng.normal(size=(nc,11,55)),L=L,p0=PL.P0,nh=nh,dw=dw); z=PC('/tmp/rnd.npz')
t0=time.time(); M,K=pmat(z,getb(.5),.5,.003,False); print('one s cell, %d sg boxes: %.1f s'%(nc,time.time()-t0)); z.setbox(np.array([7]),1,np.array([0.])); sg=float(z.sgc[0])
S=PL.Sys(56); G=S.gen(sg,l,'polar',PL.P0); a,b=rng.normal(size=4),rng.normal(size=4); s=S.s; Y=np.r_[np.polynomial.polynomial.polyval(s,a),np.polynomial.polynomial.polyval(s,b)]; Yt=G@Y; Vi=np.linalg.inv(S.V); k=l+1
def jets(Y,x):
    out=[]
    for h in (Y[:56],Y[56:]):
        c=PL.Ch.chebmul(Vi@h,PL.Ch.chebpow([.5,.5],k)); out.append([PL.Ch.chebval(2*x-1,PL.Ch.chebder(c,j)*2**j if j else c) for j in range(4)])
    return out
y,ww=leggauss(40); x=(1+y)/2; ww=ww/2; J0,J1=jets(Y,x),jets(Yt,x); mu=float(MU.mid()); W=lambda i,dt:np.array([z.W(i,arb(float(q)),arb(1e-9),0,dt).c[0,0,0] for q in x]); tot=0
j0=[J0[0][1],J0[0][2],J0[0][3],J0[1][1],J0[1][2],J0[1][3]]; j1=[J1[0][1],J1[0][2],J1[0][3],J1[1][1],J1[1][2],J1[1][3]]
for i,(p,q) in enumerate(JU): tot+=np.sum(ww*(W(i,0)*(j0[p]*j1[q]+j1[p]*j0[q])+W(i,1)/mu*j0[p]*j0[q]))
# states at the nodes from polar.py formulas
g=PL.bg(sg,s); q_,be,bn=g['q'],g['bp'],g['np']; n_=bn/be; I=np.eye(56); th=S.th; Tk=th+k*I; d=np.diag; F,X=Y[:56],Y[56:]; dF=Tk@F-be*F; dX=Tk@X-be*X; B=np.linalg.solve(Tk-d(be),n_*dF); yy=np.linalg.solve(Tk+d(be),2*n_*dF-4*be*B-(1-L/2)*dX+4*be*n_*F); u=np.linalg.solve(Tk-I-d(be),q_*yy/2); V=np.linalg.solve(Tk-I+d(be),q_/2*((2+L)*B+L*(L-2)/4*X)-2*L*be*u-L/4*q_*yy)
at=lambda h,x:PL.Ch.chebval(2*x-1,Vi@h)*x**k
def Z(x): f=jets(Y,x); return np.array([f[0][0]/x**3,f[0][1]/x**2,f[0][2]/x,f[1][0]/x**3,f[1][1]/x**2,f[1][2]/x,at(B,x)/x**3,at(yy,x)/x**3,at(u,x)/x**3,at(V,x)/x**3,f[0][3],f[1][3]])
val=0.
for xx,w_ in zip(x,ww):
    M,_=pmat(z,base(arb(float(xx)),(0,1,3)),float(xx),1e-9,False); v=Z(xx); val+=w_/xx*sum(M[i][j].c[0,0,0]*v[i]*v[j] for i in range(12) for j in range(i,12) if M[i][j] is not None)
_,K=pmat(z,getb(1.),1.,1e-9,False); v=Z(1.); val-=sum(t_.c[0,0,0]*v[i]*v[j] for t_,(i,j) in zip(K,IU)); print('direct %.9e matrices %.9e relative difference %.1e'%(tot,val,abs(tot/val-1)))
