"""Self-similar regular solutions with k>1 (no past cone; they tend to the mu=1/2 state). Growth rates per unit of -log|u| of perturbations localized at the center.
h=k tau+Hh(X), X=2r/|u|; h_tau=(B-X)h_X+(G-B)th/X, G=exp(int_0 th^2/X), B=(1/X)int_0 G. Trivial rate 1 = shift of u. Boundary: no incoming perturbation at X1."""
import numpy as np, sys; from full import S; from scipy.integrate import solve_ivp
def css(k,X1,ne,kk,eps):
    s=S(24,ne,kk,eps,X1=X1); x=s.x
    def f(X,y):
        h,J,E,Q=y                                         # J=int h, E=log G, Q=int G
        p=J/X; th=h-p; G=np.exp(E); B=Q/X; return [(k-(G-B)*th/X)/(B-X),h,th*th/X,G]
    X0=1e-3; r=solve_ivp(f,[X0,X1],[k*X0,k*X0**2/2,k*k*X0*X0/8,X0+k*k*X0**3/24],t_eval=np.minimum(x[x>X0],X1),rtol=1e-11,atol=1e-14,method='DOP853'); h=np.r_[k*x[x<=X0],r.y[0]]; return s,h
def modes(k,X1=400.,ne=10,kk=18,eps=.6):
    s,h=css(k,X1,ne,kk,eps); x=s.x; I=np.eye(s.nx); dt=I-s.A; th=dt@h; G=np.exp(s.I@(th*th*s.xi)); B=s.A@G; up=B-x>=0
    hx=(k-(G-B)*th*s.xi)/(B-x); hxn=s.D@h; dG=G[:,None]*(s.I@((2*th*s.xi)[:,None]*dt)); dB=s.A@dG
    M=(B-x)[:,None]*s.D+hx[:,None]*dB+(th*s.xi)[:,None]*(dG-dB)+((G-B)*s.xi)[:,None]*dt
    w,V=np.linalg.eig(M[:-1,:-1]); o=np.argsort(-w.real); mu=1-B/G; return w[o],mu.max(),mu[-1],abs(hx-hxn).max()
if __name__=='__main__':
    for k in (1.02,1.1,1.2,1.4,1.6,1.8,1.9,2.,2.1,2.3,2.6,3.,5.):
        for a in ((400.,10,18,.6),(4000.,14,18,.6)):
            w,m,mi,e=modes(k,*a); print('k %.2f'%k,'max mu %.4f end mu %.4f'%(m,mi),'rates',np.round(w[:7],4),'chk %.0e'%e)
