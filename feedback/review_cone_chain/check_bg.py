"""Background check without project operators: D theta=(B/x)(a theta-kappa), D log(1+a)=(B/x)(a-kappa^2) by centered differences in t, and periodicity."""
from flow import *
for nm in sys.argv[1].split(','):
    b=Bg(nm,400); r=[]
    for v in np.linspace(.03,.97,48):
        d=2e-4; p,q,o=b.raw(v+d),b.raw(v-d),b.raw(v); x=b.x[1:]; g=lambda k:(p[k]-q[k])[1:]/(2*d*b.H); f=lambda k:o[k][1:]; dx=lambda y:CubicSpline(b.x,y)(x,1); B=f('B')
        e1=g('th')-(B-x)*dx(o['th'])-B/x*(f('a')*f('th')-f('ka')); la=lambda w:np.log1p(w['a']); e2=(la(p)-la(q))[1:]/(2*d*b.H)-(B-x)*dx(la(o))-B/x*(f('a')-f('ka')**2); r.append((abs(e1).max(),abs(e2).max()))
    r=np.array(r); A,Z=b.raw(0.),b.raw(1.); print(nm,'H %.6f sg %g'%(b.H,b.sg0),'residual theta max %.1e median %.1e, log(1+a) max %.1e median %.1e'%(r[:,0].max(),np.median(r[:,0]),r[:,1].max(),np.median(r[:,1])),'periodicity %.1e'%abs(Z['th']-b.sg0*A['th']).max(),flush=True)
