"""Limit problem for the core curve (units H=1). Waves e^{pU+3V/(4p)} that are stationary on a core curve of slope g=dV/dU have p on the circle |p-3/2|=sqrt3, g=4|p|^2/3.
Legendre function m(p), m(Lp)=m(p)-1, real for p>0. On the arc g in [g1,g0]: m+i Theta=(p+1/2)U+(3/(4p)-1/2)V with U,V real, dV=g dU.
Least squares for the Fourier coefficients of m(log p). usage: circle.py"""
import numpy as np
L=2+3**.5; l=np.log(L); xi0=np.log(3**.5/2)
def solve(g0,g1,J,n=400,cont=0.):
    g=np.exp(np.linspace(np.log(g1),np.log(g0),n+2)[1:-1]); xi=np.log(3*g/4)/2; eta=np.arccos(np.clip(np.sinh(xi-xi0)/3**.5,-1,1)); z=xi+1j*eta; p=np.exp(z); x,y=p.real,p.imag
    dxi=xi[1]-xi[0]; zd=1+1j*(-np.cosh(xi-xi0)/3**.5/np.sin(eta)); pd=p*zd                       # d/dxi along the arc
    w=2j*np.pi/l; cols=[]                                                                       # mu=dm/dzeta and its derivative along xi
    def add(mu,mud):
        R,I,Rd,Id=mu.real,mu.imag,mud.real,mud.imag; A=R/x; B=I/y; Ad=Rd/x-R*pd.real/x**2; U=(A+B)/2; v=(A-B)/2; return 2*g*v+g*Ad,U,-g*v   # g_xi=2g
    cols.append(add(-np.ones(n)/l+0j,np.zeros(n)+0j))
    for j in range(1,J+1):
        for c in (1,1j):
            e1=c*w*j*np.exp(w*j*z); e2=-np.conj(c)*w*j*np.exp(-w*j*z); cols.append(add(e1+e2,(w*j*e1-w*j*e2)*zd))
    C=np.array([c[0] for c in cols]).T; Us=np.array([c[1] for c in cols]).T; Vs=np.array([c[2] for c in cols]).T
    W=(x*y)[:,None]*1.; M=C*W; rows=[M]; 
    if cont: rows+=[cont*(Us[:1]*L-Us[-1:]*0-0)*0]
    M=np.vstack(rows); sc=abs(M[:,1:]).max(0); q,res,rk,sv=np.linalg.lstsq(M[:,1:]/sc,-M[:,0],rcond=1e-12); q=q/sc; r=M@np.r_[1,q]
    U=Us@np.r_[1,q]; V=Vs@np.r_[1,q]; return g,U,V,abs(r).max(),abs(M[:,0]).max(),sv
if __name__=='__main__':
    for g0,g1 in ((1,7-4*3**.5),(.65,.15)):
        for J in (1,2,3,4,6,8):
            g,U,V,r,r0,sv=solve(g0,g1,J); Z=np.sqrt(np.abs(3*U*V)); i=np.linspace(len(g)-1,0,7).astype(int)
            print('g %.3f..%.4f J %d residual %.1e of %.1e'%(g0,g1,J,r,r0),'U',np.round(U[i],3),'V',np.round(V[i],3),'sv ratio %.1e'%(sv[-1]/sv[0]))
