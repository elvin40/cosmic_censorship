"""Quartic one-cone rate at arrival target (a=b=1). (i) original definition, (ii) reduced formula in x=r/(1-r). f,h smooth test functions."""
import numpy as np
from scipy.integrate import cumulative_trapezoid as ct
def tr(y,x): return np.trapezoid(y,x)
def Q(f,k,r):   # original: int_0^b (b-t)^-2 {[2kbar-k(t)-k(b)]P(t)+int_t^b k[theta^2-(phi-m_t)^2]dr}dt
    F=ct(f,r,initial=0);phi=np.where(r>0,F/np.maximum(r,1e-300),f[0]);th=f-phi;B=ct(k,r,initial=0);out=np.zeros_like(r)
    for i in range(len(r)-8):
        R=r[i:];d=1-r[i];m=tr(f[i:],R)/d;P=tr((f[i:]-m)**2,R)
        out[i]=((2*(B[-1]-B[i])/d-k[i]-k[-1])*P+tr(k[i:]*(th[i:]**2-(phi[i:]-m)**2),R))/d**2
    n=len(r)-8;out[n:]=np.interp(r[n:],[r[n-1],1],[out[n-1],0]);return tr(out,r),th
def rate(f,h,r):
    K=[]
    for g in (f,h):
        F=ct(g,r,initial=0);phi=np.where(r>0,F/np.maximum(r,1e-300),g[0]);t=g-phi;a=ct(t*t,r,initial=0);k=np.where(r>0,a/np.maximum(r,1e-300)**2,0);L=ct(np.where(r>0,t*t/np.maximum(r,1e-300),0),r,initial=0);K.append((t,k,L))
    return Q(f,K[1][1],r)[0]+Q(h,K[0][1],r)[0]+tr(K[1][2]*K[0][0]**2+K[0][2]*K[1][0]**2,r)
def red(f,h,r):  # reduced
    r=r[:-1];x=r/(1-r);D=[]
    for g in (f,h):
        c=tr(g,np.r_[r,1]);F=ct(g-c,np.r_[r,1],initial=0)[:-1];z=-np.where(r>0,F/np.maximum(r,1e-300),(g-c)[0]);th=(g-c)[:-1]+z;zp=-np.where(x>0,th/((1+x)*np.maximum(x,1e-300)),0);m=x*z;mp=z+x*zp;D.append((z,x*x*zp**2,m,mp,(g-c)[-1]))
    def G0(d,ia):
        z,a,m,mp,ui=d
        # int a_h(tau) [u^2+int((1+x)^2/max-x)m'^2 - x^2z^2/max - int_tau z^2/s -2 int_tau z y/s^2]
        A=ct(ia,x,initial=0);S=np.where(x>0,A/np.maximum(x,1e-300)**2,0);y=ct(m,x,initial=0)
        I=ct((1+x)**2*mp**2-m**2,x,initial=0)-2*z*y-x*z*z
        return -A[-1]*tr(x*mp**2,x)+tr(S*I,x)
    a,b=D[0][1],D[1][1];A,B=ct(a,x,initial=0),ct(b,x,initial=0)
    return G0(D[0],b)+G0(D[1],a)+A[-1]*B[-1]+tr(B*(2+x)*a+A*(2+x)*b,x)
if __name__=='__main__':
    for N in (401,801,1601):
        s=np.linspace(0,1,N);r=s;q=np.sort(np.r_[1-np.geomspace(1e-6,1,4*N)[::-1]]);q[0]=0;q=np.r_[q,1.]
        T=[(np.cos(5*r),np.sin(3*r)) for r in (r,)]
        for f,h in ((lambda r:np.cos(5*r),lambda r:np.sin(3*r)),(lambda r:r*r,lambda r:np.exp(-20*(r-.5)**2)),(lambda r:np.exp(-(r/.1)**2),lambda r:r)):
            print(N,rate(f(r),h(r),r),red(f(q),h(q),q))
