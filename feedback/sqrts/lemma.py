"""Checks: (1) Lemma of SQRTS.md 5.3: Q>=0 for L0<=2.4 (grid), l(delta)>=0.41; (2) (V) for null dust, random norms; (3) constants of SQRTS.md 3.5."""
import numpy as np
d=np.linspace(1e-3,6,6000);l=(np.exp(2*d)-np.exp(d))/(2*d)-np.exp(d)+1;print('min l',l.min(),d[l.argmin()])
mn=9
for a in np.linspace(.01,2.4,240):
    E=np.exp(a);b=1-1/E
    for al in a*np.linspace(.002,.998,200):
        A=np.exp(al);P2=E/(2*(a-al))+(E-A)/(2*al)-A;P1=E*b/(a-al)-A;P0=E*b*b/(2*(a-al))+E/2-1+1/E-A/2;mn=min(mn,(4*P2*P0-P1*P1)/(4*P2*P0),P2)
print('lemma: min normalized discriminant',mn)
g=np.random.default_rng(0);w_=[];N=4000;v=np.linspace(0,1,N+1);h=1/N
for k in range(40):
    f=[sum(g.normal()*np.sin((i+1)*np.pi*v) for i in range(4)) for _ in range(4)];q=lambda x:sum(c*c for c in (f[0]+x*f[1],f[2]+x*f[3]))  # alpha^2 as a Euclidean norm squared, constant in the ray label is not used
    amp=g.uniform(.05,.5)
    def S(x):
        m=np.maximum.accumulate(0*v)+amp*q(x);s=np.zeros(N+1);r0=.6
        F=lambda i,s:m[i]/(2*(r0+v[i]/2-s))
        for i in range(N): k1=F(i,s[i]);k2=F(i+1,s[i]+h*k1);s[i+1]=s[i]+h*(k1+k2)/2
        return s,m/(2*(r0+v/2-s))
    e=1e-3;(s0,x0),(sp,xp),(sm,xm)=S(0),S(e),S(-e)
    if s0.max()>.5 or not np.isfinite(sp+sm).all(): continue
    r=(sp-sm)/2/e/np.maximum(s0,1e-300);A=(xp+xm-2*x0)/e/e-r*(xp-xm)/2/e+r*r*x0/2;w_.append((A[200:]/x0[200:].clip(1e-9)).min())
print('dust: cases',len(w_),'min A/w',min(w_))
L=np.log(2);D=1.5*L-1;I=np.array([[L-.5,-(1-L)],[-(1-L),L]])/D
for t in (0,1): M=2*I-np.array([[2,0],[0,0]])-t*np.array([[1,-.5],[-.5,0]])-np.array([[1,-1],[-1,1]])/8;print('form',t,np.linalg.eigvalsh(M))
for a in (10,20,30,40):
    m=9
    for dl in np.linspace(.05,3,60):
        b=1-np.exp(-a);al=a-dl;e=np.exp(dl);P2=e/(2*dl)+(e-1)/(2*al)-1;P1=e*b/dl-1;P0=e*b*b/(2*dl)+(e-1)/2-(e*np.exp(-a))*(1-np.exp(-a));m=min(m,P0-P1*P1/4/P2)
    print('a',a,'min of exp(-alpha)(f_v-f_t)',m)
