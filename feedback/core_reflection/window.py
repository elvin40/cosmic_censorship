"""Test of the window near C: point masses N=delta_y at phase d. Largest y with q>0 after the front on C, against log(1/y)=T/L^2, T=time on C from the phase to the front (min a_C). Also multiplier M(d_V) applied to e^{3TJ} delta."""
from label import *
L=2+3**.5
for key in ('2','3','4','5'):
    c=CN(key); s=c.s
    for d in (.5,.9,1.5,2.2):
        i=c.ph(d); c.setN(i); f=int(s.a[:-1].argmin()); T=((f-i)%s.m)*s.H/s.m; Q=c.map(i); po=np.linalg.pinv(np.vstack([c.Nop[c.ix],s.mean]),rcond=1e-10)[:,:-1]; ys=np.exp(-np.linspace(.02,min(3.,-np.log(3*c.rc[i])),60)); q=[]
        for y in ys: q.append(s.mean@c.Nop@(Q@(po@np.exp(-.5*(np.log(c.X/y)/.06)**2))))
        q=np.array(q); j=np.where(q>0)[0]; j=j[j>=2]; l=-np.log(ys)
        # limit: Y(l)=sum (3T)^n l^(n-1)/(n!(n-1)!) for mass at depth l0; condition at C: (M Y)(l0)>=0 with M=-1+2(b+a)... kernel in V=2 log x
        from scipy.special import iv
        lg=np.linspace(1e-4,3,3001); Yl=np.sqrt(3*T/lg)*iv(1,2*np.sqrt(3*T*lg)); al,be=np.sqrt(3)/2,np.sqrt(3)/2*L; h=lg[1]-lg[0]; ker=2*3.4641016*(be*np.exp(-2*be*lg)-al*np.exp(-2*al*lg))
        cv=np.array([np.trapezoid(ker[:k+1][::-1]*Yl[:k+1],lg[:k+1]) for k in range(1,len(lg))]); atom=ker[1:]                # contribution of Y jump (unit mass at l0): Y=1+...
        My=-(Yl[1:]*1.)+0; Yt=1+np.concatenate([[0],np.cumsum(.5*(Yl[1:]+Yl[:-1])*h)]); MY=-Yt[1:]+np.array([np.trapezoid(ker[:k+1][::-1]*Yt[:k+1],lg[:k+1]) for k in range(1,len(lg))]); k=np.where(MY>0)[0]
        print('sol %s d %.1f T %.2f | q>0 for log(1/y) > %s | T/L^2 %.3f | exact front formula: log(1/y) > %s'%(key,d,T,'%.3f'%l[j[0]] if len(j) else 'none',T/L**2,'%.3f'%lg[k[0]] if len(k) else 'none'),flush=True)
