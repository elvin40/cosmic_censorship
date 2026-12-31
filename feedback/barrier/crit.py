"""Criterion of BARRIER.md 1.6. (a) G_m = log(s1 s2 of P^m)/(2 m H) in the energy int q gamma Theta^2 dx, q=1 and q=e^{0.6 xi}, m=1,2,4 half periods (self-similar: H=1). (b) real eigenvalues kappa>1 of V at c=1.01 G_1, and D(R) sign."""
from two import *; from volt import setup,kap
def job(q):
    nm,d,Dl=q; b=make(nm,10.,d); x,e,xi=b.x,b.e,b.G.xi; T=x[:,None]*b.E1; V=basis(xi,Dl,8.); a=b.amean(); be=.8*min(a/(1-a),1); P0b,Pb=b.map(be,(0.,1.)); P=b.map(0.,(1.,))[0]; z=np.linalg.eigvals(Pb); z=z[np.argsort(-abs(z))]; r=np.log(abs(z[:2]))/b.H; o=''
    for k in (0.,.6):
        g=np.sqrt(np.abs(b.C[-1]*e)*b.co(b.t0)['gam']*np.exp(k*xi))[:,None]*T; R=np.linalg.qr(g@V)[1]; Y=V; G=[]
        for m in range(1,5):
            Y=P@Y
            if m!=3: s=np.linalg.svd(np.linalg.solve(R.T,(g@Y).T),compute_uv=False); G.append(np.log(s[0]*s[1])/2/m/b.H)
        o+=' q=e^{%.1fxi}: %s;'%(k,np.round(G,3))
        if k==0: c=1.01*G[0]
    Rr=np.exp(c*b.H); D=np.exp(np.log(Rr-z+0j).sum()-np.log(Rr-np.linalg.eigvals(P0b)+0j).sum()).real; w=kap(setup(b,be),Rr,4)
    return '%-13s d=%.2f rates %.3f %.3f | G_m, m=1,2,4:%s | c=%.3f kappa %s D(R)=%.3f'%(nm,d,*r,o,c,np.round(w,3),D)
if __name__=='__main__':
    with Pool(6) as p:
        for r in p.imap(job,[(n,d,D) for n in ['path %g'%s for s in (.4,.6,.7,.8,.9,.95,1.)]+['rough 8','rough 11','rough 16','rough 20','rough 22','rough 35','rough 32','long 3 1.8 0','long 4 1.8 0','css 0.3333333333','css 0.57613','css 0.69688','css 0.76559'] for d,D in ((.05,.2),(.03,.1))],1): print(r,flush=True)
