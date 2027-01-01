"""Mass response of the leading mode on the past cone C, label of C fixed.  q = d log(1+a_C), M = d(Hawking mass) = r(1-mu)q/2.
Law: q' = (1+a)q - 2 zeta dzeta, M'/M = zeta^2 - Lo, Lo = 2 zeta dzeta/q (relative loss).  M never decreases toward the tip iff Lo <= zeta^2.
Reads ../domination/data/*.npz only."""
import numpy as np, os, sys
D=os.path.dirname(os.path.abspath(__file__))+'/../domination/data/'
def run(nm):
    r=np.load(D+nm+'.npz'); h,d,A,x,t,g,H=(r[k] for k in ('hs','d','A','x','ts','g','H')); xi=np.r_[0,1/x[1:]]
    th=h-h@A.T; G=np.exp(((th*th*xi)@A.T)*x); gb=G@A.T; a=(G/gb-1)[:,-1]
    ta=d-d@A.T; Q=((2*th*ta*xi)@A.T)*x; m=(Q-((G*Q)@A.T)/gb)[:,-1]
    s=np.sign(m[np.argmax(abs(m))]); one=(s*m>0).all()
    la=np.log(1+a); z2=a-np.gradient(la,t,edge_order=2); thC=th[:,-1]; f=thC**2-z2; mean=lambda y:np.trapezoid(y,t)/(t[-1]-t[0])
    out='%-9s H %.4f kappa %.4f | q one sign %s'%(nm,H,mean(a),one)
    if one:
        lq=np.log(s*m*g); lam=(lq[-1]-lq[0])/(t[-1]-t[0]); Lo=1+a-np.gradient(lq,t,edge_order=2); k=slice(2,-2)
        lM=-t-la+lq; dM=np.diff(lM)
        out+=' | rate %.4f mean loss %.4f (1+kappa-rate %.4f) | loss range %.2f..%.2f, share loss<=0: %.2f, share M increasing: %.2f, largest fall of log M %.3f, rise of log M per step H %.3f'%(lam,mean(Lo),1+mean(a)-lam,Lo[k].min(),Lo[k].max(),np.mean(Lo[k]<=0),np.mean(dM>0),(np.maximum.accumulate(lM)-lM).max(),lM[-1]-lM[0])
    print(out+' | f in %.2f..%.2f'%(f[2:-2].min(),f[2:-2].max()),flush=True)
# K=1/3 closed form, shift: a=1/3, zeta^2=1/3, theta^2=3, f=8/3, q~e^{2t/3}, loss=1+a-2/3=2/3, M'/M=-1/3
assert abs((1/3-2/3)+1/3)<1e-15
for nm in sys.argv[1:]: run(nm)
