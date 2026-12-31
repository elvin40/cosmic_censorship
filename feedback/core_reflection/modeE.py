"""Condition E>=0 (exact front, data on a cone before the front) for the leading mode: Y=x m, V=2 log x, E=-Y+2 sqrt3 int_{V_c}^V (be e^{-be s}-al e^{-al s}) Y(V-s) ds from the last zero of m; also range of N/m for x>=.2."""
from label import *
al=np.sqrt(3)/2; be=al*(2+np.sqrt(3))
for key in ('2','3','4','5'):
    c=CN(key); s=c.s; f=int(s.a[:-1].argmin())
    for dt in (1.6,1.2,.8):
        i=(f-int(round(dt/s.H*s.m)))%s.m; c.setN(i); w,V=np.linalg.eig(c.map(i)); r=V[:,w.real.argmax()].real; N=c.Nop@r; m=c.J@N; sg=np.sign(s.mean@N); x=np.geomspace(.5*c.rc[i],1,1500); ev=s.o.ev(x); m_=sg*ev@m; N_=sg*ev@N; z=np.where(m_<=0)[0]; k0=z[-1]+1 if len(z) else 0; l=2*np.log(x[k0:]); Y=(x*m_)[k0:]
        E=np.array([-Y[k]+3.4641016*np.trapezoid((be*np.exp(-be*(l[k]-l[:k+1]))-al*np.exp(-al*(l[k]-l[:k+1])))*Y[:k+1],l[:k+1]) for k in range(1,len(l))]); o=x[k0+1:]>=.2; neg=x[k0+1:][E<0]
        print('sol %s time before front %.1f rc %.3f 1-a_C %.3f | x>=.2: N/m %.2f..%.2f (window sqrt3=1.73 to 6.46) | E/Y min %.3f at C %.3f | E<0 for x in %s'%(key,dt,c.rc[i],1-s.a[i],(N_/m_)[x>=.2].min(),(N_/m_)[x>=.2].max(),(E/Y[1:])[o].min(),E[-1]/Y[-1],'none' if not len(neg) else '%.3f..%.3f'%(neg[0],neg[-1])),flush=True)
