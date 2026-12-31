"""Finite-dimensional periodic systems with (L1)-(L4). State (y,J,w), w in R^2; omega=y1J2-y2J1+w1^T Jm w2; L from a symmetric form P_eps(t) on x=(J,w):
 y'=J+P_J, J'=J-P_J, w'=w+Jm P_w.  h alternating neutral at eps=0, h' neutral and e^b chi (rate 1-kappa) at eps=1, response q=(th+ze)y-omega(.,chi), law on C exact.
 P_1=P*+gam nu nu^T (nu=h' x chi), b=P_1-P_0<=0. usage model4.py [seed count]"""
import numpy as np, sys
from scipy.integrate import solve_ivp
N=int(__import__('os').environ.get('N4','384')); T=2*np.pi*np.arange(N)/N; H=np.pi; k=np.fft.fftfreq(N,1/N); k[N//2]=0; d=lambda f:np.fft.ifft(1j*k[:,None]*np.fft.fft(f.reshape(N,-1),axis=0),axis=0).real.reshape(f.shape)
Dm=d(np.eye(N)); Jm=np.array([[0,1.],[-1,0]]); per=lambda c,f:np.linalg.solve(Dm-np.diag(c),f); av=lambda f:f.mean(0)
def bg(ze):
    mu=per(1+ze**2,-ze**2); a=mu/(1-mu); th=per(a,ze); J=per(2+0*ze,ze); K=np.fft.fft(-ze); ph=np.fft.ifft(np.where(k!=0,K/np.where(k!=0,1j*k,1),0)).real; return a,th,J,ph
def build(ze,wh,cq,eta,dl):
    a,th,J,ph=bg(ze); kap=av(a)
    if not(0<kap<1 and a.min()>0): return None
    q=cq*np.log(1+a); om=lambda u,v:u[:,0]*v[:,1]-u[:,1]*v[:,0]; w1=d(wh); R=om(w1,wh)
    if (R-J**2-J*ze).min()<=0: return None                                         # P0(h,h)>0
    Jp=d(J); S=ze**2-a+(th-ze)*Jp; al=S/R; be=(q-(th-ze)*J)/R; wc=al[:,None]*wh+be[:,None]*w1
    h=np.c_[J,wh]; hp=np.c_[Jp,w1]; ch=np.c_[th+ze,wc]
    p1=np.c_[-d(ze)-Jp,(d(w1)-w1)@Jm]; Y=d(th-ze)+(1-a)*(th-ze); p2=np.c_[Y-(th+ze),(d(wc)-a[:,None]*wc)@Jm]; p0=np.c_[-ze-J,(w1-wh)@Jm]
    nu=np.cross(hp,ch); 
    if np.linalg.norm(nu,axis=1).min()<1e-2: return None
    B=np.stack([hp,ch,nu],2); M=np.zeros((N,3,3)); sm=abs((hp*p2).sum(1)-(ch*p1).sum(1)).max(); M[:,0,0]=(hp*p1).sum(1); M[:,0,1]=M[:,1,0]=(hp*p2).sum(1); M[:,1,1]=(ch*p2).sum(1); M[:,0,2]=M[:,2,0]=(nu*p1).sum(1); M[:,1,2]=M[:,2,1]=(nu*p2).sum(1)
    Bi=np.linalg.inv(B); Ps=np.einsum('nji,njk,nkl->nil',Bi,M,Bi); nh=(nu*h).sum(1); g=(h*p0).sum(1)-np.einsum('ni,nij,nj->n',h,Ps,h); z=[i for i in range(N) if nh[i]*nh[i-1]<=0]; gz=min(min(g[i],g[i-1]) for i in z) if z else np.inf
    ga=(g-eta)/(nh**2+dl*(nh**2).max()); P1=Ps+ga[:,None,None]*nu[:,:,None]*nu[:,None,:]; l=np.einsum('nij,nj->ni',P1,h)-p0; bh=(l*h).sum(1); lam4=2+kap-av(P1[:,0,0])
    if bh.max()>=0: return dict(kap=kap,gz=gz,bh=bh.max(),lam4=lam4,ok=False)
    Pi=(h**2).sum(1)[:,None,None]*np.eye(3)-h[:,:,None]*h[:,None,:]; b0=l[:,:,None]*l[:,None,:]/bh[:,None,None]; c=1.
    while np.linalg.eigvalsh(P1-b0+c*Pi).min()<=0 and c<1e6: c*=2
    b=b0-c*Pi; P0=P1-b
    return dict(kap=kap,gz=gz,bh=bh.max(),lam4=lam4,ok=np.linalg.eigvalsh(P0).min()>0,P0=P0,b=b,h=h,hp=hp,ch=ch,sym=sm,minP0=np.linalg.eigvalsh(P0).min(),maxb=np.linalg.eigvalsh(b)[:,-1].max(),bg=(a,th,J,ph,ze,q),c=c,nu=nu)
def interp(F):                                                                    # trigonometric interpolation
    C=np.fft.fft(F.reshape(N,-1),axis=0)/N; return lambda t:(np.exp(1j*k*t)@C).real.reshape(F.shape[1:])
def rates(r,e):
    f0,f1=interp(r['P0']),interp(r['b'])
    def rhs(t,X):
        X=X.reshape(4,4); P=(f0(t)+e*f1(t))@X[1:]; return np.vstack([X[1]+P[0],X[1]-P[0],X[2:]+Jm@P[1:]]).ravel()
    M=solve_ivp(rhs,(0,H),np.eye(4).ravel(),rtol=1e-9,atol=1e-11,method='DOP853').y[:,-1].reshape(4,4); w=np.linalg.eigvals(M); return w[np.argsort(-abs(w))],M
fm=lambda w:' '.join('%+.4f(%s)'%(np.log(abs(z))/H,('-' if z.real<0 else '+') if abs(z.imag)<1e-7*abs(z) else '%.2fpi'%(np.angle(z)/np.pi)) for z in w)
if __name__=='__main__':
    sd,cnt=(int(x) for x in (sys.argv[1:]+['0','4000'][len(sys.argv)-1:])[:2]); rg=np.random.default_rng(sd); st=dict(tried=0,built=0,zero_ok=0,all_laws=0,nogrow=0); sh=0
    for _ in range(cnt):
        st['tried']+=1; A=rg.uniform(.2,1.6); ze=A*np.cos(T)+rg.normal()*.2*A*np.cos(3*T)+rg.normal()*.2*A*np.sin(3*T); ro=rg.uniform(.3,3); u=rg.normal(size=4)*.1; wh=ro*np.c_[np.cos(T)+u[0]*np.cos(3*T)+u[1]*np.sin(3*T),-np.sin(T)+u[2]*np.cos(3*T)+u[3]*np.sin(3*T)]; cq=rg.uniform(.2,1.9)
        r=build(ze,wh,cq,.05,10**rg.uniform(-2.5,0))
        if r is None: continue
        st['built']+=1; st['zero_ok']+=r['gz']>0; st['all_laws']+=r['ok']
        if not r['ok'] or r['lam4']>=-.05: continue
        st['nogrow']+=1
        if sh<6 and r['c']<300:
            M1=rates(r,1.)[1]; M0=rates(r,0.)[1]; a,th,J,ph,zz,q=r['bg']; full=lambda y,x,i:np.r_[y[i],x[i]]; f=th**2-zz**2
            e1=abs(M1@full(-zz,r['hp'],0)+full(-zz,r['hp'],0)).max(); e0=abs(M0@full(ph,r['h'],0)+full(ph,r['h'],0)).max(); s=full(th-zz,r['ch'],0); e2=abs(M1@s/np.exp((1-r['kap'])*H)+s).max()
            if max(e0,e1,e2)>1e-4: st['unresolved']=st.get('unresolved',0)+1; continue
            sh+=1; np.savez('model4_ex%d_%d.npz'%(sd,sh),ze=ze,wh=wh,cq=cq,P0=r['P0'],b=r['b'])
            print('kappa %.3f A %.3f ro %.3f cq %.2f | min P0 %.3g max b %.1e, b(h,h)<=%.3g, sym %.0e | flux range [%.2f,%.2f], q_h range [%.2f,%.2f] | checks phi %.0e shift-time %.0e shift %.0e'%(r['kap'],A,ro,cq,r['minP0'],r['maxb'],r['bh'],r['sym'],f.min(),f.max(),q.min(),q.max(),e0,e1,e2),flush=True)
            for e in (0,.25,.5,.75,.9,1.): print('   eps %.2f  %s'%(e,fm(rates(r,e)[0])),flush=True)
            print('   fourth rate from the trace %.4f'%r['lam4'])
    print(st)
