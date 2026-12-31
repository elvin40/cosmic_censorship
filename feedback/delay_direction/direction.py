"""Tests 2.1 to 2.3. Usage: direction.py tag M"""
from delay import *
def fields(o,h,R):                                  # columns allowed. theta, zeta, mu, gb, phi, m on the nodes; r=x R
    X=o.x[:,None]; phi=o.A@h; b=o.B@h; g=np.exp(o.J@(X*b*b)); gb=o.A@g; dgb=o.B@g      # dgb = d gb/dx
    hb=(h[0]+o.J@(dgb*phi))/gb; mu=1-gb/g                                             # hb = d_u(r phi)/d_u r
    return dict(th=X*b,ze=hb-phi,mu=mu,gb=gb,phi=phi,m=mu*X*R/2,src=dgb*X*b/2,hb=hb,out=dgb*phi/2)
C,h,R,u,Tb,w,V,W,ix=modes(T0); v=V[:,ix[0]].real[:,None]; o=C.o
out=march(C,h,R,u,Tb+1.05*HE,D=v,store=2,trim=False)[1]; Tm=np.array([Tof(s) for s in out]); n=[i for i in range(len(out)) if Tm[i]<=Tm[0]+HE+1e-3]; Tm=Tm[n]
rec={k:[] for k in 'bg pt'.split()}; keys=('th','ze','mu','gb','phi','m','src','hb','out')
for i in n:
    uu,RR,hh,D=out[i]; d=D/abs(D).max()*1e-5; f0=fields(o,hh[:,None],RR);fp=fields(o,hh[:,None]+d,RR);fm=fields(o,hh[:,None]-d,RR); s=abs(D).max()/1e-5/2
    rec['bg'].append({k:f0[k][:,0] for k in keys}); rec['pt'].append({k:((fp[k]-fm[k])*s)[:,0] for k in keys})
rad=np.array([out[i][1] for i in n]); tau=np.exp(-Tm)
e=E(o,yy)
def surf(c):                                        # background and first-order mass fluxes per unit T through r=c(u*-u); c=None: the cone
    r=[];
    for i in range(len(n)):
        y=1.0 if c is None else c*tau[i]/rad[i]; q=E(o,np.array([y]))[0]; b={k:q@rec['bg'][i][k] for k in keys};p={k:q@rec['pt'][i][k] for k in keys}
        cc=b['gb']/2 if c is None else c; a=(1-b['mu'])/2; da=-p['mu']/2
        In=a*b['th']**2*(b['gb']/2-cc); Ou=a*b['ze']**2*b['gb']/2
        dIn=(da*b['th']**2+2*a*b['th']*p['th'])*(b['gb']/2-cc)+a*b['th']**2*p['gb']/2; dOu=(da*b['ze']**2+2*a*b['ze']*p['ze'])*b['gb']/2+a*b['ze']**2*p['gb']/2
        r.append((In*tau[i],Ou*tau[i],b['m'],dIn*tau[i],dOu*tau[i],p['m'],b['gb']/2,b['mu'],y,p['mu']))
    return np.array(r).T
I=lambda f:np.trapezoid(f,Tm)
print('## 2.1 mass budget over one half echo from peak mu to peak mu; masses in units of the mass at the start; 2.2 budget of the mode')
for c in (None,.2,.3,.45,.6,.8):
    In,Ou,m,dIn,dOu,dm,sp,mu,y,dmu=surf(c); a,b=I(In)/m[0],I(Ou)/m[0]
    print(' surface',('cone' if c is None else 'c=%.2f'%c),'r/rc %.2f..%.2f min local ray speed %.2f'%(y.min(),y.max(),sp.min()),'| in %.4f out %.4f end %.4f balance error %.1e | left outward / (start+in) %.4f, carried %.4f, out/in %s'%(a,b,m[-1]/m[0],1+a-b-m[-1]/m[0],b/(1+a),m[-1]/m[0]/(1+a),'%.3f'%(b/a) if a>1e-9 else '-'))
    s=np.sign(dm[0]); G=np.gradient(dm,Tm); bal=np.abs(G-(dIn-dOu))[3:-3].max()/np.abs(G).max()
    # envelope removed: weight exp(-(lam-1)T) makes every term periodic
    W0=np.exp(-(LAM-1)*(Tm-Tm[0]))/dm[0]; P=dm*W0; rate_in,rate_out=I(dIn*W0)/I(P),-I(dOu*W0)/I(P)
    print('    mode: dm*e^-(lam-1)T min %.2f max %.2f of start; balance error %.1e; growth of dm: from more inflow %.3f, from less outflow %.3f, sum %.3f (lam-1=%.3f); time fraction with less outflow %.2f; relative change of out/in per unit dmu(peak): see text'%(P.min(),P.max(),bal,rate_in,rate_out,rate_in+rate_out,LAM-1,(dOu*s<0).mean()))
