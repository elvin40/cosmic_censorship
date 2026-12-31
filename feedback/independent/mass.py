"""Round model: an added independent field that has passed the center LOWERS 2m/r at fixed r (and fixed label) on a later cone. chi=rchi/r with rchi=F compact in (.05,.35); base h: slope M in the core, slope m0 outside .45. Response of mu(y1,.) per eps^2, by differences in eps."""
from mf import *
def cone(v,H,i):
    N=len(v);F=H.shape[0];H=H.copy();K=np.zeros(N);z=lambda:(np.zeros(N),np.zeros((F,N)),np.zeros((F,N)),np.zeros(N),np.zeros(N))
    for n in range(i):
        d=v[n+1]-v[n];a=z();geo(v,H,K,n,N,*a);b=z();geo(v,H+d*a[4]*a[2],K+d*a[4],n+1,N,*b);H=H+d*(a[4]*a[2]+b[4]*b[2])/2;K=K+d*(a[4]+b[4])/2
    a=z();geo(v,H,K,i,N,*a);r,g=a[0][i:],a[3][i:];J=np.r_[0,np.cumsum(np.diff(r)*(g[1:]+g[:-1])/2)];return r,np.r_[0,1-J[1:]/r[1:]/g[1:]],K[i:],a[2][-1][i:]
from scipy.interpolate import CubicSpline as CS
for N in (401,801,1601):
    v=np.linspace(0,1,N);i=(N-1)//2;s=np.clip((v-.3)/.15,0,1);b=lambda M,m0:np.r_[0,np.cumsum((lambda q:(q[1:]+q[:-1])/2)(M*(1-s*s*(3-2*s))+m0*s*s*(3-2*s))*np.diff(v))]
    u=np.clip((v-.05)/.3,0,1);F=(u*(1-u))**4*25;f=np.gradient(F,v,edge_order=2)
    for M,m0 in ((2.,.1),(2.,-.1),(-2.,.1)):
        h=b(M,m0);o=[]
        for e in (0.,.05,.1): o.append(cone(v,np.array([h,e*f]),i))
        rr=np.array([.1,.2,.3,.4]);m=[CS(q[0],q[1])(rr) for q in o];j=(np.array([.6,.7,.8,.95])*(N-1)).round().astype(int)-i
        print(N,'M,m0',M,m0,'mu at r=.1..4:',np.round(m[0],6),'dmu/eps^2 fixed r:',[np.round((m[k]-m[0])/e**2,6).tolist() for k,e in ((1,.05),(2,.1))],'fixed label:',np.round((o[1][1][j]-o[0][1][j])/.05**2,6),'dK/eps^2 (labels)',np.round((o[1][2][j]-o[0][2][j])/.05**2,3),'max |theta_chi| on the cone %.1e'%np.abs(o[1][3]).max(),flush=True)
