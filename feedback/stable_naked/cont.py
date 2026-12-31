"""Pseudo-arclength continuation in lam (fixed al) of the self-similar solution n=0 (or n=1). cont.py AL [n] [Xmax]. One line per accepted point in cont_n_AL.jsonl; state in pts/. Resumable."""
from hom import *; import shutil
al=float(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 0; Xmax=float(sys.argv[3]) if len(sys.argv)>3 else 150.
tag='%d_%g'%(n,al); out='cont_%s.jsonl'%tag; st='pts/%s.npz'%tag
size=lambda X:Grid(max(8,int(np.ceil(X/1.6))),12)
def begin():
    if n==0: G=size(10.); return G,newton(G,flat_start(G),0.,1.)
    f=lambda r,y:[y[1],-2*y[1]/r+np.sin(2*y[0])/(r*r*(1-r*r))]; e=1e-5
    from scipy.optimize import brentq
    sol=lambda a:solve_ivp(f,[e/a,1-1e-6],[e,a],rtol=1e-12,atol=1e-14,dense_output=True); a=brentq(lambda a:sol(a).y[0,-1]-np.pi/2,15,30,xtol=1e-11); q=sol(a); X=-np.log(EPS/a); G=size(X); x=-X*(1-G.s); r=np.minimum(np.exp(x),1-1e-6); Y=q.sol(r); return G,newton(G,np.r_[Y[0],r*Y[1],0*r+1,x,X],0.,1.)
def report(G,v,al,lam,full):
    N=G.N; b=v[2*N-1]; be=2*al*lam; w,A=np.exp(v[3*N:4*N]),v[2*N:3*N]; F,g=v[:N],v[N:2*N]; e=exterior(b,al,lam); Q=np.r_[g,0]
    cons=abs(1-A-be*np.sin(F)**2+al*A*g*g*(1-w*w)-0)          # momentum constraint, not imposed
    o=dict(al=al,lam=lam,ell=el(lam),lamstar=1/(8+2*al),X=v[-1],lnslope=v[-1]*el(lam)+np.log(EPS),b=b,FC=F[-1]-np.pi/2,AC=A[-1],cons=cons.max(),ext=e[0],xend=e[1],Aext=e[2],ne=G.ne,Fmax=F.max())
    if full:
        Ms=pmats(G,v,al,lam); w,j=winding(Ms,(-.2,8.,30.),120); o.update(wind=w,jump=j,N=round(w)-1,rates=realroots(Ms,-1.2,8.,80))
    return {k:(float(x) if isinstance(x,(float,np.floating)) else x) for k,x in o.items()}
def main():
    if os.path.exists(st): d=np.load(st); G=Grid(int(d['ne']),12); v,lam,t,ds,k=d['v'],float(d['lam']),d['t'],float(d['ds']),int(d['k'])
    else:
        G,v=begin()
        for a in np.linspace(0,al,max(2,int(al/.02)+1))[1:] if al>0 else []: v=newton(G,v,a,1.)
        lam,t,ds,k=1.,None,.05,0
        open(out,'a').write(json.dumps(report(G,v,al,lam,True))+'\n')
    while v[-1]<Xmax and lam>1e-3 and lam<1.5 and k<400:
        g2=size(v[-1])
        if g2.ne>G.ne or g2.ne<.7*G.ne:
            sgn=None if t is None else t[-1]; dX=None if t is None else t[-2]; v=newton(g2,regrid(G,v,g2),al,lam); G=g2; tt=(dX,sgn) if t is not None else None; t=None
        else: tt=(t[-2],t[-1]) if t is not None else None
        # metric: X scaled by 1/5, lam by 5, fields rms
        W=np.r_[np.full(4*G.N,1/np.sqrt(G.N)*.3),.2/ (1+v[-1]/20),5.]
        R,J,Jl=system(G,v,al,lam); q=np.r_[np.linalg.solve(J,-Jl[:,0]),1.]; q/=np.linalg.norm(W*q); s=1. if (tt is None and q[-1]<0) or (tt is not None and tt[0]*q[-2]*(.04)+25*tt[1]*q[-1]>0) else -1.; t=s*q
        ok=False
        while ds>1e-5:
            u=np.r_[v,lam]+ds*t; p=u.copy()
            for i in range(12):
                R,J,Jl=system(G,u[:-1],al,u[-1]); M=np.block([[J,Jl[:,:1]],[(W*W*t)[None]]]); d=np.linalg.solve(M,-np.r_[R,(W*W*t)@(u-p)]); u=u+d; nd=abs(W*d).max()
                if not np.isfinite(nd) or nd>5*ds and i>0: break
                if abs(d).max()<1e-9: ok=True; break
            if ok: break
            ds/=2
        if not ok: print('step fails at',lam,v[-1]); break
        v,lam=u[:-1],float(u[-1]); k+=1; ds=min(ds*(1.4 if i<=4 else 1. if i<=6 else .6),.12)
        o=report(G,v,al,lam,k%4==0); o['tlam']=float(t[-1]); open(out,'a').write(json.dumps(o)+'\n'); np.savez(st,ne=G.ne,v=v,lam=lam,t=t,ds=ds,k=k)
        if k%4==0: print('%3d lam %.6f (lam* %.6f) X %.2f b %.5f A_C %.4f cons %.0e %s N %d wind %.4f rates %s'%(k,lam,o['lamstar'],v[-1],o['b'],o['AC'],o['cons'],o['ext'],o['N'],o['wind'],np.round(o['rates'],4)),flush=True)
main()
