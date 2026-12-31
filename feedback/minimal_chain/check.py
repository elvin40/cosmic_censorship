# checks for MINIMAL_CHAIN.md
import numpy as np
from scipy.integrate import quad, solve_ivp
# (1) m * int |Rm-energy| for the time-symmetric Schwarzschild exterior = 16 pi/5
m=0.7
v=quad(lambda x:24*np.pi*m**2/(2*m)**3*x*x/np.sqrt(1-x),0,1)[0]*m
print("m*E_BR Schwarzschild exterior",v,16*np.pi/5); assert abs(v-16*np.pi/5)<1e-6
# (2) pair sums: tr k>0, sigma2>=0 => every pair sum >= sigma2/(2 tr k)
rng=np.random.default_rng(0); K=rng.normal(size=(400000,3)); tr=K.sum(1)
s2=(tr**2-(K**2).sum(1))/2; ok=(tr>0)&(s2>=0)
ps=tr[:,None]-K; slack=(ps.min(1)-s2/(2*tr))[ok]
print("pair-sum lemma: samples",ok.sum(),"min slack",slack.min()); assert slack.min()>-1e-12
# (3) Bianchi II vacuum toward collapse, variables S_i = k_i/tr k (contraction rates), N = n1/tr k, time tau, d tau = tr k ds
def rhs(t,y):
    S=y[:3]; N2=y[3]**2/2; q=1-N2
    return [S[0]+N2-S[0]*q, S[1]-N2-S[1]*q, S[2]-N2-S[2]*q, y[3]*(S[1]+S[2]-S[0]-q)]
u=1.7; p=np.array([-u,1+u,u*(1+u)])/(1+u+u*u); N=1e-4
S=p*np.sqrt(1.0); a=1-(p**2).sum()  # Kasner; correct S to satisfy 1-|S|^2 = N^2/2, sum S = 1
g=lambda e:1-((p+e*np.array([1,-1,0]))**2).sum()-N*N/2
from scipy.optimize import brentq
S=p+brentq(g,-1e-3,1e-3)*np.array([1,-1,0])
sol=solve_ivp(rhs,[0,45],[*S,N],rtol=1e-11,atol=1e-14,max_step=.05); Y=sol.y
C=1-(Y[:3]**2).sum(0)-Y[3]**2/2
print("constraint error",np.abs(C).max(),"start",Y[:3,0],"end",Y[:3,-1],"max N",Y[3].max())
print("min over time and directions of (tr k-k(v,v))/tr k:",(1-Y[:3]).min())
assert np.abs(C).max()<1e-6 and (1-Y[:3]).min()>0 and Y[3].max()>.1
