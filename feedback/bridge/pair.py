"""Own DG linearization on [0,1] about a stored background (solution 1, solution 2, or the self-similar K). Left eigenvector near C, response to pulses near C, L^p distance at all phases.
usage pair.py s1|s2|K=<value> J k m    background only is taken from project files."""
import sys,os,resource; sys.dont_write_bytecode=True; import numpy as np; from scipy.linalg import expm; from scipy.interpolate import make_interp_spline as mis
F=os.path.dirname(os.path.abspath(__file__))+'/..'; sys.path[:0]=[F+'/third',F+'/ladder',F+'/return_map']
nm,J,k,m=sys.argv[1],*map(int,sys.argv[2:5])
br=[1.]+([1-u for u in(.01,.02,.04,.07,.1,.14,.19)] if nm=="s2" else [])+([.875] if nm!="s2" else [])+[.75,.625,.5,.375]+[2.**-j for j in range(2,J+1)]+[0.]; d=list(zip(br[:-1],br[1:])); ne=len(d); n=ne*k
z,w=np.polynomial.legendre.leggauss(k); z=(1+z)/2; w=w/2; Vi=np.linalg.inv(np.polynomial.legendre.legvander(2*z-1,k-1)); ev=lambda y:np.polynomial.legendre.legvander(2*np.atleast_1d(y)-1,k-1)@Vi
De=np.array([np.polynomial.legendre.legval(2*z-1,np.polynomial.legendre.legder(np.eye(k)[j]))*2 for j in range(k)]).T@Vi; eL,eR=ev(0.)[0],ev(1.)[0]; Q=np.array([(w*zz)@ev(z*zz) for zz in z])
Ln=np.array([a-b for a,b in d]); dist=np.concatenate([a-l*z for (a,b),l in zip(d,Ln)]); x=1-dist; W=np.concatenate([w*l for l in Ln])
I=np.zeros((n,n)); acc=np.zeros(n); D0=np.zeros((n,n)); Li=np.zeros((n,ne-1)); Jm=np.zeros((ne-1,n)); fc=np.zeros((ne-1,n))
for e in range(ne):
    sl=slice(e*k,e*k+k); I[sl]=acc; I[sl,sl]+=Q*Ln[e]; acc=acc.copy(); acc[sl]+=w*Ln[e]; D0[sl,sl]=De/Ln[e]
    if e<ne-1: Li[sl,e]=eR/(w*Ln[e]); Jm[e,sl]-=eR; Jm[e,slice(e*k+k,e*k+2*k)]+=eL; fc[e,sl]=eR
C=acc; I1=I-C; Id=np.eye(n); A=I/x[:,None]; Th=Id-A; R1=np.zeros(n); R1[-k:]=eR
def op(h):
    """L, row q, row delta zeta, a_C, theta_C at one time"""
    th=Th@h; E=np.exp(I1@(th*th/x)); g1=C@E; G=E/g1; B=A@G; B1=I1@((G-B)/x); v=B1+dist; vf=fc@B1+np.array([b for a,b in d[:-1]]); hx=D0@h
    lg=I@((2*th/x)[:,None]*Th); lC=C@((2*th/x)[:,None]*Th); Gl=G[:,None]*lg; gb=C@Gl; dB=A@Gl-np.outer(B,gb); dG=Gl-np.outer(G,gb)
    L=v[:,None]*D0+(Li*vf)@Jm+((G-B)/x)[:,None]*Th+hx[:,None]*dB+(th/x)[:,None]*(dG-dB); return L,lC-gb,-(C@L),1/g1-1,R1@h-C@h
if nm[0]=='s':
    import dss,full
    if nm=='s1': u=np.load(F+'/r1_cert/sol_s1_48_64.npz')['u']; H=.5/u[-1]; o=dss.X(64); h0=u[:-1].reshape(48,64)@o.ev(x).T; t=np.arange(48)/48*H
    else: s,hh,H=full.load(F+'/ladder/s2r.npz'); t=s.t(H); h0=hh@s.ev(x).T
    hf=mis(np.r_[t-H,t,t+H,2*H],np.vstack([-h0,h0,-h0,h0[:1]]),k=9,axis=0); sg=-1.
else:
    import family; K=eval(nm[2:]); H=2.; sg=1.; hh=family.state(K,type('o',(),{'del_':dist})())[0]; hf=lambda t:hh
