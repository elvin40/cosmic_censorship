"""model4 with law 6 added: b(h,h')=q_h'-2(log(1+a))'. This fixes R=-omega_W(w_h,w_h'); w_h=r(cos v,-sin v), v'=R/r^2, integral of v' = pi. usage model4b.py seed count"""
import numpy as np, sys; import model4 as M4
from model4 import *
def curve(ze,cq,rr):
    a,th,J,ph=bg(ze); q=cq*np.log(1+a); w=per(2+0*ze,ph*d(ze)+ze**2-d(q)+2*d(np.log(1+a)))     # w=omega(h,h')=y J'-y'J+omega_W(w_h,w_h')
    R=-(w-ph*d(J)-ze*J)                                                                       # y(h')=-ze
    if R.min()<=0: return None
    g=R/rr**2; c=g.mean(); F=np.fft.fft(g-c); an=np.fft.ifft(np.where(k!=0,F/np.where(k!=0,1j*k,1),0)).real; v=T+an/c; return np.sqrt(c)*rr[:,None]*np.c_[np.cos(v),-np.sin(v)]
sd,cnt=int(sys.argv[1]),int(sys.argv[2]); rg=np.random.default_rng(sd); st=dict(tried=0,curve=0,built=0,all_laws=0,nogrow=0,unresolved=0,nogrow_phi_leads=0); sh=0
for _ in range(cnt):
    st['tried']+=1; A=rg.uniform(.2,1.6); ze=A*np.cos(T)+rg.normal()*.2*A*np.cos(3*T)+rg.normal()*.2*A*np.sin(3*T); L=.25*rg.normal(size=4); cq=rg.uniform(.2,1.9)+L[0]*.3*np.cos(2*T)+L[1]*.3*np.sin(2*T); rr=np.exp(L[2]*np.cos(2*T)+L[3]*np.sin(2*T))
    if cq.min()<=0 or cq.max()>=2: continue
    wh=curve(ze,cq,rr)
    if wh is None: continue
    st['curve']+=1; r=build(ze,wh,cq,.02,10**rg.uniform(-2.5,0))
    if r is None: continue
    st['built']+=1; st['all_laws']+=bool(r['ok'])
    if not r['ok'] or r['lam4']>=-.05: continue
    st['nogrow']+=1; M1=rates(r,1.)[1]; w0,M0=rates(r,0.); a,th,J,ph,zz,q=r['bg']; full=lambda y,x:np.r_[y[0],x[0]]; e1=abs(M1@full(-zz,r['hp'])+full(-zz,r['hp'])).max(); e0=abs(M0@full(ph,r['h'])+full(ph,r['h'])).max(); s=full(th-zz,r['ch']); e2=abs(M1@s/np.exp((1-r['kap'])*H)+s).max()
    l=r['b']; b1=np.einsum('ni,nij,nj->n',r['h'],l,r['hp']); e6=abs(b1-d(q)+2*d(np.log(1+a))).max()
    if max(e0,e1,e2)>1e-4: st['unresolved']+=1; continue
    lead=abs(w0[0])<1+1e-6; st['nogrow_phi_leads']+=lead
    if sh<5 and lead:
        sh+=1; f=th**2-zz**2; np.savez('model4b_ex%d_%d.npz'%(sd,sh),ze=ze,wh=wh,cq=cq,P0=r['P0'],b=r['b'])
        print('kappa %.3f A %.3f | min P0 %.3g max b %.1e b(h,h)<=%.3g | flux [%.2f,%.2f] q_h/(2log(1+a)) [%.2f,%.2f] | defects phi %.0e time %.0e shift %.0e law6 %.0e'%(r['kap'],A,r['minP0'],r['maxb'],r['bh'],f.min(),f.max(),cq.min()/2,cq.max()/2,e0,e1,e2,e6))
        for e in (0,.1,.25,.5,.75,.9,1.): print('   eps %.2f  %s'%(e,fm(rates(r,e)[0])),flush=True)
print(st)
