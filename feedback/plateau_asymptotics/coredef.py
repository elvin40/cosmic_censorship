"""Distance of the true core from the frozen self-similar core with the momentary g (X<2.5), at fractions of the intrinsic length; times H."""
from slow import *
for nm in sys.argv[1:]:
    h=Hp(nm,K); s=Slow(h); b=h.b; o=[]
    for q in (.2,.3,.4,.5,.6,.7,.8):
        k=s.k0+int(np.argmin(abs(s.S/s.S[-1]-q))); f=h.F[k]; X=b.x[1:]/f['rc']; j=X<2.5; th,a,W,sg=fields(s.g[k-s.k0],np.log(X[j])); e=np.sign(f['hx'][0]); o.append(max(abs(e*f['th'][1:][j]-th).max(),abs(f['a'][1:][j]-a).max()))
    print(nm,'H %.2f'%b.H,'max error of theta and a at fractions .2 to .8:',np.round(o,4),'times H:',np.round(np.array(o)*b.H,2),flush=True)
