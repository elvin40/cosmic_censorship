"""One JSON line per background and resolution (skip if done). c0=1.02 max(C_E,(1+<a>)/2, 1-<a> if <a>>1/3): the smallest c at which BARRIER.md 3.3 can be used without G."""
from core import *; from multiprocessing import Pool
OUT=HERE+'/survey.jsonl'
def four(A,v,c,kind):
    """splitting of the forcing space along the explicit vector e=F_u: g=<e,Ve>, tau=|Ve-ge|, sigma=|V* e - g e|, p=|V on e-perp, compressed|"""
    F,MU=v.trial(c,kind); f=v.white(F); nf=np.linalg.norm(f); f=f/nf; mu=v.white(MU)/nf; g=f@mu; tau=np.linalg.norm(mu-g*f); x=v.coef(f); x/=np.linalg.norm(x)
    r=f@A; sig=np.linalg.norm(r-(r@x)*x); B=A-np.outer(f,r); B=B-np.outer(B@x,x); p=np.linalg.norm(B,2); d=(g-p)**2-4*sig*tau
    return dict(g=g,tau=tau,sigma=sig,p=p,disc=d,lam=(g+p+np.sqrt(d))/2 if d>0 and g>p else None,comp=(g+p-np.sqrt(d))/2 if d>0 and g>p else None)
def job(q):
    nm,d,Dl=q; b=make(nm,10.,d); H=b.H; a=b.amean(); ce,cs=CE(b); P0b,P=b.map(.8*min(a/(1-a),1),(0.,1.)); z=np.linalg.eigvals(P); z=z[np.argsort(-abs(z))]; lr=np.log(abs(z))/H
    sup=max(b.co(b.t0+k*H/24)['m'].max() for k in range(24)); th=max(abs(b.co(b.t0+k*H/24)['th']).max() for k in range(24)); wm=max(abs(b.wt(b.t0+k*H/24)).max() for k in range(24))
    v=V(b,0.,Dl); g=v.g[0]; Pz=b.map(0.,(1.,))[0]; Y=Pz@v.B; s=np.linalg.svd(np.linalg.solve(v.R[0].T,(g@Y).T),compute_uv=False); G=np.log(s[0]*s[1])/2/H; Y=Pz@Y; s=np.linalg.svd(np.linalg.solve(v.R[0].T,(g@Y).T),compute_uv=False); G2=np.log(s[0]*s[1])/4/H
    c0=1.02*max(ce,(1+a)/2,1-a if a>1/3 else 0); R=dict(name=nm,d=d,Dl=Dl,H=H,a=a,supmu=sup/(1+sup),supth=th,supw=wm,CE=ce,CEsup=cs,r1=lr[0],r1im=float(np.angle(z[0])),r2=lr[1],r2im=float(np.angle(z[1])),G=G,G2=G2,c0=c0)
    for tag,c in (('c0',c0),('G',1.01*G)):
        if c<ce: R[tag]=None; continue
        A=v.mat(c); k=np.linalg.eigvals(v.square(A)); k=k[np.argsort(-abs(k))]; sv=np.linalg.svd(A,compute_uv=False); zz=np.exp(c*H); real=k[abs(k.imag)<1e-9].real
        R[tag]=dict(c=c,kappa=[[x.real,x.imag] for x in k[:6]],nreal=int((real>1).sum()),sv=list(sv[:5]),HS=float((sv**2).sum()),count=int(((z.real>zz)&(abs(z.imag)<1e-9)).sum()),h=four(A,v,c,'h'),D=four(A,v,c,'D'))
    return R
if __name__=='__main__':
    N=['path %g'%s for s in (.3,.4,.5,.6,.7,.8,.9,.95,1.)]+ROUGH+CSS[1:]+['css %.10f'%K for K in (.8093510178,.8395110413,.8615061528)]; done=set()
    if os.path.exists(OUT): done={(r['name'],r['d']) for r in map(json.loads,open(OUT))}
    J=[(n,d,D) for d,D in ((.05,.13),(.035,.1)) for n in N if (n,d) not in done]
    with Pool(4) as p:
        for r in p.imap_unordered(job,J,1): open(OUT,'a').write(json.dumps(r)+'\n'); print(r['name'],r['d'],flush=True)
