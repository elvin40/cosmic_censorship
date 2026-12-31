"""Refined switch: n=0 lam=1 (two interior methods, two tolerances); n=1; the (al,lam) curve; critical exterior (periodic orbit)."""
import json,sys; from fsys import *; import hom
out=open('switch.jsonl','a')
def w(**k): out.write(json.dumps(k)+'\n'); out.flush(); print(k,flush=True)
if 'a' in sys.argv[1]:
    for tol in (1e-10,1e-12):
        r=brentq(lambda al:P0int(al,tol)-P0star(al,1.,tol),.066,.071,xtol=1e-12); w(n=0,lam=1,method='F-system shooting',tol=tol,al=r,k=1/r,P0=P0int(r,tol),b=P0int(r,tol)/(1-2*r))
    for ne,m in ((8,10),(10,14)):
        G=hom.Grid(ne,m); v0=hom.newton(G,hom.flat_start(G),0.,1.)
        for a in (.03,.06): v0=hom.newton(G,v0,a,1.)
        def h(al):
            v=hom.newton(G,v0,al,1.); return v[2*G.N-1]*(1-2*al)-P0star(al)
        r=brentq(h,.066,.071,xtol=1e-12); w(n=0,lam=1,method='collocation %dx%d'%(ne,m),al=r,k=1/r,P0=P0star(r))
if 'b' in sys.argv[1]:      # curve in (al,lam): follow lam at fixed al, bisect
    for ne,m in ((8,10),(12,12)):
        G=hom.Grid(ne,m); v0=hom.newton(G,hom.flat_start(G),0.,1.)
        for al in (.1,.15,.2,.25,.3,.35):
            try:
                v=v0.copy()
                for a in np.linspace(0,al,int(al/.02)+2)[1:]: v=hom.newton(G,v,a,1.)
                lam=1.; g=lambda v,lam:v[2*G.N-1]*(1-2*al*lam)-P0star(al,lam); hist=[]
                while g(v,lam)>0 and lam>.2: vp,lp=v,lam; lam-=.02; v=hom.newton(G,v,al,lam)
                lo,hi=lam,lp
                for _ in range(30):
                    mid=(lo+hi)/2; vm=hom.newton(G,v,al,mid)
                    if g(vm,mid)>0: hi=mid
                    else: lo,v=mid,vm
                N=G.N; F,gg,A,L=v[:4*N].reshape(4,N); x=-v[4*N]*(1-G.s); Ms=hom.pmats(G,v,al,lo); rr=hom.realroots(Ms,-1.2,8.,100)
                w(grid=[ne,m],al=al,lam=lo,m2r_C=2*al*lo,b=gg[-1],P0=gg[-1]*(1-2*al*lo),strain_max=float((al*gg**2).max()),rates=[float(z) for z in rr],wind=float(hom.winding(Ms,(-.15,8.,30.),150)[0]))
            except Exception as ex: w(grid=[ne,m],al=al,error=repr(ex)[:80])
