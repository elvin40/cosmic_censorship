"""growing rate of the n=1 branch along lam (al=0.03): it leaves the box of cont.py; real roots 1.5<mu<1e6 at re-solved points"""
from hom import *; from scipy.optimize import brentq
d=np.load('pts/1_0.03.npz'); G=Grid(int(d['ne']),12); v=d['v']; lam=float(d['lam']); al=.03
for l in (lam,.17,.2,.25,.32,.45):
    for q in np.linspace(lam,l,2+int(abs(l-lam)/.012))[1:] if l!=lam else [l]:
        G2=Grid(max(8,int(np.ceil(v[-1]/1.6))),12); v=newton(G2,regrid(G,v,G2),al,q); G=G2
    lam=l; Ms=pmats(G,v,al,lam); mu=np.geomspace(1.5,1e6,70); S=[edet(Ms,m) for m in mu]
    r=[brentq(lambda m,c=max(S[i][1],S[i+1][1]):(lambda q:q[0].real*np.exp(q[1]-c))(edet(Ms,m)),mu[i],mu[i+1],rtol=1e-8) for i in range(69) if S[i][0]*S[i+1][0]<0]
    sl=np.exp(np.log(EPS)/el(lam)+v[-1]); print('lam %.4f X %.2f central scale^-1 (slope^(1/l)) %.4e real rates >1.5: %s ratio %s'%(lam,v[-1],sl,np.round(r,3),np.array(r)/sl),flush=True)
