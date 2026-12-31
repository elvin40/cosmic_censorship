"""Same as nonreg.py with the constant of An-Tan (A.8), delta<1."""
import upper;from upper import *
upper.etac=lambda t:np.where(t>.5,2*(1-t)+(1-t)*np.log(np.where(t<1,t/np.where(t<1,1-t,1),1)),9.)
for n in P:
    q=run(n,30.,1.02,False);ok=q[:,1]>=1.002;f=np.flatnonzero(ok);print(n,'An-Tan first holds at s/s* =',round(float(q[f[0],0]),3) if len(f) else None,'max %.3f'%q[:,1].max())
