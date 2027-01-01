"""Claims (6) and (8): errors of the formulas at fractions of the plateau against the leading vectors and against the images of h_x (weight: formula weight), error per intrinsic time of one step, gap; growth over the plateau and window constant. usage: errors.py NAMES"""
from chainlib import *; sn=lambda a,c:np.sqrt(max(0,1-(un(a)@un(c))**2)); C={}
for nm in sys.argv[1:]:
    N=NG[nm]; s=Sol(nm,nt=385).prep(); S=segs(s.b,nm,N); prepare(s,S0=.05*s.S[-1],te=9.); R,L,rate=true(s,S); K=s.K; f0=s.b.bg((s.b.tf+.75)/s.H-1); v=[f0['hx']]; fx=s.b.bg((s.b.tf+.75)/s.H); from lib import W
    for k in range(K): q=S[k]@v[-1]; v.append(q/abs(q).max())
    G=Fr(s.b,fx,W(fx,2)); B=[None]*(K+1); B[K]=G.r*G.ax(fx['hx'])
    for k in range(K-1,-1,-1): q=S[k].T@B[k+1]; B[k]=q/np.linalg.norm(q)
    fr=np.array([np.interp(s.tn[k],s.t,s.S)/s.S[-1] for k in s.ks]); print('%s H %.2f'%(nm,s.H)); tab=[]
    for q in (.1,.2,.3,.4,.5,.6,.7,.8,.9):
        i=int(np.argmin(abs(fr-q))); k=s.ks[i]; F=s.fr[k]; row=[sn(s.aR[k],F.ax(v[k])),sn(s.aR[k],F.ax(R[k])),sn(s.aL[k],fn(F,B[k])),sn(s.aL[k],fn(F,L[k]))]
        if k+1 in s.fr: F1=s.fr[k+1]; M=red(S[k],F,F1); ds=(fr[i+1]-fr[i])*s.S[-1]; row+=[sn(M@s.aR[k],s.aR[k+1])/ds,sn(M.T@s.aL[k+1],s.aL[k])/ds,np.interp(s.tn[k],s.t,s.gap)]
        else: row+=[np.nan]*3
        tab.append(row)
    for lab,c in zip(('R0 against the image of h_x','R0 against the leading direct','L0 against the pullback of h_x','L0 against the leading adjoint','error of R0 per unit s','error of L0 per unit s','gap'),np.array(tab).T): print('   %-32s'%lab,' '.join('%.3f'%x for x in c),flush=True)
    # growth: reference times minimum of rho_c +1.4 and front at X=3.5
    i=int(np.argmin(s.rc)); t=np.linspace(-.4*s.H-s.H*.6,.3,1);
    b=s.b; tt=np.linspace(-.6,1.,400); rr=[b.per(b.rc,(b.tf+x)/b.H) for x in tt]; ta=tt[int(np.argmin(rr))]-s.H+1.4; tz=s.tau[(s.tau>-2)&(s.tau<-.15)]; zz=s.z[(s.tau>-2)&(s.tau<-.15)]; j=int(np.where(zz>3.5)[0].max()); te=tz[j]+(zz[j]-3.5)/(zz[j]-zz[j+1])*(tz[j+1]-tz[j]); te_=min(te,s.t[-1])
    T=np.linspace(ta,te_,160); ip=lambda q,x:float(np.interp(x,s.t,q)); M=[]
    for x in T: g=ip(s.g,x); cR,cL=ip(s.cR,x),ip(s.cL,x); e,_,_,l=FZ.modes(g,-cL); r=FZ.modes(g,-cR)[1]; M.append((ip(s.lam,x),g,cL,e,l,r,ip(s.S,x)))
    E0=np.trapezoid([m[0]*(m[3]+1)-1 for m in M],T); am=0.; om=.5*np.log1p(FZ.X**2)
    for m,n in zip(M[:-1],M[1:]): l=(m[4]+n[4])/2; r=(m[5]+n[5])/2; g=(m[1]+n[1])/2; am+=(-(l@(n[5]-m[5]))-(m[2]+n[2])/2*dze(g)*(n[6]-m[6])*(l@(om*r)))/(l@r)
    mu=rate*s.H; C[nm]=(s.H,rate,E0,E0+am); print('   ta %.3f te %.3f mu %.3f | mu-E: eigenvalue %.3f, with amplitude term %.3f'%(ta,te,mu,mu-E0,mu-E0-am),flush=True)
for ref in C:
    c=C[ref][1]*C[ref][0]-C[ref][3]; print('constant from solution',ref,'%.3f: predicted rates'%c,' '.join('%s %.4f (%+.4f)'%(n,(x[3]+c)/x[0],(x[3]+c)/x[0]-x[1]) for n,x in C.items()))
