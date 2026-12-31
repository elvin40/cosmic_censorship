"""Response of K(V) to dust at radius w, relative to weight dv, and relative to the weak-field weight 1/(V-w)-1/V, several backgrounds, resolutions, and one other time (threshold factors)."""
from core import *
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
B={'pulse .35/.12':lambda v:G(v,.35,.12),'pulse .7/.2':lambda v:G(v,.7,.2),'osc':lambda v:np.cos(9*v)+v**2,'2 pulses':lambda v:G(v,.3,.1)-.6*G(v,.7,.12),'linear':lambda v:v,'quadratic':lambda v:v**2}
if __name__=='__main__':
    X=(.01,.02,.05,.1,.2,.3,.5,.7,.9)
    for k,f in B.items():
        for x in (.3,.9,.99):
            for N in (400,800,1600):
                v=lin(N);h=f(v);h=h*thr(v,h)*x;K,g,fa=grad(v,h,0*v);print(k,x,N,'K %.4f'%K,' '.join('%s:%.3f(%.2f)'%(w,fa[int(round(w*N))]*N,fa[int(round(w*N))]*N/(1/(1-w)-1)) for w in X),flush=True)
