"""NUMERICAL: does Q=L(L-2)X/4-(2be/q)(V+L u)+2(1-mh)B (+ a n F) obey a local equation? s^2 d/ds[Q_t-(1-s)Q'-p0 Q] is fitted, at fixed (sg,s), by the local states over many random smooth (F,X)."""
import polar as PL; from polar import *
PL.BR=('bp','np'); P0=PL.P0; n=50; S=Sys(n); s=S.s; I=np.eye(n); th=S.th; d=np.diag
def maps(sg,l,aF=0.):
    L=l*(l+1); k=l+1; g=bg(sg,s); q,mh,be,bn=g['q'],g['mh'],g['bp'],g['np']; nn=bn/be; Tk=th+k*I; Z=0*I; F=np.hstack([I,Z]); X=np.hstack([Z,I]); dF=Tk@F-d(be)@F; dX=Tk@X-d(be)@X
    B=np.linalg.solve(Tk-d(be),d(nn)@dF); y=np.linalg.solve(Tk+d(be),2*d(nn)@dF-4*d(be)@B-(1-L/2)*dX+4*d(bn)@F); u=np.linalg.solve(Tk-I-d(be),d(q/2)@y); V=np.linalg.solve(Tk-I+d(be),d(q/2)@((2+L)*B+L*(L-2)/4*X)-2*L*d(be)@u-L/4*d(q)@y)
    Q=L*(L-2)/4*X-d(2*be/q)@(V+L*u)+2*d(1-mh)@B+aF*d(nn)@F; return dict(F=F,F1=Tk@F,F2=(Tk-I)@Tk@F,X=X,X1=Tk@X,B=B,y=y,u=u,V=V,Q=Q,Q1=Tk@Q),Tk
rng=np.random.default_rng(0); h=1e-3
for l in (3,6):
    sg=1.3; m,Tk=maps(sg,l); G=S.gen(sg,l,'polar',P0); M={e:maps(sg+e*h,l)[0]['Q'] for e in (-2,-1,1,2)}; Qd=(M[-2]-8*M[-1]+8*M[1]-M[2])/(12*h)/mu; k=l+1
    c=np.vstack([rng.normal(size=(7,60)),0*rng.normal(size=(n-7,60))]); Y=np.vstack([S.V@c,S.V@np.vstack([rng.normal(size=(7,60)),np.zeros((n-7,60))])]); Phi=(Qd+m['Q']@G)@Y-d((1-s)/s)@Tk@m['Q']@Y-P0*m['Q']@Y      # value/s^k
    R=(d(s)@(Tk-I)@d(np.ones(n))@Phi+d(s)@Phi)                                            # s^2 Phi'/s^k = s(theta+k)Phi
    for names in (['F','F1','X','B','y','u','V'],['F','F1','F2','X','X1','B','y','u','V']):
        res=[]
        for i in range(6,n-4,6):
            A=np.array([(m[a]@Y)[i] for a in names]).T; x,_,_,_=np.linalg.lstsq(A,R[i],rcond=None); res.append((round(float(s[i]),2),float(np.linalg.norm(A@x-R[i])/np.linalg.norm(R[i]))))
        print('l',l,names,'relative residual:',' '.join('%.2f:%.0e'%r for r in res))
