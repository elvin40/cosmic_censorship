"""High frequency directions near the center, well resolved. d=G(v;w0,w0/4) cos(k(v-w0)). Fine uniform cells on [0,2 w0], coarser outside. Second difference of K (allK), against H2, k w0 = 25..800, points per wavelength pw=20,40 (or fixed cell)."""
from core import *;from multiprocessing import get_context
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
BG={'pulse .7/.2':lambda v:G(v,.7,.2),'pulse .35/.12':lambda v:G(v,.35,.12),'osc':lambda v:np.cos(9*v)+v**2}
def grid(w0,dx,M):
    a=np.arange(0,2*w0+dx/2,dx);o=[a[-1]];d=dx                          # geometric growth 3 % per cell up to 1/M
    while o[-1]<1: d=min(d*1.03,1/M);o.append(o[-1]+d)
    o=np.array(o);b=o[1:];b=a[-1]+(b-a[-1])*(1-a[-1])/(b[-1]-a[-1]);return np.r_[a,b]
def job(a):
    k,x,w0,kw,pw,M=a;v=grid(w0,2*np.pi*w0/kw/pw,M);h=BG[k](v);h=h*thr(v,h,1e-11)*x;d=G(v,w0,w0/4)*np.cos(kw/w0*(v-w0));K=lambda q:allK(v,q)[2][-1];t=1e-3;c2=(K(t*d)-K(0*d))*2/t**2;K0=K(h);o=[]
    for r in (1e-3,3e-4): e=np.sqrt(2*r*(1-x)/c2/10);o.append((K(h+e*d)+K(h-e*d)-2*K0)/e**2/c2)
    return a,len(v),K0,c2,o
if __name__=='__main__':
    Q=[(k,x,w0,kw,pw,M) for w0 in (.02,) for k in BG for x in (.5,.9,.99) for kw in (25,50,100,200,400) for pw,M in ((16,300),(32,600))]
    with get_context('fork').Pool(8) as p:
        for r in p.imap(job,Q): print(*r[0],'N',r[1],'K %.4f H2 %.3g ratio %.4g %.4g'%(r[2],r[3],*r[4]),flush=True)
