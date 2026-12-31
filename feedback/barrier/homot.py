"""chi = growth rate of the positive majorant of the test-field flow in L1 (upper bound for the test field). Circle |z|=exp(cH), c=1.05 chi.
For eps in [0,1]: number of multipliers of the flow L0+eps M outside; first entry and its angle; monotone growth of the top rate. D(z)=det(z-P)/det(z-P0) on the circle: winding, min|D|, Jensen sum against direct sum of (rate-c)H."""
from cases import *; from major import majorant; from multiprocessing import Pool
def job(q):
    nm,d,X=q
    try:
        b=make(nm,X,d)
        if not b.ok: return nm+' no interior'
        a,c0,_=Lam(b); chi=majorant(b,False,0.); c=1.05*chi; R=np.exp(c*b.H); be=.8*min(a/(1-a),1.); ep=np.linspace(0,1,21); Z=[np.linalg.eigvals(p) for p in b.map(be,ep)]
        cnt=[int((abs(z)>R).sum()) for z in Z]; top=[np.log(abs(z).max())/b.H for z in Z]; j=next((i for i,k in enumerate(cnt) if k),None); ang=None if j is None else np.angle(Z[j][np.argmax(abs(Z[j]))])/np.pi
        neg=max((-z[(abs(z.imag)<1e-9)&(z.real<0)].real).max(initial=0) for z in Z); cplx=max(np.log(abs(z[abs(z.imag)>1e-9]).max(initial=1e-9))/b.H for z in Z)
        ph=np.exp(2j*np.pi*np.arange(256)/256)*R; D=np.array([np.exp(np.log(u-Z[-1]).sum()-np.log(u-Z[0]).sum()) for u in ph]); wd=np.angle(np.roll(D,-1)/D).sum()/2/np.pi
        z=Z[-1][np.argsort(-abs(Z[-1]))][:3]; out=z[abs(z)>R]; l=np.log(abs(z))/b.H
        t=np.array(top); act=t[np.array(cnt)>0]
        fr=[]; 
        for k in range(24): q=b.co(b.t0+k*b.H/24); mu=q['m']/(1+q['m']); fr.append(((q['th']**2-3*mu)[1:]/np.maximum(q['th']**2+3*mu,1e-30)[1:]).min())
        return '%-14s d=%.3f <a>=%.4f <c0>/<a>=%.3f chi=%.4f chi/<a>=%.3f | rates %.4f %.4f; /chi %.2f %.2f | count over eps %s, entry eps %s angle %s pi, top rate monotone %s, largest neg real rate %.2f, largest complex rate/c %.2f | winding %.3f D(R)=%.3f min|D|=%.3f Jensen %.4f direct %.4f | min (th^2-3mu)/(th^2+3mu) %.2f'%(nm,d,a,c0/a,chi,chi/a,l[0],l[1],l[0]/chi,l[1]/chi,''.join(map(str,cnt)),None if j is None else '%.2f'%ep[j],None if ang is None else '%.2f'%ang,bool((np.diff(act)>0).all()),np.log(max(neg,1e-9))/b.H,cplx/c,wd,D[0].real,abs(D).min(),np.log(abs(D)).mean(),(np.log(abs(out))-c*b.H).sum(),min(fr))
    except Exception as e: return nm+' '+repr(e)[:100]
if __name__=='__main__':
    L=[(n,d,12.) for n in PATH[2:]+['path 1.1','path 1.15','path 1.2']+ROUGH for d in (.05,.03)]+[(n,.05,12.) for n in ['rough %d'%s for s in range(36) if 'rough %d'%s not in ROUGH]+['long %d %g %g'%(f,A,B) for f in (2,3,4,6) for A in (1.,1.4,1.8) for B in (0,.15)]]+[(n,.04,12.) for n in CSS]
    L=[('path 0.1',.05,60.),('path 0.2',.05,40.),('path 0.2',.08,40.),('rough 1',.05,40.),('css 0.05',.05,40.)]+L
    with Pool(7) as p:
        for r in p.imap(job,L,1): print(r,flush=True)
