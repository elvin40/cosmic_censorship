"""smooth exterior up to the future light cone of O. Lines with dX/dt=X-(1+eta)*B move inward with (1+eta) times the light speed: spacelike lines, eta=0 is C, eta->infinity is the future cone.
On a line: B-X+X_t=-eta*B, so no division by zero occurs. X_eta is the periodic solution of X_eta'=X_eta(1-(1+eta)B_x)-B, solved at each step. Start: analytic series at C. args: files"""
from twom import *
from load import ser
from scipy.integrate import DOP853
def ext(s,u,eta0=.01,etam=1e8,order=14,rtol=1e-10,rough=0.):
    A,N,F,H=s.split(u); c=[ [z[:,0] for z in q] for q in s.cone(F[:,None],H,order)[:4]]; Ev,PE,DE=s.Ev,s.PE,s.DE; X=1+eta0*np.ones(s.nt)
    for _ in range(30):                                   # periodic line eta0: Newton
        y=1-X; B=ser(c[3],y); Bx=(ser(c[2],y)-B)/X; r=DE@X/H-X+(1+eta0)*B; d=-Ev@np.linalg.solve(PE@(DE/H-np.diag(1-(1+eta0)*Bx))@Ev,PE@r); X=X+d
    assert abs(d).max()<1e-10; Y=np.array([ser(q,1-X) for q in c]+[np.log(X)]); Y[0]+=rough*s.Od[:,0]*(X-1)**1.; n=s.nt
    def f(l,y):
        e=np.exp(l); h,ph,G,B,lX=y.reshape(5,n); w=B*np.exp(-lX); m=(G-B)*np.exp(-lX); th=h-ph   # q=X_eta/X
        q=Ev@np.linalg.solve(PE@(DE/H+np.diag((1+e)*(m-w)))@Ev,PE@(-w)); hs=-q*((s.D@h)/H-m*th)/(e*w); return e*np.r_[s.Pr@hs,q*th,q*G*th*th,q*(G-B),q]
    r=DOP853(f,np.log(eta0),Y.ravel(),np.log(etam),rtol=rtol,atol=rtol,max_step=.5); L=[]
    while r.status=='running':
        r.step(); y=r.y.reshape(5,n); mu=1-y[3]/y[2]
        if r.status=='failed' or not np.isfinite(mu).all() or mu.max()>.999: return 'stopped, max mu %.4f'%mu.max(),L
        L.append((np.exp(r.t),y.copy()))
    return 'naked: future cone reached',L
if __name__=='__main__':
    for f in sys.argv[1:]:
        s,u=loadm(f)
        for kw in (dict(rtol=1e-9),dict(eta0=.005,order=10,rtol=1e-9)):
            w,L=ext(s,u,**kw); e,y=L[-1]; c=abs(s.PO@y[0]); K=s.K; mus=np.array([(1-q[3]/q[2]).max() for _,q in L]); a=y[2]/y[3]-1; xb=np.array([np.exp(q[4]).mean() for _,q in L]); wv=y[3]*np.exp(-y[4]); wt=(1+e)*wv; am=(a*wt*s.W).mean()/(wt*s.W).mean()
            print(f,kw,w,'steps',len(L),'eta %.1e'%e,'sup mu outside %.6f'%mus.max(),'mean a over -log r at end %.6e max %.3e'%(am,a.max()),'mean x at end %.2e'%xb[-1],'harmonic tail %.1e'%(c[[K-1,2*K-1]].max()/c.max()),'sup mu near mean x=1.2,2,3,5,8,12:',np.interp(np.log([1.2,2,3,5,8,12]),np.log(xb),mus).round(4),flush=True)
