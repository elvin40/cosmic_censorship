"""Rotating wave (complex field): energy form in the co-rotating frame, F_eps, and the explicit test F_1(H)=|y|^2-Var_G(2 log g). usage rotF.py NX"""
import sys,os; os.environ.setdefault('H0','1.25'); src=open('../pump/rot.py').read(); src=src[:src.index("E=lambda A")]; __file__=os.path.abspath('../pump/rot.py'); exec(compile(src,'rot','exec'))
from scipy.linalg import eigh
qx,w=np.polynomial.legendre.leggauss(90); qx=(1+qx)/2; w=w/2; V=o.ev(qx); VA,VT=V@o.Am,V@Th; K2=lambda M:np.kron(np.eye(2),M); y=o.Am[-1]; Y=K2(np.outer(y,y)); W=w*(V@G); W/=W.sum()
Gm=o.J@np.hstack([(2*b[0])[:,None]*Th,(2*b[1])[:,None]*Th]) ; C=V@Gm; C=C-W@C; Vr=C.T@(W[:,None]*C)
S=K2(2*VT.T@((w*(V@(B-x)))[:,None]*VT)+2*VA.T@((w*qx)[:,None]*VA)); X=VA.T@((w*qx)[:,None]*VT); r=np.zeros((2*nx,2*nx)); r[:nx,nx:]=X; r[nx:,:nx]=-X   # p.r.p = x psibar.(R tau) up to sign
z=R.ravel(); base=S-Vr
for sgn in (1,-1):
    F_=lambda e:S-e*Vr+om*sgn*(r+r.T); A=L-om*Ro; Om=K2(X-X.T); y2=np.hstack([np.kron(np.eye(2),y[None])]).reshape(2,-1); K=-(Om@A); K=(K+K.T)/2; T=K-(y2.T@(y2@A)+(y2@A).T@y2)/2+Y; Pz=np.kron(np.eye(2),np.array([x**j for j in range(7)]).T); print('  sign %d: defect of F=omega(A p,p)-y.y\'+|y|^2: %.1e'%(sgn,abs(Pz.T@(T-F_(1))@Pz).max()))
    if abs(Pz.T@(T-F_(1))@Pz).max()<1e-3: Fz=F_
P_=np.kron(np.eye(2),np.polynomial.legendre.legvander(2*x-1,14)); g=P_.T@(K2(VT.T@(w[:,None]*VT))+Y)@P_
print('  max |theta|^2 formula check |y_C| %.6f sqrt(kappa)/omega %.6f'%(np.linalg.norm(y2@z),np.sqrt(a)/om),'Var_G(2log g) %.6f  F_1(H) %.6f = |y|^2-Var %.6f'%(z@Vr@z,z@Fz(1)@z,np.linalg.norm(y2@z)**2-z@Vr@z))
for e in (0,.05,.1,.15,.2,.25,.5,1): ev=np.linalg.eigvals(L0+e*Bk-om*Ro); ev=ev[(abs(ev.imag)<8)]; q=eigh(P_.T@Fz(e)@P_,g)[0]; print('  eps %.2f leading rate %.4f, negative directions %d lowest %.4f, F(H) %.4f'%(e,ev.real.max(),(q<0).sum(),q[0],z@Fz(e)@z))
print('  min B-x %.4f'%(B-x)[x<.98].min())
