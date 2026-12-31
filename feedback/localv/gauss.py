"""Data: theta = x*core(r)*cut(r) + B*exp(-(log(r/c)/s)^2), chi = x*core*cut + db*B*exp(..); core=r^2/(r^2+eps^2), cut = A^2/(r^2+A^2); phi = int theta dr/r exact (erf); h=phi+theta.
First-cone optimization of (V) over (B<=Bm, s, db), then evolution at two grids."""
from prof import *;from scipy.special import erf;from ev import fields,quant
def pieces(v,p):
    a=v*v/(v*v+p['eps']**2)*p['A']**2/(v*v+p['A']**2);l=np.log(np.maximum(v,1e-300)/p['c'])/p['s'];b=np.exp(-l*l)
    sl=.5*p['A']**2/(p['A']**2-p['eps']**2)*(np.log1p((v/p['eps'])**2)-np.log1p((v/p['A'])**2));return a,b,sl+a,p['s']*np.sqrt(np.pi)/2*(1+erf(l))+b
def first_(p,N=1201,full=False):
    v,vp=grid2(N,p['eps']);a,b,_,_=pieces(v,p);r=firstrel(p['x']*a+p['B']*b,p['x']*a+p['db']*p['B']*b,v,vp,full);return (v,)+r if full else r
def evolve(p,N,store=1):
    v,vp=grid2(N,p['eps']);_,_,ha,hb=pieces(v,p);H=np.array([p['x']*ha+p['B']*hb,p['x']*ha+p['db']*p['B']*hb,0*v]);A,E,C,T,last,n=go(v,vp,H,store=store,jump=1e9);return v,vp,A,E,C,last==N-1
sg=lambda t:1/(1+np.exp(-t))
def best(x,al,Bm,c=np.exp(-3.5),A=np.exp(-7.)):
    eps=A*np.exp(-al/x**2);P=lambda z:dict(x=x,B=Bm*sg(z[0]),s=np.exp(z[1]),db=z[2]*10,eps=eps,A=A,c=c)
    r=min((minimize(lambda z:first_(P(z)),z0,method='Nelder-Mead',options=dict(maxiter=250)) for z0 in ([2.,np.log(.35),-1.5],[1.,np.log(.6),-3.])),key=lambda r:r.fun);return r.fun,P(r.x)
if __name__=='__main__':
    for x,al,Bm in ((.8,40,.9),(.7,40,.7),(.8,80,.9),(.8,80,.6)):
        f,p=best(x,al,Bm);print('first cone rel %.5f'%f,{k:float('%.5g'%t) for k,t in p.items()},flush=True)
        for N in (601,1201):
            v,vp,Ar,E,C,ok=evolve(p,N);w,S=fields(Ar[:,0],vp);rel,G,Gn=quant(w,S,v);k=np.unravel_index(np.nanargmin(rel),rel.shape)
            print('  N',N,'arrive',ok,'max|c| %.1e'%np.nanmax(C[:,8]),'max mu %.3f'%np.nanmax(C[:,4]),'min rel %.5f'%np.nanmin(rel),'at y/eps %.2g'%(v[2*k[0]]/p['eps']),'v %.3g'%v[k[1]],'min G %.4f'%np.nanmin(G),'min Gn %.5f'%np.nanmin(Gn),flush=True)
