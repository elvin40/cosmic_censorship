"""Riccati numbers s, a1, tau, sigma, beta; identity check L h-F(h)=S; instantaneous form."""
from ac import *
CS=np.arange(.1,.96,.05)
def show(name,o,h,deg):
    for wn,w in WS.items():
        d=numbers(o,h,w,deg); g=d['s']-d['beta']; r=max(inst(d,CS)); ok=[round(float(q[1]),2) for q in inst(d,CS) if q[0]>0]
        print('%-14s %-8s cosq %.3f s %+.3f a1 %+.3f tau %.3f sig %.3f beta %+.3f | (s-beta)-2sqrt %+.3f | margin %+.3f c %.2f s %.2f'%(name,wn,d['cos'],d['s'],d['a1'],d['tau'],d['sig'],d['beta'],g-2*np.sqrt(d['tau']*d['sig']),*r),ok[:1]+ok[-1:],flush=True)
if __name__=='__main__':
    for i,k2 in enumerate(KS[:5]):
        for M,deg in ((48,16),(64,28)):
            o,h,L,r=css(k2,M); T,Mm,S,f=ops(o,h); F=T@h; Lc=np.array([(lambda b,g,gb:((gb/gb[-1]-o.x)*(o.D@(h+1e-30j*e))+(o.D@(gb/gb[-1]))*(o.x*b)).imag/1e-30)(*o.geo(h+1e-30j*e)) for e in np.eye(M)]).T
            print('n',i,'M',M,'lin err %.1e id err %.1e min mdot %.1e gamd range %.2f %.2f pd range %.2f %.2f'%(abs(Lc-T-Mm).max()/abs(Lc).max(),abs(Lc@h-F-S).max(),f['md'].min(),f['gamd'].min(),f['gamd'].max(),f['pd'].min(),f['pd'].max())); show('n=%d'%i,o,h,deg)
    B,St=bgrun(TAGS[0],128,Tend=7.8)
    for T in np.arange(4.0,5.72,.2):
        for M,deg in ((48,16),(64,28)): h=state(B,St,T,M)[1]; show('T=%.2f M%d'%(T,M),Ops(M),h,deg)
