"""l=1 gauge modes: displacement of the geodesic center. zeta=xi/r_C: zeta_t=zeta+2N p, p_t=-(phi_t^2/(3N)) zeta (geodesic deviation, Ric_uu/3). The sum of the two rates is 1."""
from near import *
from scipy.integrate import solve_ivp
for n in (1,2,3):
    s,u,W=solver(n); A,N,F,H=s.split(u); nt=s.nt; H=float(H); k=np.fft.fftfreq(nt,1/nt); t=np.arange(nt)/nt; pt=(s.D@A)/H
    ev=lambda f:(lambda x,c=np.fft.fft(f)/nt:float(np.real(np.exp(2j*np.pi*k*x)@c)))
    q,n_,w=ev(pt**2),ev(N),ev(W); f=lambda x,y:H*w(x)*np.array([y[0]+2*n_(x)*y[1],-q(x)/(3*n_(x))*y[0]])
    M=np.array([solve_ivp(f,(0,1),e,rtol=1e-10,atol=1e-12,method='DOP853',max_step=.01).y[:,-1] for e in np.eye(2)]).T; z=np.linalg.eigvals(M); print('sol',n,[(round(float(np.log(abs(c))/H),5),round(float(abs(np.angle(c))/np.pi),4)) for c in z])
