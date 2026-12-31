"""Sign of kappa on rays outside a nearly critical core, with an outer field offset c. data s*(f + c*S), core f=v exp(-((v-1.2)/.35)^2), critical ray 3.0786. S = smooth step starting outside the critical ray (label a, width d)."""
import sys;sys.path[:0]=['../refcode'];from ref import *
f0=lambda v:v*np.exp(-((v-1.2)/.35)**2)
def S(v,a,d): x=np.clip((v-a)/d,0,1);return x**4*(35-84*x+70*x*x-20*x**3)
def th(v,vp,g,a,b,it=60):
    ok=lambda s:go(v,vp,s*g)[4]>=len(v)-1
    assert ok(a) and not ok(b),(ok(a),ok(b))
    for _ in range(it):
        c=(a+b)/2
        if c in(a,b): break
        a,b=(c,b) if ok(c) else (a,c)
    return a
VC=3.0786
def kap(v,vp,g,s,e):
    A,E,C,T,l,n=go(v,vp,s*(1-e)*np.vstack([g,g]))
    if l<len(v)-1: return None
    K=Klog(E,vp[::2]);return K[0],K[1],np.nanmax(C[:,8]),np.nanmax(C[:,4])
if __name__=='__main__':
    N=int(sys.argv[1]);R=float(sys.argv[2]);a=float(sys.argv[3]);d=float(sys.argv[4])
    v,vp=clus(R,N,VC,2e-4,.7);q=v[::2];sc=th(v[v<=3.45][:(len(v[v<=3.45])-1)//2*2+1],vp[v<=3.45][:(len(v[v<=3.45])-1)//2*2+1],f0(v[v<=3.45])[:(len(v[v<=3.45])-1)//2*2+1],1.1,1.16);print('N',N,'s_c %.12f'%sc)
    Vs=[a+d*.5,a+d*.75,a+d,a+1.5*d];J=[int(np.argmin(abs(q-V))) for V in Vs if V<=R]
    for c in map(float,sys.argv[5].split(',')):
        g=f0(v)+c*S(v,a,d);print('c',c,'V',np.round(q[J],3))
        for m in range(2,20):
            e=10**(-m/2.);r=kap(v,vp,g,sc,e)
            if r is None: print('  %.1e singular'%e);continue
            print('  %.1e'%e,' '.join('K %.4f kap %+.3e |'%(r[0][j],r[1][j]) for j in J),'cerr %.0e maxmu %.2f'%(r[2],r[3]),flush=True)
