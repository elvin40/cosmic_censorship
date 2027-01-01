"""Instant inequality (3.3) of QUADRATIC_CONES with the axis h_x and a free weight (same parametrization as opt.py).
y=log gamma, y'<=M(t,y)-delta, M=min over p with cos^2(p,h_x)=gamma of d/dt log cos^2(p,h_x) (S-lemma). Maximize the smallest slack M-y' over the weight and a periodic y(t).
Exact gradient by the envelope theorem. usage: axis.py name nt ne k eps iterations [grad]"""
from opt import *
PR=[('Z','Z'),('Z','p'),('Z','V'),('p','p'),('p','V'),('V','V')]
def Fs(I,D,Sv):
    """d/dt log [I^(Z,p)^2/(I^(Z,Z)I^(p,p))]"""
    ZZ,Zp,ZV,pp,pV,VV=I; dZZ,dZp,dZV,dpp,dpV,dVV=D; sZ,sp,sV=Sv; dZZ=dZZ-2*sZ; dZp=dZp-sp; dZV=dZV-sV
    q=lambda ab,aV,bV,dab,daV,dbV:(ab-aV*bV/VV,dab-(daV*bV+aV*dbV)/VV+aV*bV*dVV/VV**2)
    a,da=q(Zp,ZV,pV,dZp,dZV,dpV); b,db=q(ZZ,ZV,ZV,dZZ,dZV,dZV); c,dc=q(pp,pV,pV,dpp,dpV,dpV); return 2*da/a-db/b-dc/c
class Ax(Opt):
    def __init__(o,*a,**k):
        super().__init__(*a,**k); o.S=[]
        for f,i in zip(o.F,range(o.n)):
            x=o.x; B,a_,th=(f[c][1:] for c in ('B','a','th')); o.S.append((f['K']@f['hx'])[1:]-B/x**2*th*((1+a_)*th**2-3*a_))
    def Mi(o,v,i,y,grad=True):
        gam=np.exp(y); ph,mp,cC=o.phi(v,i); f=o.F[i]; ph=ph-ph.max(); r=np.sqrt(o.g)*np.exp(ph/2); K=f['K'][1:,1:]; Kr=K*r[:,None]/r[None]; a,W=f['a'][1:],f['W'][1:]; j0=1.5*a*W-.5; m=len(r); A=(Kr+Kr.T)/2; A[np.arange(m),np.arange(m)]+=j0+.5*mp
        V=f['Vx'][1:]; Z=f['hx'][1:]; S=o.S[i]; e=r*V; e/=np.linalg.norm(e); z=r*Z; z=z-(z@e)*e; nz=np.linalg.norm(z); u=z/nz; s=r*S; s=s-(s@e)*e; Au=A@u; E=np.stack([e,u],1); AE=A@E; M=A-AE@E.T-E@AE.T+E@(E.T@AE)@E.T-1e4*E@E.T
        R=2*(1-gam)*Au-s/nz; R=R-(R@e)*e-(R@u)*u; b=R/np.sqrt(gam*(1-gam))           # maximize v.Av - b.v
        La,U=eigh((M+M.T)/2); La,U=La[2:],U[:,2:]; c=U.T@b; top=La[-1]; hi=np.linalg.norm(c)/2+1e-12; lo=abs(c[-1])/2; g=lambda q:((c/2)**2/(top+q-La)**2).sum()-1
        lo=max(lo*(1-1e-9),1e-13)
        for _ in range(60):
            q=(lo+hi)/2
            if g(q)>0: lo=q
            else: hi=q
        w=-(c/2)/(top+hi-La); w/=np.linalg.norm(w); vv=U@w; val=2*(1-gam)*((Au@u)-(vv@(A@vv)))+2*np.sqrt((1-gam)/gam)*(R@vv); sm=top+hi    # s-type multiplier
        if not grad: return val,sm
        yv=np.sqrt(gam)*u+np.sqrt(1-gam)*vv; p=yv/r; vec=dict(Z=Z,p=p,V=V); Kv={c:K@vec[c] for c in vec}; g_=o.g; ew=np.exp(ph); GI=[g_*vec[a_]*vec[b_] for a_,b_ in PR]; GD=[g_*(2*j0*vec[a_]*vec[b_]+vec[a_]*Kv[b_]+vec[b_]*Kv[a_]) for a_,b_ in PR]; GS=[g_*S*vec[c] for c in ('Z','p','V')]
        I=np.array([ew@q for q in GI]); Dd=np.array([ew@q+(ew*mp)@h for q,h in zip(GD,GI)]); Sv=np.array([ew@q for q in GS]); al=np.r_[I,Dd,Sv].astype(complex); dF=np.zeros(15)
        for k in range(15): t=al.copy(); h=1e-30; t[k]+=1j*h; dF[k]=Fs(t[:6],t[6:12],t[12:]).imag/h
        h=1e-6; fy=lambda G_:2*(1-G_)*((Au@u)-(vv@(A@vv)))+2*np.sqrt((1-G_)/G_)*((2*(1-G_)*Au-s/nz)@vv); dy=(fy(gam*(1+h))-fy(gam*(1-h)))/(2*h)     # dM/dlog gamma
        for k in range(6): t=al[:6].copy(); t[k]+=1j*1e-30; dF[k]-=dy*np.log((t[1]-t[2]*t[4]/t[5])**2/((t[0]-t[2]**2/t[5])*(t[3]-t[4]**2/t[5]))).imag/1e-30     # constraint cos^2=gamma moves with the weight
        gw=sum(dF[k]*GI[k] for k in range(6))+sum(dF[6+k]*(GD[k]+mp*GI[k]) for k in range(6))+sum(dF[12+k]*GS[k] for k in range(3)); gm=ew*sum(dF[6+k]*GI[k] for k in range(6)); gn=ew*gw
        return val,sm,gn,gm,cC,dy
    def pull(o,i,gn,gm,cC):
        f=o.F[i]; X=o.X[i]; ld=f['rcd']/f['rc']; tr=f['B'][1:]-o.x; B=o.Bs[i]; dB=o.dBs[i]; a=gn@B+(gm*(-ld*X-tr/f['rc']))@dB; c=gm@B; g=np.zeros(o.mt*o.ms+3); g[:-3]=(np.outer(o.Tb[i],a)+np.outer(o.dTb[i],c)).ravel(); u=1/(1+X*X); L2=.5*np.log(X*X/(1+X*X)); k0=-ld*u-tr/o.x*u; k1=-ld*(1-u)-tr/o.x*(1-u); g[-3]=gn@o.lc+gm@cC; g[-2]=gn@L2+gm@k0; g[-1]=gn@(np.log(X)-L2)+gm@k1; return g
    def slack(o,z,rho,grad=True):
        """z=(v, c): y=-(.02+log(1+e^c)), c periodic spline with o.my coefficients; soft minimum over time of M(t,y)-y'"""
        v,cy=z[:-o.my],z[-o.my:]; c=o.Yb@cy; dc=o.dYb@cy; ex=1/(1+np.exp(-c)); y=-(.02+np.logaddexp(0,c)); yd=-ex*dc; R=[o.Mi(v,i,y[i],grad) for i in range(o.n)]; sl=np.array([r[0] for r in R])-yd; o.sl,o.y,o.s=sl,y,np.array([r[1] for r in R]); q=np.exp(-rho*(sl-sl.min())); val=sl.min()-np.log(q.sum()/o.n)/rho; q/=q.sum()
        if not grad: return sl.min()
        g=np.zeros_like(z)
        for i,(_,_,gn,gm,cC,dy) in enumerate(R):
            if q[i]<1e-7: continue
            g[:-o.my]+=q[i]*o.pull(i,gn,gm,cC); g[-o.my:]+=q[i]*(dy*(-ex[i])*o.Yb[i]+ex[i]*o.dYb[i]+ex[i]*(1-ex[i])*dc[i]*o.Yb[i])
        return val,g
