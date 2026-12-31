"""Second multiplier near s=1: beta and grid independence, distance of its eigenvector to time translation (delta h = h_u at fixed r, here h_x*r-shift: delta h=(h_x scaled) plus the response of the metric: use fields()['v']), rates against s."""
from cases import *; from per import fields; from multiprocessing import Pool
def job(q):
    nm,d,X,bf=q; b=make(nm,X,d); a=b.amean(); be=bf*min(a/(1-a),1.); P=b.map(be,(1.,))[0]; z,V=np.linalg.eig(P); o=np.argsort(-abs(z)); o=[i for i in o if np.log(abs(z[i]))/b.H>a-be*(1-a)+.03][:3]
    s=slice_(b.S,0,1e-60); f=fields(s); v=CubicSpline(s['xi'],f['v']); m=(b.G.xi<5)&(b.G.xi>.1); W=v(b.G.xi,1)[m]; out=[]; wt=np.exp(-.5*b.G.xi[m])
    for i in o:
        u=(np.exp(-be*b.G.xi)*V[:,i])[m]; out.append('%.4f%+.3fi cos(translation) %.4f'%(np.log(abs(z[i]))/b.H,abs(np.angle(z[i]))/b.H,abs(np.vdot(u*wt,W*wt))/np.linalg.norm(u*wt)/np.linalg.norm(W*wt)))
    return '%-10s d=%.4f X=%g beta=%.2f <a>=%.4f 1-<a>=%.4f | '%(nm,d,X,be,a,1-a)+' ; '.join(out)
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(job,[('path %g'%s,d,X,bf) for s in (.9,.94,.95,.96,.97,.98,1.,1.02,1.05) for d,X,bf in ((.03,12.,.6),(.03,12.,.9),(.03,20.,.9),(.02,12.,.9),(.014,9.,.9))],1): print(r,flush=True)
