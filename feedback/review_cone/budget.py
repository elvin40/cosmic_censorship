"""D. Error budget in the untruncated (ray) discretization; edges of the t interval; comparison with a certificate without a cone: min over |z|=rho of the smallest singular value of P0-z on L2."""
from rcommon import *
from scipy.optimize import brentq
for tag,T,g in ((TAGS[0],TX[0],1.5),(TAGS[1],TX[1],1.5),(TAGS[0],4.86,1.24)):
    B,S=bgrun(tag,128,Tend=T+.4); K=spectral(B,S,T,64)
    for N in ((400,800,1200) if tag==TAGS[0] else (800,)):
        D=ray_forms(K,B,N,g); q0,q1=D['q']; f=lambda t:np.linalg.eigvalsh(q1-t*q0)[0]; a,b=brentq(f,150,700,xtol=1),brentq(f,900,6000,xtol=2); nP=np.linalg.norm(D['PY'],2); nQ=abs(np.linalg.eigvalsh(q0)).max(); r=max((f(t),t) for t in np.linspace(a,b,25)); c=1/(g*D['n2']*(D['l']@D['l']))
        print(tag[4:],'T %.3f g %.2f rays %d: t from %.0f to %.0f; multiplier >= %.1f (rate %.3f), other spectrum <= %.1f (rate %.3f); max absolute margin %.0f at t %.0f, admissible |dP| %.2f of |P| %.1f; half angle of the cone about the Riesz vector of l %.1f deg; |l||x0| %.3f'%(K['T'],g,N,a,b,np.sqrt(b),np.log(b)/2/HE,np.sqrt(a),np.log(a)/2/HE,*r,-nP+np.sqrt(nP**2+r[0]/nQ),nP,np.degrees(np.arccos(np.sqrt(c))),1/np.sqrt(c*g)),flush=True)
    K=spectral(B,S,T,128); s=Spec(K,64); 
    print('   no cone: ',[(rho,round(min(np.linalg.svd(s.PZ-rho*np.exp(1j*th)*s.sZ,compute_uv=False)[-1] for th in np.linspace(0,np.pi,25)),2)) for rho in (10,15,20,25,30,35,40,50,60,70)],flush=True)
    # best budget over opening constant and t for l=V(.45)
    D=ray_forms(K,B,400,g); l,lp,PY,n2=D['l'],D['lp'],D['PY'],D['n2']; nP=np.linalg.norm(PY,2); G=PY.T@PY; I=np.eye(len(l)); b=(-9,)
    for gg in (1.05,1.1,1.2,1.3,1.5,1.8,2.2,3):
        q0,q1=forms(l,lp,I,G,n2,gg); nQ=abs(np.linalg.eigvalsh(q0)).max()
        for t in np.geomspace(400,3500,16): v=np.linalg.eigvalsh(q1-t*q0)[0]; b=max(b,(-nP+np.sqrt(max(nP**2+v/nQ,0)),gg,t))
    print('   best admissible |dP| over the constant and t, l=V(.45): %.2f at g %.2f t %.0f'%b,flush=True)
