"""Negative near-pair gaps of red.py (adaptive steps): same pair, same ray, red.py and core.py under refinement."""
from confirm import *
def data(sd,v):
    g=np.random.default_rng(sd);f1,f2=g.choice(FM,2);h1,h2=[(lambda h:h*thr(v,h,1e-10))(rnd(g,v,f)) for f in (f1,f2)];return h1,(-h2 if g.random()<.5 else h2)
for sd in (20045,20285,20016,20057,20322):
    V=None
    for N in (500,1000,2000):
        v=lin(N);h1,h2=data(sd,v);A,B=.99*h1+.005*(h2-h1),.99*h1-.005*(h2-h1);d=(A-B)/2;t=1e-2/np.ptp(d);W=allK(v,t*d)[2][1:]/t**2
        k=[red.q(v[1:],q[1:])[6] for q in (A,B,(A+B)/2)];c=[allK(v,q)[2][1:] for q in (A,B,(A+B)/2)];G=lambda k:(k[0]+k[1])/2-k[2]
        if V is None: j=30+int(np.nanargmin((G(k)/W)[30:-5]));V=v[1+j]
        j=int(round(V*N))-1;print(sd,N,'ray %.4f'%V,'gap red %.3e core %.3e gap K2 %.3e'%(G(k)[j],G(c)[j],W[j]),'K red %.6f core %.6f'%(k[2][j],c[2][j]),'| min ratio over rays red %.3f core %.3f'%(np.nanmin((G(k)/W)[N//16:-N//100]),np.nanmin((G(c)/W)[N//16:-N//100])),flush=True)
