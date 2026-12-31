"""Second code (review_four/s4.py, other unknowns) and a check without derivatives in the amplitude (three runs of ref.py)."""
import sys;sys.path.insert(0,'<repo>/feedback/review_four')
import s4
from cex import *
for nm,p in (('P',P),('Q',Q)):
    for N in (601,1201):
        v,vp=grid2(N,p['eps']);_,_,ha,hb=pieces(v,p);h=p['x']*ha+p['B']*hb;d=p['x']*ha+p['db']*p['B']*hb
        KK,SS,_,c=s4.run(v,vp,s4.ser(h,d,0*h));y=v[::2]
        for q in (1,1e2):
            a=np.argmin(abs(y-q*p['eps']));K=KK[a][:,-1];S=SS[a][:,-1];e=np.exp(-K[0]);w=[-np.expm1(-K[0]),e*K[1],e*(K[2]-K[1]**2/2)];r=S[1]/S[0];t=(2*w[2],r*w[1],r*r*w[0]/2)
            print(nm,'s4 N',N,'code',c,'y/eps %.3g (V) rel at v=1 %.5f'%(y[a]/p['eps'],(t[0]-t[1]+t[2])/sum(map(abs,t))),flush=True)
        if N==1201:
            for step in (4e-3,2e-3):
                R=[fields(go(v,vp,h+k*step*d,store=1,jump=1e9)[0][:,0],vp) for k in (-1,0,1)]
                a=np.argmin(abs(y-p['eps']));g=lambda i:[R[k][i][a,0,-1] for k in range(3)];wm,w0,wp=g(0);sm,s0,sp=g(1);D=lambda m,z,q:(z,(q-m)/2/step,(q-2*z+m)/step**2);W=D(wm,w0,wp);S=D(sm,s0,sp);r=S[1]/S[0]
                print(nm,'ref, finite differences, step',step,(W[2]-r*W[1]+r*r*W[0]/2)/(abs(W[2])+abs(r*W[1])+r*r*W[0]/2),flush=True)
