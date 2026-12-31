"""3.2 with fixed sign: C>0 means that the bump raises mu at the next mu peak. Usage: phase.py tag 96"""
from center import *
from scipy.optimize import brentq as br
ss=(.05,.1,.2,.4);tab=[]
for p in np.arange(0,1,1/24):
    Ta=T0+(p+1)*HE;Ti=Ta-1.2;i0=int(np.argmin(abs(Ts-Ti)));rc=float(B.rc(Ts[i0]));y0=br(lambda y:arrive(i0,y*rc)-Ta,.05,.75,xtol=1e-4);left=np.exp(-Ta)
    q=[Cadj(Ts[i0],y0,s*left/rc)*left/(y0*rc)*np.exp(LAM*(Ta-Ts[i0])) for s in ss];tab.append([p,y0,mm[np.argmin(abs(Ts-Ta))],*q]);print(' arrival phase %.3f r0/rc %.3f mu_max %.3f |'%tuple(tab[-1][:3]),' '.join('%8.3f'%z for z in q))
a=np.array(tab)
for i,s in enumerate(ss):
    c=a[:,3+i];z=[round(float(a[j,0]+(1/24)*c[j]/(c[j]-c[j+1])),3) for j in range(23) if c[j]*c[j+1]<0];print('s=%.2f strongest phase %.3f C %.2f; zero crossings %s; rms %.2f; correlation |C| with mu_max %.2f'%(s,a[abs(c).argmax(),0],c[abs(c).argmax()],z,np.sqrt((c**2).mean()),np.corrcoef(abs(c),a[:,2])[0,1]))
