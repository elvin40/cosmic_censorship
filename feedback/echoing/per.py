"""Exactly periodic interiors from ANY center function phi_c(U) (U=-log(u*-u), u proper time at the center).
Grid: ray label V=U+l hits the center at U=V; l=0 center, l=inf cone. March in l with periodic U:
 r(U,V)=int_U^V gb e^{-U'}/2 dU',  dh/dU|_V=e^{-U}(g-gb)theta/(2r),  slice integrals for phi, gb, log g. Second order in dU.
R=r e^U. Also: inner products on one slice from nodal values (trapezoid in l)."""
import numpy as np
P0=3.445452402
def march(hc,P,L=34.,it=6,mumax=.97,dr=0.):
    # dr: drift, phi_c(U+P)=phi_c(U)+dr
    n=len(hc); D=P/n; m=int(L/D); E=np.exp(-D); z=np.zeros(n)
    R=np.zeros((m+1,n)); H=R.copy(); G=np.ones((m+1,n)); GB=G.copy(); PH=R.copy(); H[0]=PH[0]=hc
    rp,rg,lg=z.copy(),z.copy(),z.copy(); RV=np.zeros((m+1,n)); RV[0]=.5; kk=lambda g,gb,r:np.where(r>0,(g-gb)/np.where(r>0,2*r,1),0.); up=lambda a:np.roll(a,-1)
    src=lambda g,gb,th,r:np.where(r>0,(g-gb)*th/np.where(r>0,2*r,1),0.)
    for d in range(m):
        Ru,Hu=up(R[d]),up(H[d]); Hu[-1]+=dr; gu=E*up(GB[d]); ku=up(kk(G[d],GB[d],R[d]))
        su=up(src(G[d],GB[d],H[d]-PH[d],R[d])); g,gb=G[d].copy(),GB[d].copy(); th0=H[d]-PH[d]; q0=np.where(R[d]>0,th0**2/np.where(R[d]>0,R[d],1),0.); th=th0
        for _ in range(it):
            R1=E*Ru+D/4*(gb+gu); h=Hu-D/2*(src(g,gb,th,R1)+su); dR=R1-R[d]
            p1=rp+dR*(h+H[d])/2; ph=p1/R1; th=h-ph; l1=lg+dR*(th**2/R1+q0)/2; g=np.exp(l1); b1=rg+dR*(g+G[d])/2; gb=b1/R1
        R[d+1],H[d+1],G[d+1],GB[d+1],PH[d+1]=R1,h,g,gb,ph; RV[d+1]=E*up(RV[d])*np.exp(D/2*(kk(g,gb,R1)+ku)); rp,rg,lg=p1,b1,l1
        if not np.isfinite(g).all() or (1-gb/g).max()>mumax or dR.min()<-1e-12: return None
    return dict(R=R,RV=RV,h=H,g=G,gb=GB,ph=PH,n=n,m=m,D=D,P=P,dr=dr)
def slice_(S,i,trunc=1e-9):
    """fields on slice i as functions of ray index, with z=1-x computed from the tail (geometric continuation over one period)"""
    rv=S['RV'][:,i]; dR=np.sqrt(rv[1:])*np.sqrt(rv[:-1])*S['D']; n=S['n']; last=dR[-n:].sum(); q=last/dR[-2*n:-n].sum(); T=np.r_[np.cumsum(dR[::-1])[::-1],0]+last*q/(1-q)
    z=T/T[0]; k=z>trunc; f=lambda a:S[a][:,i][k]; return dict(z=z[k],x=1-z[k],xi=-np.log(z[k]),h=f('h'),g=f('g'),gb=f('gb'),ph=f('ph'),RC=T[0],gbc=S['gb'][-1,i])
def cum(f,x): return np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(x))]
def dd(f,x): return np.gradient(f,x,edge_order=2)
def fields(s):
    """w=h_xi, theta, m, gamma, amplitude source S, translation v. All integrals in xi (dx=z dxi), so z may be as small as 1e-200"""
    x,z,xi=s['x'],s['z'],s['xi']; X=np.where(x>0,x,1); th=s['h']-s['ph']; m=s['g']/s['gb']-1; w=dd(s['h'],xi); q=lambda f:np.where(x>0,f/X,0.)
    md=q(2*(1+m)/s['gb']*cum(s['gb']*th**2*z,xi)); J=np.r_[np.cumsum((((q(md)*z)[1:]+(q(md)*z)[:-1])/2*np.diff(xi))[::-1])[::-1],0]+md[-1]*z[-1]
    gam=s['gb']/s['gbc']; gd=-gam*J; S=gd/z*w+gam*q(md-J*m)*th; v=.5*s['gb']*w/z+q((s['g']-s['gb'])*th/2); return dict(w=w,th=th,m=m,a=m[-1],S=S,v=v,gam=gam,md=md)
def qform(s,f,g):
    """Q[f,g]=1/2 iint e^{-|xi-eta|}(1-e^{-min})^2 df dg  (f,g = perturbations delta h)"""
    d=np.diff(s['xi']); zm=np.exp(-(s['xi'][1:]+s['xi'][:-1])/2); df,dg=np.diff(f),np.diff(g)
    def tail(a):                                         # sum_{j>i} exp(-(xi_j-xi_i)) a_j, stable recursion
        r=np.zeros(len(a)); c=0.; q=zm[1:]/zm[:-1]
        for k in range(len(a)-2,-1,-1): c=q[k]*(c+a[k+1]); r[k]=c
        return r
    p=(1-zm)**2; return .5*np.sum(p*(df*tail(dg)+dg*tail(df)))+.5*np.sum(p*df*dg)
def wform(s,f,g,p,q):
    """int x^p (1-x)^q f_x g_x dx"""
    d=np.diff(s['xi']); zm=np.exp(-(s['xi'][1:]+s['xi'][:-1])/2); return np.sum((1-zm)**p*zm**(q-1)*np.diff(f)*np.diff(g)/d)
def center(P,n,co,alt=True):
    """co: list of (cos,sin) amplitudes for harmonics 1,3,5.. (alt) or 1,2,3.."""
    U=np.arange(n)*P/n; return sum(a*np.cos(2*np.pi*k*U/P)+b*np.sin(2*np.pi*k*U/P) for (a,b),k in zip(co,range(1,99,2 if alt else 1)))
def cone(S):
    """cone data in t=-log r_C on a uniform grid: a, theta0, zeta0"""
    n=S['n']; s=[slice_(S,i,1e-7) for i in range(n)]; t=np.array([i*S['D']-np.log(q['RC']) for i,q in enumerate(s)]); P=S['P']
    a=np.array([q['g'][-1]/q['gb'][-1]-1 for q in s]); th=np.array([q['h'][-1]-q['ph'][-1] for q in s]); ph=np.array([q['ph'][-1] for q in s])
    tt=t[0]+np.arange(n)*P/n; per=lambda f:np.interp(tt,np.r_[t-P,t,t+P],np.r_[f,f,f]); ka=S['dr']/P; a,th,ph=map(per,(a,th,ph-ka*t)); k=np.fft.fftfreq(n,1/n)*2j*np.pi/P; k[abs(np.fft.fftfreq(n,1/n))>n/6]=0
    d=lambda f:np.real(np.fft.ifft(k*np.fft.fft(f))); D=np.real(np.fft.ifft(k[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0)); ze=-d(ph)-ka; return dict(t=tt,a=a,th=np.linalg.solve(D-np.diag(a),ze),ze=ze,th_end=th,ph=ph)
