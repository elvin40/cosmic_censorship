"""All hypotheses of the theorem for one solution. usage: LAB=8 margins.py g beta w0 name:ref ..."""
from kern import *
def defect(o,beta,w0):
    """psi_2 (end of the trajectory) against psi_1 (start), in units of the cone: outer |drho|/w0, core |d(tau/m_i)|/(beta w0 q)"""
    s=o.c.sg0; xi=o.xi[0]; xs=np.r_[xi*np.linspace(0.01,1,400)**2,np.geomspace(xi,1,300)]; t0,m0=o.prof(0,xs); t1,m1=o.prof(o.n,xs); a=xs>=xi; do=abs(t0/m0-s*t1/m1)[a].max()/w0; c=~a; dc=(abs(t0/m0[399]-s*t1/m1[399])[c]/(Q0+(1-Q0)*xs[c]/xi)).max()/(beta*w0); return do,dc
def shiftdist(o):
    """V against the cone: sign changes of m[V] on [x_i,1]; largest |rho_V-rho*|"""
    a=np.arange(o.I[0],o.K); m,t=o.F['mV'][0,a],o.F['tV'][0,a]; return int((np.diff(np.sign(m))!=0).sum()),np.nanmax(abs(t/m-o.rho[0,a]))
if __name__=='__main__':
    g,beta,w0=(float(v) for v in sys.argv[1:4]); print('g %.2f label gamma %s beta %.2f w0 %.3f, core weight %.1f'%(g,LAB,beta,w0,Q0))
    for a in sys.argv[4:]:
        nm,ref=a.split(':'); o=G(nm,g,float(ref),START,gam=GAM); q=KR(o); n=o.n; F=o.F; row=np.arange(n+1); mm=min((F['m'][j,o.I[j]:]/F['m'][j,-1]).min() for j in range(n+1)); do,dc=defect(o,beta,w0); lamg=np.log(F['m'][n,-1]/F['m'][0,-1])/o.H+o.lam; s='%-6s n %d rays in the core %d | min m*/m*_C %.3f |'%(a,n,(o.I-o.lo).max()+1,mm)
        for fac in (1.,2.,3.):
            r=widths(o,q,w0,fac,beta=beta)
            s+=(' x%.0f: '%fac+('outer %.3f core %.3f'%(r['out']+do,r['cor']+dc) if r['ok'] else 'unbounded'))
            if fac==1: s+=' (return defect %.3f, %.3f; largest width %.1f; rate %.2f)'%(do,dc,r['mx'][:,0].max(),r['rate']-o.lam+lamg) if r['ok'] else ''
        k,dv=shiftdist(o); W=0
        for w in (.03,.05,.08,.1,.15,.2,.3,.5):
            r=widths(o,q,w,beta=beta); d2=defect(o,beta,w)
            if not (r['ok'] and r['out']+d2[0]<1 and r['cor']+d2[1]<1 and r['rate']-o.lam+lamg>1): break
            W=w
        print(s+' | closes up to w0=%.2f | V: %d sign changes of m, max distance %.3g'%(W,k,dv),flush=True)
