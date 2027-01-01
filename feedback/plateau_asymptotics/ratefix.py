"""Prediction of lambda_1 from the formulas with one passage constant. Reference times: start = zero of g (minimum of rho_c) + 1.4; end = zero of theta at X=3.5 (both interpolated).
mu = E(start,end) + C. E: integral of the local operator eigenvalue (+ first-order amplitude term), no flow, no fit. C is taken from one solution (5C) and used for the others. run.sh writes logs/ratefix.log"""
from pa_forms import *; from scatter import threshold; from rates import robin,IDEL
Lc=Loc(); om=.5*np.log1p(Lc.X**2); out={}
for nm in sys.argv[1:]:
    h=Hp(nm,K); F=Forms(h,Lc); s=F.s; b=h.b; lg=periodic(h)[2]; g0=np.array([f['rcd']/f['rc'] for f in h.F]); k=next(k for k in range(1,K) if g0[k]>0>=g0[k-1] and h.tau[k]>0); ta=h.tau[k-1]-g0[k-1]*(h.tau[k]-h.tau[k-1])/(g0[k]-g0[k-1])-b.H+1.4
    z=np.array([zero(b,f)/f['rc'] for f in h.F]); j=s.k1; 
    while z[j]>3.5: j+=1
    te=h.tau[j-1]+(z[j-1]-3.5)/(z[j-1]-z[j])*(h.tau[j]-h.tau[j-1]); r=range(int(np.argmin(abs(h.tau-ta)))-2,s.k1+1); o={k:F.at(k) for k in r}; i=np.array(r)-s.k0; t=h.tau[list(r)]; lam,g=s.lam[i],s.g[i]; l2=6*(g/3)**1.5; kp=airy(g,F.gp[i])[1]; e=kp**2*l2/2; aR=np.array([robin(x,float(IDEL(y))) for x,y in zip(kp,g)]); full=np.array([o[k]['Lam'] for k in r]); geo=[0.]
    for k in list(r)[:-1]:
        q=k-s.k0; L=(o[k]['Lraw']+o[k+1]['Lraw'])/2; R=(o[k]['Rraw']+o[k+1]['Rraw'])/2; geo.append((-(L@(o[k+1]['Rraw']-o[k]['Rraw']))+(-.5*np.sqrt(3))*(F.gL[q]+F.gL[q+1])/2*((s.g[q]+s.g[q+1])/2)**-1.5*(s.S[q+1]-s.S[q])*(L@(om*R)))/(L@R))
    from scipy.interpolate import interp1d
    def E(La,ge=None): y=lam*(La+1)-1; c=np.r_[0,np.cumsum((y[1:]+y[:-1])/2*np.diff(t))]+(np.cumsum(ge) if ge is not None else 0); q=interp1d(t,c,fill_value='extrapolate'); return float(q(te)-q(ta))
    out[nm]=(b.H,lg,[E(lame(g)),E(lame(g)-2.338107*e),E(lame(g)-aR*e),E(full),E(full,geo)])
    print(nm,'H %.3f ta %.3f te %.3f mu %.3f'%(b.H,ta,te,lg),'E: edge %.3f Dirichlet %.3f Robin %.3f local %.3f local+amplitude %.3f'%tuple(out[nm][2]),'| mu-E',np.round(lg-np.array(out[nm][2]),3),flush=True)
ref=out['5C']; C=ref[1]-np.array(ref[2])
print('constant C from solution 5C:',np.round(C,3))
for nm,(H,lg,E_) in out.items(): print('%s computed %.4f | predicted with C of 5C: edge %.4f Dirichlet %.4f Robin %.4f local %.4f local+amplitude %.4f'%((nm,lg/H)+tuple((np.array(E_)+C)/H)))
