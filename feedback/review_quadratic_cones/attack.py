"""Half-period test with the stated weight (2,-2,1,1) and constants. W by direct eigenvalues of Q(S.)-mu Q in two data spaces: smooth splines, and all grid functions. mu is NOT restricted to the ray bound; the ray factor is printed separately
(sup over rays of exp int j, own integration of the ray equation, and its value on x=1).
Attack: data on the boundary of the cone, p=c u+sqrt(1-c^2) w, w in a given family; printed: smallest cos^2 of the image with the axis (must exceed c^2), and smallest [Q(Sp)-mu Q(p)]/(mu c2 |p|^2) at mu=e^{(lam1+lam2)H}.
usage: attack.py NAME N"""
import sys; from angles import *; from scipy.integrate import solve_ivp
C2=(.1,.15,.2,.25,.3,.4,.5); lam=None
def W(U,S1,u,c2,l1):
    lm=np.linspace(0,2*l1+1,60); g=lambda y:invar(U,S1,u,c2,[np.exp(y)])[0]; v=np.array([g(y) for y in lm]); 
    if not (v>0).any(): return np.nan,np.nan
    i=np.where(v>0)[0]; e=[]
    for a,c in ((i[0]-1,i[0]),(i[-1]+1,i[-1])):
        lo,hi=lm[max(a,0)] if a<60 else lm[-1],lm[c]
        for _ in range(12): z=(lo+hi)/2; lo,hi=(lo,z) if g(z)>0 else (z,hi)
        e.append(hi)
    return (e[1]-e[0])/2,e[1]/2/H
def rayfac(sig0):
    """max over starting points of int_0^H j dt along the ray (norm factor of narrow data), with the starting point; and the value on x=1"""
    n=160; F=[b.bg(sig0+i/n) for i in range(n+1)]
    def j(f,x):
        X=x/f['rc']; D0=4/(1+X*X); B=np.interp(x,f['x'],f['B']); a=np.interp(x,f['x'],f['a']); one=np.maximum(1-x,1e-9); return 1.5*a*B/x-.5+.5*(-f['rcd']/f['rc']*D0-(B-x)*(D0-2)/x+(B-x)/one),B-x
    x=1-np.r_[np.exp(np.linspace(np.log(3e-3),-16,400))[::-1],np.linspace(.004,.995,900)]; I=np.zeros(len(x)); dead=np.zeros(len(x),bool); dt=H/n
    for i in range(n):
        for h in range(4):
            j1,v=j(F[i],x); y=np.maximum(x-dt/8*v,1e-6); j2,v2=j(F[min(i+(h>1),n)],y); I=np.where(dead,I,I+dt/4*j2); x=x-dt/4*v2; dead|=x<2e-4; x=np.maximum(x,1e-5)
    I[dead]=-np.inf; return I.max(),I[0]
if __name__=='__main__':
    m=min(120,N//5); Bs=basis(m); full=np.eye(N)[:,1:-1].copy(); full[0]=full[1]; full[-1]=full[-2]
    # shift: evolve V_x over single segments
    d=[]; g=[]
    for k in range(K):
        f,f2=b.bg(ph[k]),b.bg(ph[(k+1)%K]); r,e=frame(f2,q); y=r*(SS[k]@f['Vx']); d.append(np.linalg.norm(y-e*(e@y))/np.linalg.norm(y)); g.append(np.log(np.linalg.norm(y)/np.linalg.norm(r*f2['Vx'])))
    kap=np.mean([b.bg(i/200)['a'][-1] for i in range(200)]); B=np.log(b.per(b.B0,0)); print(nm,'N',N,'shift V_x over single segments: largest defect of proportionality %.1e; total rate of V_x in the label of the center %.4f (must be 1)'%(max(d),sum(g)/H),'| kappa %.4f'%kap,flush=True)
    for ta in TAU+(-1.,-1.5):
        k=int(np.argmin(abs(((ph-b.smin-ta/H+.5)%1)-.5))); t=((ph[k]-b.smin+.5)%1-.5)*H; f=b.bg(ph[k]); r,e=frame(f,q); P=halfmap(k); u0=(lambda y:y/np.linalg.norm(y))((lambda y:y-e*(e@y))(r*f['hx'])); U,S1=compress(P,r,e,Bs,1e-3); u=u0; o=np.sort(abs(np.linalg.eigvals(U.T@S1)))[::-1]; l1=np.log(o[0]); Uf,Sf=compress(P,r,e,full)
        w1=[W(U,S1,u,c,l1) for c in C2]; w2=[W(Uf,Sf,u,c,l1) for c in (.1,.25,.5)]; I,Ic=rayfac(ph[k])
        print('%s tau %+.2f W smooth(%d) for c2 in %s: %s | all grid functions c2 .1 .25 .5: %s | rate>= at .25 %.2f | narrow data: rate sup over rays %.2f, on x=1 %.2f (kappa)'%(nm,t,m,C2,' '.join('%5.2f'%x[0] for x in w1),' '.join('%5.2f'%x[0] for x in w2),w1[3][1],I/H,Ic/H),flush=True)
        # attack at c2=.25
        if ta in (.25,.5,.75,0.,-1.):
            x=f['x']; X=x/f['rc']; mu=o[0]*o[1]; c2=.25; pr=lambda Y:Y-np.outer(e,e@Y); fam={}
            bump=lambda y0,wd,y:np.exp(-((y-y0)/wd)**2)
            fam['narrow in log x']=np.array([bump(y0,.06,np.log(x+1e-9)) for y0 in np.linspace(np.log(.05*f['rc']),-.02,60)]).T; fam['core']=np.array([bump(y0,wd,X)*X**p for y0 in np.linspace(0,3,16) for wd in (.2,.6) for p in (0,1)]).T
            fam['near x=1']=np.array([bump(np.log(dd),.5,np.log(1-x+1e-9)) for dd in np.exp(np.linspace(np.log(3e-4),-1,30))]).T; E2=f['Sx']; fam['near the exact solution of rate 0']=np.c_[E2,E2+.1*f['hx'],E2-.1*f['hx'],E2+.3*f['hx'],E2-.3*f['hx']]; fam['h_xx, theta_x, x-powers']=np.c_[x*(b.Dp@f['hx'])/f['xs'],(b.Dp@f['th'])/f['xs'],x,x**2,1/(1+X),1/(1+X)**2,1/(1+X)**4]
            out=[]
            for nme,Y in fam.items():
                Z=pr(r[:,None]*Y); al=u@Z; Z=Z-np.outer(u,al); nz=np.linalg.norm(Z,axis=0); Y1=Y-np.outer(f['hx'],al)/np.linalg.norm((lambda y:y-e*(e@y))(r*f['hx'])); Y1=Y1/nz; hx1=f['hx']/np.linalg.norm((lambda y:y-e*(e@y))(r*f['hx'])); best=[]
                for s_ in (1,-1):
                    p=np.sqrt(c2)*hx1[:,None]+s_*np.sqrt(1-c2)*Y1; z0=pr(r[:,None]*p); z=pr(r[:,None]*(P@p)); best.append(((u@z)**2/(z*z).sum(0)).min())
                p=Y1; z0=pr(r[:,None]*p); z=pr(r[:,None]*(P@p)); out.append('%s %.3f'%(nme,min(best)))
            print('      attack c2=.25, smallest cos^2 of the image: '+' ; '.join(out),flush=True)
