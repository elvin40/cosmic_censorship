"""Moving Lorentz cones Q_t(p)=l_t(p)^2-gamma(t) N_t(p), N_t = weighted L^2 norm of p=d_x(delta h) modulo V_x.
Instant condition: dQ/dt >= 2 s Q + delta*gamma*N for some s=s(t). For fixed (l,N) it is y'=(log gamma)' <= M(t,y)-delta, so the largest solution decides; it is iterated over half periods.
usage: cone.py name l a0 a1 g be e"""
from forms import *
def lam(b,f,kind,w):
    """density of the functional l on the nodes x>0"""
    x=b.x[1:]; o=b.o; k=kind.split(':')
    if k[0]=='amp': return w*f['hx'][1:]
    if k[0]=='dth': return w*(o.D@f['th'])[1:]
    J=o.I@(2*f['th']*f['B']*b.xi)
    if k[0]=='m':                                            # m at x=1 (k[1]=1) or at c*rho_c
        c=float(k[1]); X=1. if c==0 else min(1.,c*f['rc']); JX=o.ev(X)[0]@J if X<1 else J[-1]; BX=o.ev(X)[0]@f['B'] if X<1 else 1.; return np.where(b.x<X,b.x*(JX-J)/(X*BX),0)[1:]
    if k[0]=='b':                                            # int_0^1(1+a)m dy/y
        q=(1+f['a'])*b.xi**2/f['B']; q[0]=0; P=o.I@(q*J); R=o.I@np.r_[0,q[1:]]; return (b.x*((P[-1]-P)-J*(R[-1]-R)))[1:]
def prep(b,kind,q,quot=True,n=None):
    """per time: eigenvalues of the symmetric part modulo E, components of u=l/|l| and of its evolution"""
    n=n or b.n; o=b.o; x=b.x[1:]; g=b.Q[1:]; out=[]; L=[]
    for i in range(n):
        s=i/n; f=b.f(s); w,wt,wx=weight(b,f,q); B,a,W=(f[k][1:] for k in ('B','a','W')); j=1.5*a*W-.5+.5*(wt-(B-x)*np.where(w>0,wx,0)); r=np.sqrt(g*w); K=f['K'][1:,1:]*(r[:,None]/np.where(r>0,r,np.inf)); A=(K+K.T)/2; A[np.arange(len(x)),np.arange(len(x))]+=j
        l=lam(b,f,kind,w); e=1e-3; lt=0
        for c,m in ((8,1),(-8,-1),(-1,2),(1,-2)):
            f1=b.f(s+m*e); w1=weight(b,f1,q)[0]; sg=b.sg if (s+m*e>=1 or s+m*e<0) else 1.   # all functionals are odd in h
            lt=lt+c*sg*lam(b,f1,kind,w1)/(12*e*b.H)
        dl=lt-(o.D@((f['B']-b.x)*np.r_[0,l]))[1:]+(2*a*W-1)*l+((g*l)@f['K'][1:,1:])/g; z0=w<=0; w=np.where(z0,1.,w); r=np.where(z0,0,np.sqrt(g*w)); lz=np.sqrt(g/w)*l*~z0; dz=np.sqrt(g/w)*dl*~z0
        if quot:
            ez=r*f['Vx'][1:]; ez/=np.linalg.norm(ez); Ae=A@ez; le=lz@ez; dz=dz-2*le*Ae; lz=lz-le*ez; dz=dz-(dz@ez)*ez; A=A-np.outer(Ae,ez)-np.outer(ez,Ae)+(ez@Ae)*np.outer(ez,ez)-1e4*np.outer(ez,ez)
        Lm,U=np.linalg.eigh(A); nl=np.linalg.norm(lz); L.append(np.log(nl)); out.append([Lm,lz@U/nl,dz@U/nl,j.max()])
    L=np.array(L); dL=(8*(np.roll(L,-1)-np.roll(L,1))-(np.roll(L,-2)-np.roll(L,2)))*n/(12*b.H)
    return [(a,u,d-c*u,jm) for (a,u,d,jm),c in zip(out,dL)],b.H/n
def M(P,gam,ns=48):
    """max over s of the largest admissible gamma'/gamma, and the s"""
    La,u,d,_=P; lo=La[-1]                      # s below lo is allowed (then gamma'<0)
    def top(s):
        s=np.asarray(s)[:,None]; hi=2*(s-La[-2]).ravel(); a=hi-4000.; a0=a.copy(); bb=hi.copy()    # the matrix D may have one negative entry; Sylvester's law decides
        for _ in range(44):
            c=(a+bb)/2; Dg=gam*(2*(s-La)-c[:,None]); r1=(u*u/Dg).sum(1); r2=(u*d/Dg).sum(1); r3=(d*d/Dg).sum(1); neg=(Dg<0).sum(1); dt=r1*(2*s[:,0]+r3)-(1+r2)**2; ok=((neg==0)&(dt<0))|((neg==1)&(r1<0)&(dt>0)); a=np.where(ok,c,a); bb=np.where(ok,bb,c)
        return np.where(a==a0,-1e9,a)
    S=np.linspace(lo-12,lo+8,ns); 
    for _ in range(3): v=top(S); k=int(v.argmax()); S=np.linspace(S[max(k-1,0)],S[min(k+1,len(S)-1)],13)
    v=top(S); k=int(v.argmax()); return v[k],S[k]
def solve(P,dt,dl,per=5,y0=-.02,ymin=-14.):
    """largest solution of y'=M-delta from y~0; returns closed?, y over the last half period, mean s"""
    y=y0; prev=None; n=len(P)
    for p in range(per):
        Y=[];S=[]
        for i in range(n):
            Y.append(y); r=dt; first=True
            while r>1e-12:                                   # substeps with |dy|<=0.05: M is large and negative near y=0
                v,s=M(P[i],np.exp(y)); h=min(r,.05/max(abs(v-dl),1e-9)); y=min(y+h*(v-dl),-1e-3); r-=h
                if first: S.append(s); first=False
                if y<ymin: break
            if y<ymin: return False,np.array(Y),np.mean(S)
        if prev is not None and abs(y-prev)<1e-3: return True,np.array(Y),np.mean(S)
        prev=y
    return abs(y-Y[0])<.05,np.array(Y),np.mean(S)
if __name__=='__main__':
    nm,kind=sys.argv[1:3]; q=tuple(float(v) for v in sys.argv[3:8]); b=Bg(nm); P,dt=prep(b,kind,q,n=int(os.environ.get('NT',b.n))); print(nm,kind,q,'nodes',b.N,'steps',len(P),'sup_t local rate %.2f, sup_t top of symmetric part %.2f'%(max(p[3] for p in P),max(p[0][-1] for p in P)))
    for dl in (0.,.05,.1,.2,.4,.8):
        ok,Y,s=solve(P,dt,dl); print('  delta %.2f closed %s  y in [%.2f,%.2f]  mean s %.3f'%(dl,ok,Y.min(),Y.max(),s),flush=True)
        if not ok: break
