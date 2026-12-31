"""Positive control for tori.py: the same torus Newton code on two weakly coupled van der Pol oscillators with incommensurate periods (an attracting two-torus exists), and on the same system from a start that is not near a torus."""
import os,sys; os.environ['GRID']='1,6,.05,4,48,6'; sys.dont_write_bytecode=True; import numpy as np, tori as t
from scipy.integrate import solve_ivp
w2=float(sys.argv[1]) if len(sys.argv)>1 else 1.618; cp=.1
class O:                                                       # component 0 and 5 are dummies: 0 is constant, 5 decays
    nx=6
    def rhs(s,h,jac=False):
        h=np.atleast_2d(h); x,y,u,v=h[:,1],h[:,2],h[:,3],h[:,4]; z=0*x; f=np.stack([z,y,.5*(1-x*x)*y-x+cp*(u-x),v,.5*(1-u*u)*v-w2**2*u+cp*(x-u),-h[:,5]+.1*x*u],1)
        if not jac: return f
        J=np.zeros((len(h),6,6)); J[:,1,2]=1; J[:,2,1]=-x*y-1-cp; J[:,2,2]=.5*(1-x*x); J[:,2,3]=cp; J[:,3,4]=1; J[:,4,3]=-u*v-w2**2-cp; J[:,4,4]=.5*(1-u*u); J[:,4,1]=cp; J[:,5,5]=-1; J[:,5,1]=.1*u; J[:,5,3]=.1*x; return f,J
t.o=O(); assert t.nx==6
s=solve_ivp(lambda a,h:t.o.rhs(h[None])[0],[0,400],[0,1,.5,1,-1,0],rtol=1e-10,atol=1e-10,dense_output=True); y=s.sol
from scipy.optimize import brentq
def ups(i,a,b): g=np.linspace(a,b,40001); v=y(g)[i]; k=np.where((v[:-1]<0)&(v[1:]>=0))[0]; return np.array([brentq(lambda q:y(q)[i],g[j],g[j+1]) for j in k])
A,B=ups(1,200,400),ups(3,200,400); P1,P2=np.diff(A).mean(),np.diff(B).mean(); rho=(P1/P2)%1; print('periods',P1,P2,'rho',rho)
M=13; ph=np.array([((a-B[B<=a][-1])/P2) for a in A[4:-1]]); X=np.zeros((M,t.K,6)); near=[np.argmin(abs((ph-j/M+.5)%1-.5)) for j in range(M)]
for j,k in enumerate(near):
    for q in range(t.K): X[j,q]=y(A[4+k]+P1*q/t.K)
import shutil
for tag,X0 in (('control_near',X),('control_far',X*(1+.6*np.cos(2*np.pi*np.arange(M)/M))[:,None,None])):
    f=t.D+'/data/%s.npz'%tag; os.path.exists(f) and os.remove(f); p=t.Prob('torus',M); Z,q,h,why=t.newton(p,X0-X0[:,:,:1],np.array([P1,rho+.03]),tag); print(tag,why,'q',q,'measured',P1,rho,'theta-size, non-shift part',t.diag(p,Z,q)); os.remove(f)
