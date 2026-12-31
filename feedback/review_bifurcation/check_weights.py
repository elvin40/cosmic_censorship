# Independent checks for REVIEW_BIFURCATION.md.
# Part 1: linear model of (T) at fixed angular frequency k, with the lost derivatives and all weights,
#   d_v Y =-e^{-s}(k^2 I+k n)+a X+c Y+w I..., etc. on {s>=0}, data w<v>^{-1-d} on s=0, u and v to L.
#   Tests sup |Y|<u>^{1+d}, sup |X|<v>^{1+d}, sup |I|,|n| for growing L (bounds (3.1),(3.2)).
# Part 2: corner matching of two Kerr metrics on the axis: log Omega^2 and omega-bar at v=1, all u.
import numpy as np
np.seterr(over="ignore",under="ignore")
from scipy.integrate import quad
from scipy.optimize import brentq
def model(L,h,k,d=0.3,eps=0.05):
    n=int(round(2*L/h))+1; x=-L+h*np.arange(n)       # u index i, v index j, s=x_i+x_j>=0
    w=lambda x:(1+abs(x))**(-1-d)
    # background: Xb=e^{-s}+eps w(v), Yb=e^{-s}+eps w(u)   (nonlinear coefficient after bootstrap)
    I=np.zeros(n);X=np.zeros(n);Y=np.zeros(n);N=np.zeros(n)  # indexed by j (v) at current u
    m=dict(Y=0,X=0,I=0,N=0)
    for i in range(n):                                 # u increases; row s>=0 starts at j0=n-1-i
        u=x[i]; j0=n-1-i; v=x[j0:]; E=np.exp(-np.maximum(u+v,0))
        # step I,X in u from previous row (explicit), new diagonal point gets data
        if i:
            Eo=np.exp(-(x[i-1]+v)); Yb=Eo+eps*w(x[i-1]); Xb=Eo+eps*w(v)
            a,b,c,e=I[j0:],X[j0:],Y[j0:],N[j0:]
            In=a-h*(c+Yb*a); Xn=b+h*(-Yb*b-Xb*c+Eo*(k*k*a+k*e)); I[j0:]=In; X[j0:]=Xn
        I[j0]=w(x[j0]); X[j0]=w(x[j0]); y=w(x[j0]); q=w(x[j0]); Y[j0]=y;N[j0]=q
        Yb=E+eps*w(u); Xb=E+eps*w(v)
        for jj in range(len(v)-1):
            j=j0+jj
            y,q=y+h*(-Xb[jj]*y-Yb[jj]*X[j]+E[jj]*(k*k*I[j]+k*q)), q+h*(-Xb[jj]*q-X[j]+k*X[j])
            Y[j+1]=y;N[j+1]=q
        m['Y']=max(m['Y'],abs(Y[j0:]).max()/w(u)); m['X']=max(m['X'],(abs(X[j0:])/w(v)).max())
        m['I']=max(m['I'],abs(I[j0:]).max()); m['N']=max(m['N'],abs(N[j0:]).max())
    return m
for k in (0,2):
    r=[model(L,0.05,k) for L in (10,20,40)]
    for q in 'YXIN': print("k",k,q,[round(z[q],3) for z in r])
    for q in 'YX': assert r[2][q]<1.15*r[1][q]
    for q in 'IN': assert r[2][q]<1.4*r[1][q]          # tails sum like L^{-d}
def kerr(M,a):
    rp=M+np.sqrt(M*M-a*a); rm=M-np.sqrt(M*M-a*a)
    kp=(rp-rm)/(rp**2+a*a); km=(rp-rm)/(rm**2+a*a)
    # axis: dr/dr*=Delta/(r^2+a^2); r*=r+log(rp-r)/kp-log(r-rm)/km ; use y=log((r-rm)/(rp-r))
    def r_of(s):
        f=lambda y:(lambda t: rm+(rp-rm)*t+(np.log(rp-rm)-np.logaddexp(0,y))/kp-(np.log(rp-rm)-np.logaddexp(0,-y))/km)(1/(1+np.exp(-y)))-s
        y=brentq(f,-700,700,xtol=1e-13); return y
    def q(s):
        y=r_of(s); lt=-np.logaddexp(0,-y); l1=-np.logaddexp(0,y); r=rm+(rp-rm)*np.exp(lt)
        lw=2*np.log(rp-rm)+lt+l1-np.log(r*r+a*a)       # log Omega^2, Omega^2=-Delta/(r^2+a^2) up to constant
        D=-np.exp(2*np.log(rp-rm)+lt+l1)
        dl=(2*(r-M)*(r*r+a*a)-2*r*D)/(r*r+a*a)**2       # d/dr* log Omega^2
        return lw,-dl/2
    return q,km
q0,_=kerr(1,.6)
for w in (0.02,0.01,0.005,0.001,0.0002):
    q1,k1=kerr(1+w,.6); q2,k2=kerr(1,.6+w); mu=k2/k1
    A=[];B=[];C=[]
    for u in np.linspace(1,120,240):
        l2,o2=q2(u+1); ut=1+mu*(u-1); l1,o1=q1(ut+1); l1n,_=q1(u+1)
        A.append(abs(l2-l1-np.log(mu))); B.append(abs(o2-mu*o1)/((1+u)*np.exp(-min(k1,k2)*u))); C.append(abs(l2-l1n))
    print("omega",w,"sup|dlogOm^2|/omega with rescaled u",round(max(A)/w,3)," without",round(max(C)/w,2)," sup|d omb|/(omega(1+u)e^{-ku}) u<=5",round(max(B[:9])/w,3))
