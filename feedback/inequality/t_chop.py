"""Threshold solution: linear growth in the comoving frame, exact identities, energy identity with its error term, narrow bumps near the cone."""
import sys; sys.path.insert(0,'../delay_direction')
from sim import *; import sim
tag=sys.argv[1] if len(sys.argv)>1 else '200_0.35_3.0'; d=float(sys.argv[2]) if len(sys.argv)>2 else .04
from spectrum import bgrun,state,HE
B,S=bgrun(tag,128,9.5); G=Grid(26,d)
def start(T):
    C,h,R,u,Tb=state(B,S,T,96); return C.o.ev(h,G.x),Tb
from scipy.integrate import cumulative_trapezoid as ct, trapezoid as tz
h0,Tb=start(4.0)
def diag(h):
    q=G.geo(h); w,th,p,rho=q['w'],q['th'],q['p'],q['rho']; x=G.x; inv=np.concatenate([[1],1/x[1:]])
    phx=G.e*th*inv; px=G.D@p; I=lambda f:G.cum(f)[-1]; a=q['a']; E=2*I(w*w)
    main=2*a*(E-1); exact=-2*q['gam'][0]*w[0]**2+I((6*p-2*rho)*w*w)+4*I(w*(px*th-p*phx))
    return dict(E=E,a=a,main=main,dE=exact,w0=w[0],W=abs(w).max(),th=th[-1],m=q['m'].max(),thm=abs(th).max())
print('## identities along the cone'); L=G.run(h0,2*HE+.3,store=2); t=np.array([l[0] for l in L]); A=np.array([l[1] for l in L]); D=[diag(l[2]) for l in L]; g=lambda k:np.array([z[k] for z in D])
E=g('E'); n=np.searchsorted(t,HE); print(' periodicity check: a(0)=%.4f a(HE)=%.4f a(2HE)=%.4f; <a>=%.4f %.4f'%(g('a')[0],np.interp(HE,t,g('a')),np.interp(2*HE,t,g('a')),np.interp(HE,t,A)/HE,(np.interp(2*HE,t,A)-np.interp(HE,t,A))/HE))
print(' energy E=2int(1-x)h_x^2dx: min %.3f max %.3f mean %.3f; sup|w| range %.3f..%.3f, sup m %.3f, sup|theta| %.3f, |theta| on cone %.3f..%.3f'%(E[:n].min(),E[:n].max(),tz(E[:n],t[:n])/HE,g('W')[:n].min(),g('W')[:n].max(),g('m')[:n].max(),g('thm')[:n].max(),abs(g('th')[:n]).min(),abs(g('th')[:n]).max()))
from scipy.interpolate import CubicSpline
fd=CubicSpline(t,E)(t,1); print(' identity dE/dt exact form: max residual %.1e of max |dE/dt| %.3f'%(abs(fd-g('dE'))[5:-5].max(),abs(fd).max())); err=g('dE')-g('main'); print(' error term dE/dt-2a(E-1): rms %.3f, rms of 2a(E-1) %.3f, max %.3f'%(np.sqrt((err[:n]**2).mean()),np.sqrt((g('main')[:n]**2).mean()),abs(err[:n]).max()))
print('## growth of dA and energy variation')
for nm,eta in (('bump x~.3',np.exp(-((G.x-.3)/.1)**2)),('bump x~.6',np.exp(-((G.x-.6)/.1)**2)),('x^2',G.x**2)):
    L=G.run(h0+1j*EPS*eta,3*HE,store=1); t=np.array([l[0] for l in L]); dA=np.array([l[1].imag for l in L])/EPS; dh=[np.ptp(l[2].imag)/EPS for l in L]
    z=lambda y,s:np.interp(s,t,y); dE=[2*G.cum(2*(G.D@l[2].real)*(G.D@l[2].imag))[-1]/EPS for l in L[::20]]; tt=t[::20]
    print(' %-10s rate of osc(dh) per half echo'%nm,[round(np.log(z(dh,(i+1)*HE)/z(dh,i*HE))/HE,3) for i in range(3)],'rate of |dE| ',[round(np.log(abs(np.interp((i+1)*HE,tt,dE)/np.interp(i*HE,tt,dE)))/HE,3) for i in range(3)],flush=True)
print('## narrow bumps near the cone: psi(xi-xi0), sup norm growth against e^A until the bump reaches xi=2')
for x0 in (6,10,14):
    eta=np.exp(-((G.xi-x0)/.7)**2); L=G.run(h0+1j*EPS*eta,(x0-3)/.62,store=5); r=[]
    for t1,A1,h1 in L:
        v=h1.imag/EPS; v=v-v[-1]; k=abs(v).argmax(); r.append((t1,G.xi[k],abs(v).max()/np.exp(A1),abs(v).max()))
    r=np.array(r); print(' xi0=%d'%x0,' '.join('(t %.2f, xi %.2f, sup/e^A %.4f, sup %.2f)'%tuple(q) for q in r[::max(1,len(r)//6)]))
