"""constraint system for solution 1: eigenvalues -s of O+A_sharp must contain the constraint-violating roots s=0.401025 and 0.041419+0.5i found by spec.py"""
import os; os.environ['SHARP']='1'
from cols import *
import scipy.linalg as sl
s=Cols(json.load(open('cfg1s.json'))); s.index(); n=len(s.ci[0]); U=np.eye(n); Oi=np.zeros((n,n)); Nc,Kc=s.c['Nc'],s.c['Mc']//2; pw=np.array([s.pw(k) for k in range(Nc)])
from rt import RT
c=RT(2*Kc,Nc)
for q in range(n):
    x=np.zeros((4,Nc,Kc,2)); i=tuple(a[q] for a in s.ci); x[i]=1; t=s.TA(x,0.,0,36,56)[0]; U[:,q]+=t[s.ci]
    y=np.zeros((4,2*Kc,Nc),complex); y[i[0],2*i[2]+0,i[1]]=(1,1j)[i[3]]; z=c.Oinv(s.mu,y); z=np.stack([z[:,0::2].real,z[:,0::2].imag],-1).transpose(0,2,1,3)*pw[None,:,None,None]/pw[i[1]]; Oi[:,q]=z[s.ci]
w=-sl.eigvals(np.linalg.solve(Oi,U)); print(w[w.real>-.1][:10]); assert min(abs(w-.401025))<1e-4 and min(abs(w.real-.041419))<1e-3