dt=H/m; r3=3**.5/6; E=[];q=[];zr=[];a=[]
for i in range(m+1):
    L,qq,zz,aa,_=op(hf(i*dt)); q.append(qq); zr.append(zz); a.append(aa)
    if i<m:
        if sg>0 and E: E.append(E[0]); continue
        L1,L2=op(hf((i+.5-r3)*dt))[0],op(hf((i+.5+r3)*dt))[0]; E.append(expm(dt/2*(L1+L2)+3**.5/12*dt*dt*(L2@L1-L1@L2)))
kap=np.trapezoid(a,dx=dt)/H; M=Id
for e in E: M=e@M
M=sg*M; wv,VR=np.linalg.eig(M); o_=np.argsort(-abs(wv)); lam=np.log(abs(wv[o_[0]]))/H; print('==',nm,'n',n,'J',J,'k',k,'m',m,'H %.4f kappa %.4f'%(H,kap),'rates',np.round(np.log(abs(wv[o_[:5]]))/H,4),'| 1-kappa %.4f 1+kappa %.4f'%(1-kap,1+kap))
wl,VL=np.linalg.eig(M.T); l=VL[:,np.argmax(abs(wl))].real; r=VR[:,o_[0]].real; r=r-C@r; l=l/(l@r)
# visibility of the mode on C
u=r/np.sqrt(W@r**2); qs=[];zs=[]; 
for i in range(m+1): N=np.sqrt(W@u**2); qs.append(q[i]@u/N); zs.append(zr[i]@u/N); u=E[i]@u if i<m else u
print('mode on C, normalized in L2: max|q| %.3f, max|dzeta| %.3f'%(np.abs(qs).max(),np.abs(zs).max()))
den=l/W; js=[e for e in range(ne) if d[e][0]<=.25 and e<ne-1]; val=[W[e*k:e*k+k]@abs(den[e*k:e*k+k])/Ln[e] for e in js]; nn=W@abs(den); ex=np.log2(np.array(val)[:-1]/np.array(val)[1:])
chi=(hf(1e-4)-hf(-1e-4))/2e-4*(sg<0)+(0 if sg<0 else K**.5)+x*(D0@hf(0.)); chi=chi-C@chi; print('l(chi)/(|l|_1 |chi|_inf) %.1e'%(l@chi/abs(l).sum()/abs(chi).max()))
pr=(lam-1)/(1-kap); print('left eigenvector density near C, mean over 2^-(j+1)<1-x<2^-j, relative to its L1 norm, j=2..:',' '.join('%.1e'%(v/nn) for v in val)); print('  local exponent:',' '.join('%.2f'%q_ for q_ in ex),'| (rate-1)/(1-kappa) = %.3f'%pr)
# unit L1 pulses at distance 2^-j: coefficient on the mode and rate of response
def late(psi,N=6):
    u=psi-C@psi; S=0.; o=[]; 
    for c in range(N):
        for i in range(m): u=E[i]@u
        u=sg*u; c_=abs(u).max(); u/=c_; S+=np.log(c_); o.append(np.log(abs(q[0]@u))+S)
    return np.diff(o)/H
hh0=hf(0.); print('rates of q per basic time:'); print('  h            ',' '.join('%.4f'%v for v in late(hh0)))
for e in js[::max(1,len(js)//5)]: p=np.zeros(n); p[e*k:e*k+k]=1/Ln[e]; print('  pulse at 2^-%d '%round(-np.log2(d[e][0])),' '.join('%.4f'%v for v in late(p)),'| pairing/(norms) %.1e'%(l@p/abs(den).max()))
for p in(2.,1.5,1.25):
    pp=p/(p-1); o=[]; lt=l*1.; ls=[None]*(m+1); ls[m]=l*sg
    for i in range(m-1,-1,-1): ls[i]=ls[i+1]@E[i]
    for i in range(0,m,max(1,m//16)): hi=hf(i*dt); c=np.linspace(hi.min(),hi.max(),801); nh=min((W@abs(hi-c_)**p)**(1/p) for c_ in c); o.append(abs(ls[i]@hi)/(W@abs(ls[i]/W)**pp)**(1/pp)/nh)
    print('p=%.2f rho_p %.3f lower bound of relative L^p distance of h(t) to extinct perturbations, min and max over 16 phases: %.4f %.4f; phase 0: %.4f'%(p,kap+(1-kap)/p,min(o),max(o),o[0]))
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20,flush=True)
