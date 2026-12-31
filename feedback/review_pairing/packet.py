"""Second variation of K(V;h) in a smooth direction: packet d=exp(-((v-w0)/b)^2) cos(k(v-w0)). d'Hd by exact derivative, against d'H2d; grids refined."""
from core import *
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
BG={'pulse .7/.2':lambda v:G(v,.7,.2),'pulse .35/.12':lambda v:G(v,.35,.12),'osc':lambda v:np.cos(9*v)+v**2}
def q(v,h,d): return d@grad(v,h+1e-40j*d,0j*v)[1].imag/1e-40
def gr(N,w0): return two(N,w0/4,1.,.5)
if __name__=='__main__':
    v=gr(800,.02);print('grid: points below .04:',(v<.04).sum())
    for k,f in BG.items():
        for x in (.5,.9,.99):
            for w0 in (.01,.02,.04):
                for m in (0,2,4,8):
                    o=[]
                    for N in (300,600):
                        v=gr(N,w0);h=f(v);h=h*thr(v,h)*x;d=G(v,w0,w0/3)*np.cos(m*(v-w0)/(w0/3));a=q(v,h,d);b=q(v,0*h,d);o.append('%.4g (ratio %.3g)'%(a,a/b))
                    print(k,x,'w0',w0,'cycles',m,' | '.join(o),flush=True)
