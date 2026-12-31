"""1 a positive bump of V near the cone changes sign after a half echo; 2 past-cone / center-line cones with finer sampling; 3 positive control of the NNLS test on homogeneous collapse;
4 number of sign changes of V before and after; 5 local factor along rays and its L2 norm; 6 quotient spectrum excludes total positivity."""
from linear_cones import *
from best import ortho
B,S=bgrun(TAGS[0],128,Tend=9.5)
print('1 bump V=exp(-((x-x0)/s)^2) at T=4.86: value of image at its negative peak, compared with positive max')
for M in (96,128):
    K=kit(B,S,4.86,M); o,h=K['o'],K['h']; x=o.x; _,_,_,_,g,_=wmaps(o,h); rows=[]
    y=np.linspace(.02,1,800); Ev=o.ev(np.eye(M),y)
    for x0 in (.93,.9,.8,.6):
        for s in (.08,.04,.02):
            V=np.exp(-((x-x0)/s)**2)*1.; gV=g*V; w=np.where(x>0,o.D@gV/np.where(x>0,x,1)**2,0); f=K['R']@w; Vi=(Ev@((x[:,None]*(o.A@np.diag(x**2)@K['W']))@(K['P']@f)))/(Ev@g); i=Vi.argmin(); rows.append((x0,s,round(float(Vi[i]),3),round(float(y[i]),2),round(float(Vi.max()),3)))
    print('  M',M,'(x0,s,min,at x,max):',rows)
print('2 finer sampling')
for T in (4.86,4.3):
    K=kit(B,S,T,64); o,h=K['o'],K['h']; P=K['P']; w,X=lead(P.T); e=X[:,0].real; Ev,Z=ortho(o,24,None,np.eye(64),64); rowsc,rowso=[],[]
    for s in np.arange(0,HE-1e-9,HE/float(os.environ.get('NS','72'))):
        Us,h1=(np.eye(64),h) if s==0 else (hmap(B,S,K['T'],64,length=s,sign=1)[0],state(B,S,K['T']+s,64)[1]); W1=wmaps(o,h1)[0]; rowsc.append((o.A[-1]*o.x**2)@W1@Us); rowso.append(W1[0]@Us)
    for nm,F in (('cone',np.array(rowsc)),('center',np.array(rowso))):
        for st in (3,1): FF=F[::st]; a=nr(FF@P@Z,FF@Z); print('  T',T,nm,'samples',len(FF),'r1 max %.4f med %.4f, rinf %.4f'%(a.max(),np.median(a),min(nr((e@Z)[None],FF@Z)[0],nr(-(e@Z)[None],FF@Z)[0])))
print('3 homogeneous collapse, map over a half echo time, same NNLS test')
from css576 import guess,newton
for k2 in (1/3,.57613):
    o=Ops(48); h,_,_=newton(o,guess(k2,o)); k,a,Kg=lin(o,h,np.eye(48),(1,1,1)); P=sl.expm(Kg/(-a)*HE); Z=np.linalg.qr(np.polynomial.chebyshev.chebvander(2*o.x-1,19))[0]; W=wmaps(o,h)[0]; h=h-h[0]
    for ny in (50,150):
        y=np.linspace(0,1,ny); E=o.ev(np.eye(48),y)
        for nm,F in (('dh_r>=0, dh_rr>=0',np.vstack([E@o.D,E@o.D@o.D])),('dh_r>=0',E@o.D),('w>=0',E@W),('V>=0',E@(o.A@np.diag(o.x**2)@W)/np.maximum(y,.02)[:,None]**2)):
            F=F[np.linalg.norm(F@Z,axis=1)>1e-9*np.linalg.norm(F@Z,axis=1).max()]; a_=nr(F@P@Z,F@Z); print('  k2 %.3f grid %d %-20s r1 max %.1e med %.1e; f=x+x^2 in cone %s, -(x+x^2) %s'%(k2,ny,nm,a_.max(),np.median(a_),(F@(o.x+o.x**2)>-1e-9).all(),(F@(-o.x-o.x**2)>-1e-9).all()))
print('4 sign changes of V (400 random smooth data, deg 12), before -> after')
rng=np.random.default_rng(0); y=np.linspace(.03,1,400)
for T in (4.3,4.86,5.2):
    K=kit(B,S,T,64); o=K['o']; G=o.ev(np.eye(64),y)@(o.A@np.diag(o.x**2)@K['W']); C=np.polynomial.chebyshev.chebvander(2*o.x-1,12)@rng.normal(size=(13,400)); sc=lambda A:(np.diff(np.sign(A),axis=0)!=0).sum(0)
    b0=sc(G@C); b1=sc(G@K['P']@C); hu_=K['pu']+o.x*K['pux']; print('  T',T,'mean %.2f -> %.2f; increased in %d of 400; largest increase %d'%(b0.mean(),b1.mean(),(b1>b0).sum(),(b1-b0).max()))
print('5 local factor c(x)=exp int (g-gb)/(2r) du along rays and c/sqrt(Y\')')
for T in (4.86,):
    us=[-np.log(B.us-s[0]) for s in S]; i0=int(np.argmin([abs(t-T) for t in us])); i1=int(np.argmin([abs(t-T-HE) for t in us])); R0=float(B.rc(us[i0])); y0=np.linspace(.3,1,141); r=y0*R0; lc=0*r
    def rhs(i,r): u,R,h,_=S[i]; b,g,gb=B.o.geo(h); gi=B.o.ev(g,r/R); gbi=B.o.ev(gb,r/R); return -gbi/2,(gi-gbi)/(2*np.maximum(r,1e-30))
    for i in range(i0,i1):
        du=S[i+1][0]-S[i][0]; k1,q1=rhs(i,r); k2,q2=rhs(i+1,np.maximum(r+du*k1,0)); r=np.maximum(r+du*(k1+k2)/2,0); lc+=du*(q1+q2)/2*(r>0)
    X1=r/float(B.rc(us[i1])); ok=(X1>.02); c=np.exp(lc); Yp=np.gradient(y0,X1); print('  initial x that stays inside: >%.3f; c max %.3f, c at cone %.3f; max c/sqrt(Y\') %.3f'%(y0[ok][0],c[ok].max(),c[-1],(c/np.sqrt(abs(Yp)))[ok].max()) if 0 else '  initial x that stays inside: >%.3f; c(cone) %.3f max c %.3f; L2 factor max c*sqrt(dX1/dx0) %.3f'%(y0[ok][0],c[-1],c[ok].max(),(c*np.sqrt(np.gradient(X1,y0)))[ok].max()))
