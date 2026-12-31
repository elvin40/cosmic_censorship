"""Shared list of backgrounds and background functionals."""
from gen import *
def rough(s,n):
    P=P0*[.5,1,2][s%3]; r=np.random.default_rng(s); co=r.normal(size=(3,2))*np.array([1,.5,.25])[:,None]; amp=[.35,.7,1.0,1.3][(s//3)%4]; return P,center(P,n,co*amp/np.sqrt((co**2).sum())*[.6,1,1.3][s%3])
def make(name,X=12.,d=.025,n=480):
    k,*v=name.split()
    if k=='path': c,P,dr=float(v[0])*thr(n),P0,0.
    if k=='rough': P,c=rough(int(v[0]),n); dr=0.
    if k=='long': f,A,b=map(float,v); P=f*P0; m=int(n*f/2)//8*8; U=np.arange(m)*P/m; c=A*np.cos(2*np.pi*U/P)+b*A*np.cos(6*np.pi*U/P+.7); dr=0.
    if k=='css': K=float(v[0]); P=P0; c=K**.5*np.arange(n)*P0/n; dr=K**.5*P0
    return Bg(c,P,X=X,d=d,L=max(40.,X+12*P/P0),dr=dr,every=max(1,len(c)//120))
PATH=['path %g'%s for s in (.1,.2,.3,.4,.5,.6,.7,.75,.8,.85,.9,.92,.94,.96,.98,.99,1.,1.01,1.02,1.05)]
ROUGH=['rough %d'%s for s in (1,4,8,11,16,20,22,32,35)]+['long 3 1.4 0','long 3 1.8 0','long 3 1.8 .15','long 4 1.4 0','long 4 1.8 0']
CSS=['css 0.05','css 0.2','css 0.3','css 0.3333333333','css 0.57613','css 0.69688','css 0.76559']
def Lam(b,ts=48):
    """background time means: <a>; c0 = mean of sup_xi[p + x TV_(xi,inf)(p/x)] (test-field bound in L1(dxi) for W); max p/x over a"""
    A,C0,R=[],[],[]
    for k in range(ts):
        c=b.co(b.t0+k*b.H/ts); tv=np.abs(np.diff(c['px'])); tail=np.r_[np.cumsum(tv[::-1])[::-1],0]; A.append(c['a']); C0.append((c['p']+b.x*tail).max()); R.append(c['px'].max())
    return np.mean(A),np.mean(C0),np.max(R)
