"""Exterior of drift-free smooth cone data: N shear-free (round), outgoing shear chihat_thth = lam sin^2 th P(y),
on the outgoing cones that start from the section T=const with metric e^{2f}(round), f=f(y). Evolution in x=log r."""
import numpy as np, sys, json
from numpy.polynomial import legendre as Le
from scipy.integrate import solve_ivp
import eqs
def grid(n):
    y,_=Le.leggauss(n); V=Le.legvander(y,n-1); dV=np.array([Le.legval(y,Le.legder(np.eye(n)[k])) if k else 0*y for k in range(n)]).T
    Vi=np.linalg.inv(V); D=dV@Vi
    k=np.arange(n); s=np.exp(-36*(k/(n-1))**16)          # mild spectral filter
    return y,D,V@np.diag(s)@Vi
def data(y,D,lam,P,f,fy,fyy):
    u=1-y*y; e=np.exp(-2*f)
    K=e*(1-(u*fyy-2*y*fy))
    b=f; Q=0*y; Qr=e*(lam*P(y)-(fyy-fy**2)); br=(K-u*Qr)/2
    return K,b,br,Q,Qr
def run(lam,P=lambda y:1+0*y,c=(0,),n=24,r1=1e4,rtol=1e-9,r0=1e-6,stop=2e-3):
    """f = sum c_k y^(2k+2). Returns first r at which theta<0 for each y, min theta history, constraint residual."""
    y,D,Fi=grid(n); u=1-y*y
    f=sum(ck*y**(2*k+2) for k,ck in enumerate(c))+0*y
    fy=sum(ck*(2*k+2)*y**(2*k+1) for k,ck in enumerate(c))+0*y
    fyy=sum(ck*(2*k+2)*(2*k+1)*y**(2*k) for k,ck in enumerate(c))+0*y
    K,b,br,Q,Qr=data(y,D,lam,P,f,fy,fyy)
    U0=np.concatenate([b+r0*br,Q+r0*Qr,0*y,2*r0+0*y,br,Qr,0*y,2+0*y])
    def parts(U):
        b,Q,B,V,br,Qr,Br,Vr=U.reshape(8,n)
        a=[]
        for g,gr in((b,br),(Q,Qr),(B,Br),(V,Vr)):
            gy=D@g; a+=[g,gr,gy,D@gr,D@gy]
        return a
    def acc(U):
        a=parts(U); q=eqs.Qrr(y,*a); q=Fi@q; bb=eqs.brr(y,q,*a); B2=eqs.Brr(y,bb,q,*a); V2=eqs.Vrr(y,bb,q,B2,0*y,*a)
        return a,q,bb,B2,V2
    def rhs(x,U):
        r=np.exp(x); a,q,bb,B2,V2=acc(U)
        return r*np.concatenate([U[4*n:],Fi@bb,q,Fi@B2,Fi@V2])
    def th(U): u_=U.reshape(8,n); return 2*(2*u_[4]+u*u_[5])
    def lndet(U): u_=U.reshape(8,n); return 2*u_[0]+u*u_[1]
    def ev(x,U): return np.min(lndet(U)-lndet(U0))-np.log(stop)
    ev.terminal=True
    def ev2(x,U): return np.max(th(U))
    ev2.terminal=True; ev2.direction=-1
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        s=solve_ivp(rhs,(np.log(r0),np.log(r1)),U0,method='DOP853',rtol=rtol,atol=1e-11,events=[ev,ev2],max_step=.1)
    U=s.y[:,-1]; a,q,bb,B2,V2=acc(U); tr=eqs.trace(y,bb,q,B2,0*y,*a)
    TH=np.array([th(s.y[:,i]) for i in range(s.y.shape[1])]); r=np.exp(s.t)
    # residual of the unused trace equation at the middle of the run
    i=np.argmin(abs(s.t-(np.log(1e-2) if r[-1]>1e-2 else s.t[-1]-1))); a,q,bb,B2,V2=acc(s.y[:,i])
    big=max(1,np.max(abs(TH[i]))); res=np.max(abs(eqs.trace(y,bb,q,B2,0*y,*a)))/big
    w='trapped' if len(s.t_events[1]) else ('focus' if len(s.t_events[0]) else ('end' if s.status==0 else 'fail'))
    return dict(kind=w,rend=float(r[-1]),r=r,TH=TH,y=y,res=float(res),resend=float(np.max(abs(tr))),U=U,rneg=[float(r[np.argmax(TH[:,j]<0)]) if (TH[:,j]<0).any() else None for j in range(n)])
if __name__=='__main__':
    # controls: flat space on a deformed section
    for c in((0,),(.2,),(-.3,.1)):
        for n in(16,24):
            o=run(0,c=c,n=n,r1=10); u=o['U'].reshape(8,n)
            print('flat c',c,n,o['kind'],o['rend'],'trace res',o['res'],o['resend'],'V/2r',np.ptp(u[3])/o['rend'],u[3].mean()/2/o['rend'])
    for lam in(.1,.3,.5,.8,1,1.2,1.5,2,3,5,-.1,-.3,-.5,-1,-1.5,-2,-3,-5):
        for n in(20,28):
            o=run(lam,n=n); t=o['TH'][-1]
            print('lam',lam,n,o['kind'],'r_end %.5g'%o['rend'],'theta*r/4 at end: pole %.4f eq %.4f'%(t[-1]*o['rend']/4,t[n//2]*o['rend']/4),'res %.1e %.1e'%(o['res'],o['resend']),flush=True)
