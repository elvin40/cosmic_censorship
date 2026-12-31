"""far.py at single points against floating-point columns from rt.py"""
import sys
from far import *
from rt import RT,pad
ref,Mr,Nr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); N=Norm(1.01,1.15,[1,3,.2,.75]); r=load(ref,Mr,Nr,N); F=Far(r,Mr,Nr); w=r['w']; w=np.pad(w,((0,0),(0,1),(0,1)))
def direct(j,m0,n0,ph):
    s=RT(m0+Mr+2,n0+Nr+2); e=np.zeros((4,s.M,s.N),complex); e[j,m0,n0]=ph; Y=s.Oinv(r['mu'],s.A(r['mu'],s.grid(pad(w,s.M,s.N)),e)); m,n=s.m,s.n; W=np.where(m==0,1,2)*np.where(n==0,1,2)*np.exp((m-m0)*np.log(N.k1)+(n-n0)*np.log(N.k2))/((1 if m0==0 else 2)*(1 if n0==0 else 2)); return (N.g[:,None,None]/N.g[j]*(abs(Y.real)+abs(Y.imag))*W).sum()
for j,m,n in ((0,0,3),(1,0,0),(2,2,1),(3,1,4),(0,2*Mr,5),(1,2*Mr,0),(3,2*Mr+1,7),(0,0,Nr+51),(1,4,Nr+52),(3,5,Nr+51),(2,8,Nr+51),(0,2*Mr,Nr+51),(1,2*Mr+4,Nr+60),(3,2*Mr+1,Nr+53)):
    A=np.array([[m,m,n,n]],float); o=[]
    for ph in (1.,1j):
        if m==0 and ph!=1: continue
        o.append((F.cols(j,1-2*(n%2),m>=Mr,n>=F.Nn,*A.T,ph=ph)[0]-F.tail,direct(j,m,n,ph)))
    print(j+1,m,n,' '.join('%.10f %.10f'%x for x in o)); assert all(-1e-6*x[1]<x[0]-x[1]<1e-3*x[1]+1e-9 for x in o)
print('ok')
