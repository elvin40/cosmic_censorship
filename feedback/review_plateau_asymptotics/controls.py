"""Task 2. usage: [WARP= AMP= KER=] controls.py NAME : changed backgrounds with and without the quotient.   controls.py NAME wrong : true background, formulas with wrong coefficients.   controls.py NAME random : axis L0 or true adjoint tilted by smooth random directions of given angle."""
from chainlib import *; nm=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else ''; sn=lambda a,c:np.sqrt(max(0,1-(un(a)@un(c))**2)); N=NG[nm]
def line(s,S,lab,tr=None,axes=('L0','R0')):
    for a in axes:
        U=s.aL if a=='L0' else s.aR; G,b,th=chain(s,S,U); q=''
        if tr: e=[sn(U[k],fn(s.fr[k],tr[1][k]) if a=='L0' else s.fr[k].ax(tr[0][k])) for k in s.ks]; q='| sin(axis, true leading vector) at the nodes: '+' '.join('%.2f'%x for x in e[::6])+' largest %.2f'%max(e)
        print('%s %s axis %s: 0.40 -> %.3f (min %.3f) -> %.3f threshold %.3f | %s %s'%(nm,lab,a,G[-1],G.min(),b,th,' '.join('%.2f'%x for x in G[::4]),q),flush=True)
if mode=='':
    try: s=Sol(nm); s.prep()
    except Exception as e: print(nm,TAG,'formulas not defined:',type(e).__name__,e); sys.exit()
    S=segs(s.b,nm,N); print(nm,'background',TAG,'plateau tau %.2f..%.2f length %.2f H, largest plateau defect %.3f, g %s'%(s.t[0],s.t[-1],s.S[-1]/s.H,s.defect,np.round(np.interp(np.linspace(.1,.9,5),s.S/s.S[-1],s.g),3)),flush=True)
    for quot in (True,False):
        try: prepare(s,quot=quot)
        except Exception as e: print('no cones:',type(e).__name__,e); break
        if hasattr(s,'PW'): del s.PW
        tr=true(s,S); f=s.f; d=max([sn(s.fr[k+1].r*(S[k]@f[k]['Vx']),s.fr[k+1].r*f[k+1]['Vx']) for k in s.ks[:-1]]); line(s,S,'%s quotient %s rate %.3f, sin of the transport error of V_x %.2f,'%(TAG,quot,tr[2],d),tr)
elif mode=='wrong':
    S=segs(load(nm,N),nm,N)
    for lab,gm,gp in (('exact g',None,None),('g+0.05',lambda G,x:G+.05,None),('g+0.1',lambda G,x:G+.1,None),('g-0.05',lambda G,x:G-.05,None),('g-0.1',lambda G,x:np.maximum(G-.1,.05),None),('constant g=0.35, dg/ds=-0.5/H',lambda G,x:0*G+.35,lambda s:0*s.S-.5/s.H),('linear g .6 to .15',lambda G,x:.6-.45*x/x[-1],lambda s:0*s.S-.45/s.S[-1]),('dg/ds times 3',None,lambda s:3*s.gp),('dg/ds = -0.15/H',None,lambda s:0*s.gp-.15/s.H)):
        s=Sol(nm); g=s.g.copy(); s.prep(gmod=(lambda x:gm(g,x)) if gm else None,gpmod=gp); prepare(s); tr=true(s,S); line(s,S,lab,tr)
else:
    S=segs(load(nm,N),nm,N); s=prepare(Sol(nm).prep()); R,L,_=true(s,S); rng=np.random.default_rng(3); nodes=s.ks
    def rnd(k,c): X=s.f[k]['x']/s.f[k]['rc']; v=np.arcsinh(X)/np.arcsinh(1/s.f[k]['rc']); return s.fr[k].ax(s.aL[k]/np.maximum(s.fr[k].r,1e-300)*sum(c[j]*np.cos(np.pi*j*v) for j in range(6)))
    for base in ('true','L0'):
        for al in (.15,.25,.35,.5,.7):
            for how in ('fixed direction','new direction at each node'):
                o=[]
                for t in range(4):
                    c=rng.normal(size=6); U={}
                    for k in nodes:
                        u=fn(s.fr[k],L[k]) if base=='true' else s.aL[k]; c=rng.normal(size=6) if how[0]=='n' else c; r=rnd(k,c); r=un(r-u*(u@r)); U[k]=un(np.sqrt(1-al*al)*u+al*r)
                    G,b,_=chain(s,S,U); o.append((G[-1],b))
                o=np.array(o); print('%s axis %s tilted by sin=%.2f, %s: closes in %d of 4; at the last node %s'%(nm,base,al,how,(o[:,1]>.4).sum(),np.round(np.sort(o[:,0]),2)),flush=True)
