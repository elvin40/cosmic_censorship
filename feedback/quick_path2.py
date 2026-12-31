"""Is the positivity margin monotone in the cone label y? R3(y) = c1 c3/c2^2 - 1/2 and R4(y) = c1^2 c4/c2^3 - 1/6 on the last ray, as functions of y (cone index)."""
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/refcode')
from ref import *
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
P={'ramp h=v':lambda v:v,'pulse w=.25':lambda v:G(v,1.,.25),'two opposite':lambda v:G(v,.7,.2)-.7*G(v,1.4,.2),'packet':lambda v:np.sin(8*v)*G(v,1.,.5),'v^3':lambda v:v**3}
N=1601
for name,f in P.items():
    v,vp=lin(2.,N);H=np.zeros((9,N));H[1]=f(v);A,E,C,T,last,n=go(v,vp,H,store=1)
    ys=[];r3=[];r4=[]
    for ci in range(2,A.shape[0]-1):
        c=-A[ci,0,:,-1]/vp[-1]
        if abs(c[2])>1e-10 and abs(c[4])>1e-16: ys.append(v[2*ci]);r3.append(c[2]*c[6]/c[4]**2-.5);r4.append(c[2]**2*c[8]/c[4]**3-1/6)
    ys=np.array(ys);r3=np.array(r3);r4=np.array(r4);k=np.linspace(0,len(ys)-1,9).astype(int)
    d3=np.diff(r3);d4=np.diff(r4)
    print('%-13s y:'%name,np.round(ys[k],3));print('   R3-1/2 :',np.round(r3[k],4),' increasing in y at %.0f%% of steps, min %.4f at y=%.3f'%(100*(d3>0).mean(),r3.min(),ys[r3.argmin()]))
    print('   R4-1/6 :',np.round(r4[k],4),' increasing in y at %.0f%% of steps, min %.4f at y=%.3f'%(100*(d4>0).mean(),r4.min(),ys[r4.argmin()]),flush=True)
