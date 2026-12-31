"""Cheap test: follow the positivity margins along a path of data shapes inside 4 dimensions.
Path: pulse of width w centered at 1 (thin -> wide), then pulse -> ramp. Reference code with Taylor series in the amplitude.
c_n = coefficient of s^(2n) in w = 1-lambda at arrival of the last ray and at interior labels.
R3 = c1 c3 / c2^2 (the positive-measure form needs >= 1/2), R4 = c1^2 c4 / c2^3 (needs >= 1/6), W4/W2^2 = c2/c1^2 (needs > 0)."""
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/refcode')
from ref import *
def coef(v,vp,h,M=9):
    H=np.zeros((M,len(v)));H[1]=h;A,E,C,T,last,n=go(v,vp,H,store=1)          # E[m,cone]: series of D=r_x-r_x0 at arrival; A[cone,0,m,ray]
    return A,E
def ratios(c):
    c1,c2,c3,c4=c[2],c[4],c[6],c[8];return c2/c1**2,c1*c3/c2**2,c1*c1*c4/c2**3
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
for N in (801,1601):
    print('N',N)
    for lab,f in [('pulse w=%.2f'%w,(lambda v,w=w:G(v,1.,w))) for w in (.03,.06,.12,.25,.5,1.)]+[('mix t=%.2f'%t,(lambda v,t=t:(1-t)*G(v,1.,.25)+t*v)) for t in (.25,.5,.75,1.)]:
        v,vp=lin(2.,N);A,E=coef(v,vp,f(v))
        ca=-E[:, -1]/vp[-1]                                   # arrival of the last ray
        out=['arrival: W4/W2^2=%.4f R3=%.4f R4=%.4f'%ratios(ca)]
        mins=[9,9,9]
        for ci in range(A.shape[0]//8,A.shape[0]-2,max(1,A.shape[0]//40)):       # interior labels: cone ci, last ray
            c=-A[ci,0,:,-1]/vp[-1]
            if abs(c[2])>1e-12 and abs(c[4])>1e-18:
                r=ratios(c);mins=[min(a,b) for a,b in zip(mins,r)]
        out.append('interior (last ray, cones): min W4/W2^2=%.4f min R3=%.4f min R4=%.4f'%tuple(mins))
        print('  %-14s'%lab,' | '.join(out),flush=True)