if __name__=='__main__':
    nm=sys.argv[1]; o=Ax(nm,int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])); fn=D+'/logs/axis_%s.npy'%nm; o.my=int(os.environ.get('MY',24)); T=np.arange(o.n)/o.n; el=BSpline.basis_element(np.arange(5)-2.,extrapolate=False); per=lambda f:np.stack([sum(np.nan_to_num(f(T*o.my-(q+s*o.my))) for s in (-1,0,1)) for q in range(o.my)],1); o.Yb,o.dYb=per(el),per(el.derivative())*o.my/o.b.H
    if os.path.exists(fn): z=np.load(fn)
    else: z=np.r_[np.zeros(o.mt*o.ms),1.84,1.97,float(os.environ.get('A1',-1.15)),np.full(o.my,.8)]
    if len(sys.argv)>7:
        z=np.r_[np.zeros(o.mt*o.ms),1.,2.,-2.,np.full(o.my,.6)+.3*np.sin(np.arange(o.my))]; J,g=o.slack(z,2.); print(J,o.sl.min())
        for k in (3,40,77,o.mt*o.ms,o.mt*o.ms+1,o.mt*o.ms+2,-3,-11): d=np.zeros_like(z); d[k]=1e-5; print(k,g[k],(o.slack(z+d,2.)[0]-o.slack(z-d,2.)[0])/2e-5)
        sys.exit()
    nw=o.mt*o.ms
    for rho in map(float,os.environ.get('RHO','1,3,10,30,60').split(',')):
        def F(z): J,g=o.slack(z,rho); p=z.copy(); p[nw:nw+3]=0; return -J+1e-5*(p@p),-g+2e-5*p
        bd=[(-60,60)]*nw+[(-.9,8.),(.2,6.),(-12.,2.)]+[(-.6,12.)]*o.my; r=minimize(F,z,jac=True,method='L-BFGS-B',bounds=bd,options=dict(maxiter=int(sys.argv[6]),maxcor=25)); z=r.x; np.save(fn,z); d=o.slack(z,rho,False); print('%s rho %g it %d: smallest slack %+.4f (per unit time; closes if >0), over H %+.3f | gamma in [%.3f,%.3f] mean s %.3f lambda_1 %.3f | b,a0,a1'%(nm,rho,r.nit,d,d*o.b.H,np.exp(o.y.min()),np.exp(o.y.max()),o.s.mean(),o.rates[0]),np.round(z[nw:nw+3],2),flush=True)
