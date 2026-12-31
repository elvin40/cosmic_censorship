"""Check of the reduced system: 2 I at arrival (f=h) against s dK/ds from refcode/ref.py (exact series derivative), and D_h(f) for f!=h against order_proof/two.py."""
import sys;sys.path[:0]=['../refcode','../order_proof','../review_scan']
import numpy as np,ref,red,two
R=3.
for nm in ('one','two','packet','core','lin','sq'):
    f=red.FAM[nm];s0=two.thr(np.linspace(0,R,201),f(np.linspace(0,R,201)))
    for x in (.3,.8,.95):
        out=[]
        v,vp=ref.lin(R,801);H=np.vstack([x*s0*f(v),x*s0*f(v)]);A,E,C,T,last,n=ref.go(v,vp,H);K=ref.Klog(E,vp[::2]);J=[100,200,300,400]
        for N in (201,401,801):
            v=np.linspace(0,R,N);h=x*s0*f(v);o=red.run(v,h,h,red.E0,False);q=(N-1)//4;out.append(np.array([2*o[1][q*k] for k in (1,2,3,4)])/K[1][J]-1)
        v=np.linspace(0,R,401);h=x*s0*f(v);fx=np.cos(3*v);o=red.run(v,h,fx,red.E0,False);t=two.resp(v,h,fx[None],False)
        print(nm,x,'K(3)=%.3f'%K[0][-1],'rel err 2I/kappa-1 at v=.75,1.5,2.25,3:',' | '.join(' '.join('%.1e'%q for q in a) for a in out),'| f=cos: red',round(o[1][-1],5),'two',round(t[2][0,0,-1],5),flush=True)
