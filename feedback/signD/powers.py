"""n half periods, norm int gamma e^{beta xi} Theta^2 dx. G_n=log(s1 s2(P^n))/(2nH), T_n=log|P0^n|/(nH) (test field), D(z), D(-z), D_n(z^n)=prod_{w^n=1} D(wz) at c=1.01 max(G_n,T_n).
D = det(z-P)/det(z-P0) (same zeros and poles as det2(1-V_z), positive factor on the real axis). essential rate in the norm: a+(1-a)(1-beta)/2."""
from core import *; from multiprocessing import Pool
OUT=HERE+'/powers.jsonl'
def job(q):
    nm,X,d,Dl=q; b=make(nm,X,d); H=b.H; a=b.amean(); P0b,P=b.map(0.,(0.,1.)); be0=.8*min(a/(1-a),1); q0,q1=b.map(be0,(0.,1.)); z0,z1=np.linalg.eigvals(q0),np.linalg.eigvals(q1); z1=z1[np.argsort(-abs(z1))]
    r=np.log(abs(z1))/H; B=basis(b.G.xi,Dl,X-1.); lD=lambda z:(np.log(z-z1+0j).sum()-np.log(z-z0+0j).sum()); R=dict(name=nm,X=X,d=d,Dl=Dl,H=H,a=a,r1=r[0],arg1=float(np.angle(z1[0])),r2=r[1],r0=float(np.log(abs(z0).max())/H),res=[])
    for be in (0.,.6,.9):
        g=gram(b,b.t0,be); Ri=np.linalg.inv(np.linalg.qr(g@B)[1]); Y=B@Ri; Y0=Y.copy(); n=0; ess=a+(1-a)*(1-be)/2
        for n in range(1,17):
            Y=P@Y; Y0=P0b@Y0
            if n in (1,2,4,8,16):
                s=np.linalg.svd(g@Y,compute_uv=False); s0=np.linalg.svd(g@Y0,compute_uv=False)[0]; G=np.log(s[0]*s[1])/2/n/H; T=np.log(s0)/n/H; c=1.01*max(G,T); z=np.exp(c*H); o=dict(beta=be,n=n,ess=ess,G=G,T=T,c=c)
                f=lambda w:np.exp(lD(w)); o['D+']=float(f(z).real); o['D-']=float(f(-z).real); pr=sum(lD(z*np.exp(2j*np.pi*k/n)) for k in range(n)); o['Dn']=float(np.cos(pr.imag)*np.exp(min(pr.real,300))); R['res'].append(o)
    return R
if __name__=='__main__':
    N=['path %g'%s for s in (.3,.4,.5,.6,.7,.8,.9,.95,1.)]+ROUGH+CSS[1:]; done=set()
    if os.path.exists(OUT): done={(r['name'],r['d']) for r in map(json.loads,open(OUT))}
    J=[(n,22.,d,D) for d,D in ((.055,.1),(.04,.1)) for n in N if (n,d) not in done]
    with Pool(4) as p:
        for r in p.imap_unordered(job,J,1): open(OUT,'a').write(json.dumps(r)+'\n'); print(r['name'],r['d'],flush=True)
