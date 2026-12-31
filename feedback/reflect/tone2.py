import sys;sys.path.insert(0,'../echoing')
from per import *
for A,om in ((1.,P0/4),(.8,1.),(1.,1.),(1.,1.4),(1.2,.6)):
    if om==P0/4: om=2*np.pi/(4*P0)
    P=2*np.pi/om
    for D in (.03,.015):
        n=int(round(P/D));d=P/n;U=np.arange(n)*d;S=march(A*np.cos(om*U),P,L=P+24.)
        if S is None: print(A,om,n,'no interior');continue
        K=np.log(2*S['RV'][:,0])+np.arange(S['m']+1)*d;V=np.arange(S['m']+1)*d;s=np.gradient(K,d);q=(V>10)&(V<10+P);c=cone(S)
        print('A %.2f omega_U %.4f n %d: slope min %.4f mean %.4f max %.4f, a_C in [%.3f,%.3f] mean %.4f'%(A,om,n,s[q].min(),s[q].mean(),s[q].max(),c['a'].min(),c['a'].max(),c['a'].mean()),flush=True)
