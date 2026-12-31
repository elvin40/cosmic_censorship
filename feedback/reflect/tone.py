"""Interiors with phi_c = A cos(omega U), U = -log(proper time to O): smallest slope of K_c / mean slope."""
import sys;sys.path.insert(0,'../echoing')
from per import *
for A in (.05,.3,.6):
    for om in (1.,1.4,1.8236,2.2,3.):
        P=2*np.pi/om
        for n in (120,240):
            D=P/n;U=np.arange(n)*D;S=march(A*np.cos(om*U),P,L=P+24.)
            if S is None: print(A,om,n,'no interior');continue
            K=np.log(2*S['RV'][:,0])+np.arange(S['m']+1)*D;V=np.arange(S['m']+1)*D;s=np.gradient(K,D);q=(V>10)&(V<10+P);c=cone(S)
            print('A %.2f omega_U %.4f n %d: mean slope %.5f, min/mean %.4f, mean a %.4f'%(A,om,n,s[q].mean(),s[q].min()/s[q].mean(),c['a'].mean()),flush=True)
