"""Solution 1: independent nonlinear check of DF(v) for F = max a on the cone, and a search for phases with two competing maxima."""
import os,sys; sys.dont_write_bytecode=True
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../topological_tools'); import modes; modes.D=D
r=modes.comp('s1:48x64'); th,a,m=modes.fields(r); x,A=r['x'],r['A']; n=len(r['ts'])-1
print('rates per unit time (constant removed):',np.round(np.log(abs(r['w'][:4]))/r['H'],3),'leading multiplier over a half period %.2f, over a full period positive: %s'%(r['w'][0].real,r['w'][0].real**2>0))
xf=np.linspace(0,1,4001); C=np.polynomial.chebyshev; I=C.chebvander(2*xf-1,len(x)-1)@np.linalg.inv(C.chebvander(2*x-1,len(x)-1))
def aof(h):
    t=h-A@h; xi=np.r_[0,1/x[1:]]; g=np.exp(x*(A@(t*t*xi))); return g/(A@g)-1
s=np.sign(m[0,1:][a[0,1:].argmax()]); lo=[]; err=[]; two=[]; sec=[]
for i in range(n+1):
    h,d=r['hs'][i],s*r['d'][i]; e=1e-6; ap,am=np.log1p(I@aof(h+e*d)),np.log1p(I@aof(h-e*d)); fd=(ap-am)/(2*e); a0=np.log1p(I@aof(h)); k=a0.argmax(); lo.append(fd[k])
    err.append(abs((I@(s*m[i]))[k]-fd[k])); loc=[j for j in range(1,4000) if a0[j]>a0[j-1] and a0[j]>=a0[j+1]]+([4000] if a0[-1]>a0[-2] else [])
    sec+=[fd[j] for j in loc if j!=k and a0[k]-a0[j]<.1]
    two.append(sorted([a0[k]-a0[j] for j in loc if j!=k]+[9.])[0])
lo=np.array(lo); print('nonlinear central difference of max log(1+a) along v: min %.4f max %.4f ; largest difference from the pointwise formula %.1e'%(lo.min(),lo.max(),max(err)))
print('response at other local maxima within 0.1 of the highest one: %d cases, min %.4f'%(len(sec),min(sec) if sec else np.nan))
print('smallest gap between the highest and the second local maximum over the phases: %.4f'%min(two)); assert lo.min()>0
g1=a[:,1:-1].max(1)-a[:,-1]; print('max of a over the interior nodes minus a at C: smallest value %.4f, so the maximum stays inside C on a slightly larger interval'%g1.min()); assert g1.min()>0
