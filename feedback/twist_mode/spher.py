"""(a) normal field chi, k = -j^2 large, on echoing solution 1: rate/j against TV(Phi at center)/P.
(b) twist sector of a ROTATION on the same background, l=2: div(r^{2+2j} grad v)=0, chi=|X|^j v, kappa = d-j.  j=2: gravity.
 w=(r^{j+1}Y)_r/r^j, w_t=(gb/g1-x)w_x+(1/g1)(j gb+g-gb)(w-Aw)/x."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../relative_phase')
import numpy as np, normal as N
from normal import dss
class Rot(N.Op):
    def L(s,h,k):
        o,x=s.o,s.o.x; b,g,gb=dss.geo(o,h); g1=gb[:,-1:]
        return (gb/g1-x)[:,:,None]*o.D+((s.l*gb+g-gb)/g1)[:,:,None]*s.Bl
def show(tag,E,sh,j):
    """keep multipliers of the last grid that agree with one of the last-but-one grid to 1e-3 relative (grid pairs move)"""
    a,b=E[-1],E[-2]; a=a[np.argsort(-abs(a))][:40]; a=[z for z in a if abs(b-z).min()<1e-3*abs(z)][:6]
    print(tag,'|',' '.join('%+.4f(%.3f)'%(np.log(abs(z))/(P/2)-sh,abs(np.angle(z))/np.pi) for z in a),'' if j is None else '| top/j %.4f'%(np.log(abs(a[0]))/(P/2)/j),flush=True)
h,x,P,ev=N.load('1')
if sys.argv[1]=='a':
    o=dss.X(96); bg=N.BG(h,x,P).on(o,ev); t=np.linspace(0,P,4001); c=(bg.h(t)@o.A(1.).T)[:,0]
    TV=abs(np.diff(c)).sum(); print('center Phi amplitude %.5f, TV per period %.5f, TV/P %.5f'%(c.max(),TV,TV/P),flush=True)
    for k in (-1,-4,-8,-16,-32,-64,-128,-256):
        j=(-k)**.5; E=[]
        for nx,m in ((128,800),(176,1000)): op=N.Op(nx,0); E.append(np.linalg.eigvals(N.flow(op,N.BG(h,x,P).on(op.o,ev),float(k),m)))
        show('k %d j %.4f'%(k,j),E,0,j)
else:
    for j in (0,.5,1,2,3,4,6):
        E=[]
        for nx,m in ((128,400),(176,600),(224,800)): op=Rot(nx,j); E.append(np.linalg.eigvals(N.flow(op,N.BG(h,x,P).on(op.o,ev),0.,m)))
        show('j %.1f'%j,E,j,None)
