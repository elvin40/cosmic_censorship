"""min of ell over cones with fixed constants, N variable, core weight x/x0; all four solutions and phases. Shows which constant matters."""
from env import *
S=prep(['2','3','4','5'])
for d in (.8,.9,1.):
    for kj in (1,2,3):
        print('delta %.1f kap %.2f modes:'%(d,KA[kj]),[np.round(bounds(S[k],d,kj,'N',1),2).tolist() for k in '2345'])
        for K in ((.33,1.7,-3.1,4.6),(.33,2.2,-3.1,4.6),(.7,1.7,-3.1,4.6),(.7,2.2,-3.1,4.6),(0,1.7,-3.1,4.6),(.33,1.7,-3.1,8),(.33,1.7,-3.5,4.6),(.33,1.7,-4.5,4.6),(.33,1.7,-6,4.6)): print('   ',K,np.round([minell(S[k],d,kj,'N',1,K) for k in '2345'],3))
