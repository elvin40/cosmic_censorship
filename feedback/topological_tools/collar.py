"""Maximum of a on [0,X1], X1=1.08 (collar outside C included), and its response to the leading mode. Backgrounds ladder/*.npz (C inside the grid, outflow at X1). usage collar.py s2r s3a"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../ladder']
import numpy as np,full; from scipy.linalg import expm; from scipy.interpolate import make_interp_spline as mis; from modes import fields
for nm in sys.argv[1:]:
    s,h,H=full.load(D+'/../ladder/%s.npz'%nm); t=s.t(H)/H; f=mis(np.r_[t-1,t,t+1,t+2],np.vstack([-h,h,-h,h]),k=7,axis=0); n=400; g=np.sqrt(3)/6; W=[]
    for i in range(n):
        a=s.rhs(f([(i+.5-g)/n]),True)[1][0]; b=s.rhs(f([(i+.5+g)/n]),True)[1][0]; e=H/n; W.append(expm(e/2*(a+b)+np.sqrt(3)/12*e*e*(b@a-a@b)))
    S=np.eye(s.nx)
    for M in W: S=M@S
    w,R=np.linalg.eig(S); o=np.argsort(-abs(w)); w=w[o]; v=R[:,o[0]].real; v/=abs(v-v[0]).max(); d=[v]
    for M in W: y=M@d[-1]; d.append(y/abs(y-y[0]).max())
    r=dict(hs=f(np.arange(n+1)/n),d=np.array(d),A=s.A,x=s.x); th,a,m=fields(r); k=1+a[:,1:].argmax(1); j=np.arange(n+1); m1=m[j,k]*np.sign(m[0,k[0]]); i=m1.argmin()
    print('%-4s X1 %.2f nx %d rates %s | x_max in [%.3f,%.4f], maximum before X1 at all phases: %s (%d of %d at X1) | dF1(v)/|v| min %.4f (x %.3f, phase %.2f) max %.4f'%(nm,s.X1,s.nx,np.round(np.log(abs(w[:4]))/H,3),s.x[k].min(),s.x[k].max(),(k<s.nx-1).all(),(k==s.nx-1).sum(),n+1,m1.min(),s.x[k[i]],i/n,m1.max()),flush=True)
