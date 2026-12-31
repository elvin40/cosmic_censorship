"""kappa=DK(h)[h]=int_0^inf R(h(s))ds, R=Dk(h)[h]+DK(h)[B1 h_x+B1_x theta], B1=DB(h)[h] (r-chart). Label chart at the first cone: R_lab=p_K[F1]+DK[F1 theta], F1=DF(h)[h].
Sign on the lines, on random data, and check int R ds=kappa along one flow. Normalized by 2 int theta^2."""
from flow import *
from qlab import Fj
from qsign import L as LM
D={**lines(),**LM}
def R(x,h):
    hx=np.gradient(h,x,edge_order=2);p,K=grad(x,h);X,k,B,Bx=Xk(x,h,hx,h,hx);t=th(x,h);r=k[1]+p@(B[1]*hx+Bx[1]*t)
    F,_=Fj(x,h,h);c=cu(F[1],x[1]);l=F[1][-1]+p@(hx*(c-x*c[-1]))+p@(F[1]*t);n=2*cu(t*t,x[1])[-1];return r/n,l/n,p@h,K,n
if __name__=='__main__':
    x=np.linspace(0,1,161)
    # flow check: states on later cones of the solution, resampled in x=r/rho
    from gauge import fields
    from scipy.interpolate import CubicSpline
    v=np.linspace(0,1,801);h=D['control'](v);h=h*EL.thr(v,h,1e-9)*.8;O=fields(v,h,0*h);S=np.linspace(0,.95,39);s=[];r=[]
    for y in S: i=int(round(y*800));a=O[2,0][i,i:];q=CubicSpline(a/a[-1],O[1,0][i,i:])(x);z=R(x,q);s.append(-np.log(a[-1]));r.append(z[0]*z[4])
    r=np.array(r);s=np.array(s);print('check int R ds %.5f, kappa %.5f'%(((r[1:]+r[:-1])/2*np.diff(s)).sum(),run(v,h,h)[1,-1]),flush=True)
    for nm in D:
        o=[]
        for f in (.3,.6,.9,.99): h=D[nm](x);h=h*EL.thr(x,h,1e-9)*f;z=R(x,h);o.append('%.3f/%.3f'%z[:2])
        print(nm,'R/(2 int theta^2), r-chart/label chart at s/s*=.3,.6,.9,.99:',' '.join(o),flush=True)
    g=np.random.default_rng(0);m=[]
    for i in range(int(sys.argv[1])):
        c=g.normal(size=10)*np.exp(-np.arange(10)/g.uniform(2,10));h=c@np.array([np.cos(np.pi*k*x) for k in range(1,11)]);f=g.choice([.5,.8,.95]);h=h*EL.thr(x,h,1e-7)*f;m.append((*R(x,h)[:2],f))
    m=np.array(m)
    for f in (.5,.8,.95): q=m[m[:,2]==f];print('random data, s/s*=%g, n=%d: min R r-chart %.3f (negative %d), label chart %.3f (negative %d)'%(f,len(q),q[:,0].min(),(q[:,0]<0).sum(),q[:,1].min(),(q[:,1]<0).sum()),flush=True)
