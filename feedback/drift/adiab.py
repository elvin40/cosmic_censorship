"""Interiors with a slowly varying field rate: dphi_c/dU = -(k0+k1 cos(2 pi U/P)) on the center (echoing/per.py, exactly periodic up to the drift of phi).
Checks: a on the cone against k(t)^2; central blueshift K_c(V) (label = initial ray label): slope dK_c/dV against k^2, and its minimum."""
import sys;sys.path.insert(0,'../echoing')
from per import *
for k0,k1 in((.4,.1),(.3,.15)):
    for P in (10,20,40):
        for D in (.05,.025):
            n=int(round(P/D));U=np.arange(n)*D;k=lambda t:k0+k1*np.cos(2*np.pi*t/P)
            S=march(-(k0*U+k1*P/2/np.pi*np.sin(2*np.pi*U/P)),P,L=P+24.,dr=-k0*P)
            if S is None: print(k0,k1,P,D,'no interior');continue
            c=cone(S);K=np.log(2*S['RV'][:,0])+np.arange(S['m']+1)*D;V=np.arange(S['m']+1)*D;s=np.gradient(K,D);q=(V>12)&(V<P+12)
            # slope at V compared with k^2 at the time V (up to a shift of order 1)
            sh=min((np.max(abs(s[q]-k(V[q]+x)**2)),x) for x in np.linspace(-3,3,61)); sa=min((np.max(abs(c['a']-k(c['t']+x)**2)),x) for x in np.linspace(-3,3,61)); r=k(c['t'])
            print('k %.2f+%.2f cos, P %d dU %.3f: a in [%.4f,%.4f], k^2 in [%.4f,%.4f], max|a-k^2| %.4f (after best shift %.4f at %.1f); max|theta k-1| %.3f; dK_c/dV in [%.4f,%.4f], max dev after shift %.4f'%(k0,k1,P,D,c['a'].min(),c['a'].max(),(k0-k1)**2,(k0+k1)**2,np.max(abs(c['a']-r**2)),sa[0],sa[1],np.max(abs(abs(c['th'])*r-1)),s[q].min(),s[q].max(),sh[0]),flush=True)