print('## 2.2 outgoing share = int (1-mu) zeta^2 / int (1-mu)(zeta^2+theta^2) over 0<r<r_cone; for the mode with d zeta, d theta. Second pair: only r/rc<0.5')
sh=[]
for i in range(len(n)):
    q=[]
    for ymax in (1.,.5):
        yq=np.linspace(0,ymax,300); eq=E(o,yq); a=eq@(1-rec['bg'][i]['mu'])
        for k in ('bg','pt'): z2=((eq@rec[k][i]['ze'])**2*a).mean();t2=((eq@rec[k][i]['th'])**2*a).mean(); q.append(z2/(z2+t2))
    sh.append(q)
sh=np.array(sh); print('  mean over half echo: background %.3f mode %.3f | r/rc<0.5: background %.3f mode %.3f ; range of the mode %.3f..%.3f, background %.3f..%.3f'%(*[I(sh[:,k])/HE for k in range(4)],sh[:,1].min(),sh[:,1].max(),sh[:,0].min(),sh[:,0].max()))
print('  scatter source along ingoing rays |dh/dT| = (u*-u)(d_r gb)theta/2, for background and mode'); print('  phase  r/rc of: max mu, max source(bg), max source(mode), max mu/(1-mu)/r | out share bg, mode | source max bg, mode/max|dh|')
L=[]
for i in range(len(n)):
    B0,P0=rec['bg'][i],rec['pt'][i]; k=tau[i]/rad[i]; q=[e@B0['mu'],abs(e@B0['src'])*k,abs(e@P0['src'])*k,abs(e@(B0['gb']*0+(o.B@np.exp(o.J@(B0['th']**2/np.maximum(o.x,1e-300))))))]
    L.append((((Tm[i]-Tm[0])/HE),*[yy[a.argmax()] for a in q],sh[i,0],sh[i,1],q[1].max(),q[2].max()/abs(e@out[n[i]][3][:,0]).max(),q[0].max()))
L=np.array(L)
for f in np.arange(0,1,.0833): print('  %.2f  %.2f %.2f %.2f %.2f | %.3f %.3f | %.3f %.3f  mu %.3f'%tuple(L[np.argmin(abs(L[:,0]-f))]))
a,b=L[:,7].argmax(),L[:,8].argmax(); print('  strongest in spacetime: background phase %.3f r/rc %.3f; mode (relative to max|dh|) phase %.3f r/rc %.3f; mu peak phase 0 r/rc %.3f'%(L[a,0],L[a,2],L[b,0],L[b,3],L[0,1])); print('  mean |separation| from max mu: bg source %.3f, mode source %.3f'%(np.abs(L[:,2]-L[:,1]).mean(),np.abs(L[:,3]-L[:,1]).mean()))
print('## 2.3 leading rates when terms of the linear equation are multiplied: ray = dgb h\'/2, scatter = (g-gb)dtheta/(2r), geom = (dg-dgb)theta/(2r)')
def rate(eps,k=3):
    P=hmap(B,S,T0,M,eps=eps)[0]; w=np.linalg.eigvals(P); w=w[np.argsort(-abs(w))][:k]; return np.log(abs(w))/HE,w
r0=rate((1,1,1))[0][0]; tot=0
for nme,q in (('ray',0),('scatter',1),('geom',2)):
    f=lambda x:tuple(x if k==q else 1. for k in range(3)); d=(rate(f(1.02))[0][0]-rate(f(.98))[0][0])/.04; tot+=d
    print('  %-8s d rate/d factor at 1: %.3f |'%(nme,d),' '.join('x%.2f: %.3f'%(x,rate(f(x))[0][0]) for x in (0,.25,.5,.75,.9,1,1.1)))
print('  sum of the three derivatives %.3f, rate %.3f'%(tot,r0))
for nme,ep in (('test field on the fixed background (0,1,0)',(0,1,0)),('no perturbed ray, no scatter (0,0,1)',(0,0,1)),('ray only (1,0,0)',(1,0,0)),('geometry terms only (1,0,1)',(1,0,1)),('transport only (0,0,0)',(0,0,0)),('all three x0.5',(.5,.5,.5)),('all three x0.9',(.9,.9,.9))): r,w=rate(ep,4); print('  %-45s'%nme,np.round(r,3),np.round(w,3))
