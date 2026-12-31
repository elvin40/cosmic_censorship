"""Explicit central field of PATHCERT.md: top rate, C_E, sign of D at c0 for sampled s (author's map code, floating point)."""
import sys,os; sys.dont_write_bytecode=True; H0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H0+'/../signD',H0+'/../barrier']
from core import *; from gen import Bg
OM=119513/65536; P=2*np.pi/OM; AB={1:(-4276,-17882),3:(1305,2147),5:(-515,-417),7:(200,68),9:(-74,2)}; U=np.arange(480)*P/480; f=sum((a*np.cos(k*OM*U)+b*np.sin(k*OM*U))*1e-4 for k,(a,b) in AB.items())
for s in (.45,.5,.7,.9,1.):
    for d in (.05,.035):
        b=Bg(s*f,P,X=10.,d=d,L=40.,every=4); a=b.amean(); ce=CE(b)[0]; c=1.02*max(ce,1-a if a>1/3 else 0,(1+a)/2); q0,q=b.map(.8*min(a/(1-a),1),(0.,1.)); z,z0=np.linalg.eigvals(q),np.linalg.eigvals(q0); R=np.exp(c*b.H); z=z[np.argsort(-abs(z))]
        print('s=%.2f d=%.3f <a>=%.4f r1=%.4f arg %.2f r2=%.3f C_E=%.3f 1-<a>=%.3f c0=%.3f D(c0)=%.4g'%(s,d,a,np.log(abs(z[0]))/b.H,np.angle(z[0]),np.log(abs(z[1]))/b.H,ce,1-a,c,np.exp((np.log(R-z+0j)-np.log(R-z0+0j)).sum()).real),flush=True)
