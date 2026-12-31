# Spherical model of the corner: Einstein-Maxwell-real scalar field, characteristic rectangle inside the hole.
# Different exponential rates ka (v-cone) and kb (u-cone) of Omega^2, as for two ends with different parameters.
# Equations: r_uv=-W/(4r)-r_u r_v/r+W Q^2/(4r^3), phi_uv=-(r_v phi_u+r_u phi_v)/r,
# (log W)_uv=2(-phi_u phi_v-W Q^2/(2r^4)+W/(4r^2)+r_u r_v/r^2), W=Omega^2.
import numpy as np
ka,kb,Q,L=0.8,0.6,0.8,40.0
def run(h,pulse=None,eps=0.0,amp=0.15,p=1.6):
    n=int(round(L/h))+1; x=np.arange(n)*h
    bump=lambda v,c: np.where(abs(v-c)<1,np.exp(-1/np.maximum(1-(v-c)**2,1e-12)),0)
    fv=amp*(1+x)**(-p); fu=amp*(1+x)**(-p)
    if pulse: fv=fv+eps*bump(x,pulse)
    def cone(k,f):   # Raychaudhuri: (r_x/W)_x=-r f^2/W
        W=0.5*np.exp(-k*x); r=np.empty(n); q=np.empty(n); r[0]=1.0; q[0]=-0.6
        g=lambda x_,r_,s_,f_:(s_, -r_*f_*f_-k*s_)   # s=r_x=W y
        s=q[0]*W[0]
        q[0]=s
        fm=(amp*(1+x+h/2)**(-p))+(eps*bump(x+h/2,pulse) if (pulse and k==ka) else 0)
        for i in range(n-1):
            a1=g(0,r[i],q[i],f[i]); a2=g(0,r[i]+h/2*a1[0],q[i]+h/2*a1[1],fm[i])
            a3=g(0,r[i]+h/2*a2[0],q[i]+h/2*a2[1],fm[i]); a4=g(0,r[i]+h*a3[0],q[i]+h*a3[1],f[i+1])
            r[i+1]=r[i]+h/6*(a1[0]+2*a2[0]+2*a3[0]+a4[0]); q[i+1]=q[i]+h/6*(a1[1]+2*a2[1]+2*a3[1]+a4[1])
        return W,r,q
    Wv,rv,rvv=cone(ka,fv); Wu,ru,ruu=cone(kb,fu)
    # march in u; store row in v
    cum=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])*h/2)])
    r=rv.copy(); P=cum(fv); lw=np.log(Wv); Pu0=cum(fu)
    R=np.empty((n,n)); F=np.empty((n,n)); G=np.empty((n,n)); R[0],F[0],G[0]=r,P,lw
    src=lambda r,W,a,b,c,d:(-W/(4*r)-a*b/r+W*Q*Q/(4*r**3), -(b*c+a*d)/r, 2*(-c*d-W*Q*Q/(2*r**4)+W/(4*r*r)+a*b/r**2))
    for i in range(n-1):
        # diamond scheme, second order, predictor-corrector
        rn=np.empty(n);fn=np.empty(n);gn=np.empty(n); rn[0],fn[0],gn[0]=ru[i+1],Pu0[i+1],np.log(Wu[i+1])
        rr,ff,gg=R[i],F[i],G[i]
        for j in range(n-1):
            S=(rr[j],ff[j],gg[j]);E_=(rn[j],fn[j],gn[j]);N_=(rr[j+1],ff[j+1],gg[j+1])
            T=[E_[k]+N_[k]-S[k] for k in range(3)]
            for _ in range(2):
                m=[(S[k]+E_[k]+N_[k]+T[k])/4 for k in range(3)]
                du=[(E_[k]+T[k]-S[k]-N_[k])/(2*h) for k in range(3)]; dv=[(N_[k]+T[k]-S[k]-E_[k])/(2*h) for k in range(3)]
                rr0=m[0];W=np.exp(m[2])
                s=src(rr0,W,du[0],dv[0],du[1],dv[1])
                T=[E_[k]+N_[k]-S[k]+h*h*s[k] for k in range(3)]
            rn[j+1],fn[j+1],gn[j+1]=T
        R[i+1],F[i+1],G[i+1]=rn,fn,gn
    return x,R,F,G,p
if __name__=="__main__":
    for h in (0.2,0.1):
        x,R,F,G,p=run(h); U,V=np.meshgrid(x,x,indexing='ij')
        rvd=np.gradient(R,h,axis=1); rud=np.gradient(R,h,axis=0); s=U+V; k=min(ka,kb)
        print("h",h,"r at corner",R[-1,-1],"sup|log W+ka v+kb u|",abs(G+ka*V+kb*U).max())
        print("  sup |r_v|/(e^{-ks}+(1+v)^{-2p})",(abs(rvd)/(np.exp(-k*s)+(1+V)**(-2*p))).max(),
              " sup |r_u|/(e^{-ks}+(1+u)^{-2p})",(abs(rud)/(np.exp(-k*s)+(1+U)**(-2*p))).max())
        D=abs(G+ka*V+kb*U); m=len(x)//2
        print("  sup of |log W+ka v+kb u| on half square / full square",D[:m,:m].max(),D.max()," sup of increment beyond the half square",abs(D[m:,m:]-D[m,m]).max())
        # claim tested: bounded independently of the size of the square (not: small; these data are not near-stationary)
        assert abs(D[m:,m:]-D[m,m]).max()<0.05*D.max()
    h=0.1; x,R0,F0,G0,p=run(h)
    for vn in (10,20,30,38):
        x,R1,F1,G1,_=run(h,vn,1e-3); d=np.gradient(F1-F0,h,axis=1); J=(abs(x-vn)<1)
        ratio=abs(d[-1,J]).max()/abs(d[0,J]).max(); print("pulse at v=",vn,"size at u=L / size at u=0:",ratio); assert .3<ratio<3

    # weight inequality of Section 3: sup of <v'>^{-q} over [C-u,v] <= 2^q <s-C>^q min(<u-C>^{-q},<v>^{-q})
    rng=np.random.default_rng(0); q=1.3; C=0.7
    for _ in range(20000):
        u,v=rng.uniform(-60,60,2)
        if u+v<C: continue
        a,b=C-u,v; mn=0 if a<=0<=b else min(abs(a),abs(b)); lhs=(1+mn)**-q
        assert lhs<=(1+u+v-C)**q*min((1+abs(u-C))**-q,(1+abs(v))**-q)*(1+1e-12)
    print("weight inequality: no violation")
