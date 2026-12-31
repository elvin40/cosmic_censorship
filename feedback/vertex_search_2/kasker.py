"""Control: zero modes of Kasner in a finite-group class modulo gauge (seen through arg I and J^2/I^3), then nonlinear continuation; expected g_eps and F(eps,c) (one Killing field, rank 3)."""
from pins import *
from inv import IJ
def obs(S,u,Y):
    U=S.U(u,S.B.jets(Y)); V=np.zeros((len(U),100)); 
    for p in range(10): V[:,10*p:10*p+10]=U[:,15*p:15*p+10]
    I,J,_=IJ(V); return np.concatenate([np.angle(I),(J*J/I**3).real,(J*J/I**3).imag])
if __name__=='__main__':
  for g,n in (('D2',8),('C2',6),('D2h',8)):
    S=Solver(Cub(n,g)); T=Solver(Cub(n+2,g)); u=S.fit(diagcone(np.array([1/3,1/3,4/3]),[3.4,3.4,1.7])); u,H=S.newton(u,it=20); A,b=S.system(u); A=A*S.sc; w,V=np.linalg.eigh(A.T@A); s=np.sqrt(np.abs(w)); k=(s<1e-4*s[-1]).sum(); print(g,'Kasner m %.1e'%H[-1],'null dim',k,'of',S.N,'singular values around the cut',['%.1e'%x for x in s[k-3:k+3]/s[-1]],flush=True)
    rng=np.random.default_rng(1); Y=rng.normal(size=(8,3)); Y*=(.45/np.linalg.norm(Y,axis=1))[:,None]; h=1e-4
    O=np.array([(obs(S,u+h*S.sc*V[:,i],Y)-obs(S,u-h*S.sc*V[:,i],Y))/(2*h) for i in range(k)]).T; U_,q,W=np.linalg.svd(O,full_matrices=False); print('  invariant changes of zero modes:',['%.1e'%x for x in q[:6]],flush=True); m=int((q>1e-3*q[0]).sum())
    for t in range(6):
        d=V[:,:k]@(W[:m].T@rng.normal(size=m)); a=[1.,3.,8.][t%3]/np.linalg.norm(d); v=u+a*S.sc*d
        for _ in range(12):
            if S.ok(v) and S.merit(v)<3: break
            a*=.7; v=u+a*S.sc*d
        v,H=S.newton(v,it=60,stall=12); v,H=T.newton(lift(S,T,v),it=30,stall=12); print('  a %.2f m %.1e fine %.1e X %.4f'%(a,H[-1],T.fine(v),center(T,v)[0]/16),'rank',['%.1e'%x for x in rank(T,v)],flush=True)
