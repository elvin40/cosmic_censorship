"""Task 4. Extrapolations of the thresholds and margins (own values), with and without solution 7; and the threshold of the passage of solution 6 with the axis formula evaluated at longer periods (axis slope nu/(log(1/rho_c)+1) at the core)."""
from lib import *; from scipy.optimize import curve_fit
H=np.array([5.662,7.506,9.344,11.196,13.003])
T=dict(J2_threshold=[.2472,.1874,.1593,.1381,.1241],J2_rank_one_bound=[.1556,.1128,.0951,.0823,.0760],J2_threshold_with_tail_0p003=[.230,np.nan,.150,.133,.123],P1_margin=[.773,.736,.717,.708,.713],P1_threshold=[.0340,.0396,.0424,.0438,.0430],P1_delivered=[.3526,.2618,.2032,.1622,.1427],J3_after_passage=[.869,.861,.851,.844,.829],J3_at_entry=[.657,.707,.689,.685,.647])
for k,y in T.items():
    y=np.array(y); o=[]
    for lab,j in (('3-6',slice(0,4)),('4-6',slice(1,4)),('3-7',slice(0,5)),('4-7',slice(1,5))):
        ok=~np.isnan(y[j]); h,z=H[j][ok],y[j][ok]
        if len(h)<3: continue
        for p in (1,2): A=np.c_[np.ones(len(h)),h**-p]; c=np.linalg.lstsq(A,z,rcond=None)[0]; o.append('%s, 1/H^%d: %.3f (max dev %.3f)'%(lab,p,c[0],abs(A@c-z).max()))
    print(k,'| limit for H to infinity: '+'; '.join(o))
nm,N='6A',440; b=get(nm,N); te,tx,gx=-2.,.75,.4; fx=b.bg((b.tf+tx)/b.H); fe=b.bg((b.tf+te)/b.H); P=prop(b,te,tx,nm,N); Fx=Fr(b,fx,W(fx,2)); ux=Fx.ax(fx['hx']); Fe=Fr(b,fe,W(fe,10)); M=red(P,Fe,Fx); be=un(M.T@ux); x=fe['x']; X=x/fe['rc']
for h,Lc in ((5.66,2.01),(7.51,2.43),(9.34,2.89),(11.2,3.39),(13.,3.94),(14.8,4.53),(16.7,5.17),(18.5,5.85),(25.9,9.),(40.,15.)):
    Z=2.08*h; nu=first_mu(Z)+1; q=Z*np.sqrt(np.clip(1-np.log(np.maximum(X,1e-9))/(Lc+1),1e-12,1)); y=np.exp(-nu*np.log(q/Z))*jv(nu,q); ue=Fe.ax(y*np.maximum(X,1e-12)**-2*X**2/(1+X**2)*fe['th']); print('axis at H %.1f, log 1/rho_c %.2f, slope %.2f: threshold on the passage of solution 6: %.3f, rank-one bound %.3f'%(h,Lc,nu/(Lc+1),thresh(M,ue,ux,gx,Fe),1-(ue@be)**2),flush=True)
