"""Checks for MARGIN.md. 4D expansions use only the full metric and its first derivatives (theta = 1/2 gamma^{ab} Lie_L g_ab)."""
import sympy as sp, mpmath as mp, random
mp.mp.dps=30; random.seed(1)
t,r,f,x=X=sp.symbols('t rho phi x',positive=True); b,R,p1,p2,p3=sp.symbols('b R p1 p2 p3',positive=True)
# --- 1. Bianchi II (Taub 1951) in Cartesian form: Ricci = 0 on both Kasner conditions
y,z=sp.symbols('y z'); 
def ricci(g,C):
    gi=g.inv().applyfunc(sp.simplify); n=4
    G=[[[sum(gi[a,d]*(sp.diff(g[d,c],C[e])+sp.diff(g[d,e],C[c])-sp.diff(g[c,e],C[d])) for d in range(n))/2 for e in range(n)] for c in range(n)] for a in range(n)]
    return lambda i,j: sum(sp.diff(G[a][i][j],C[a])-sp.diff(G[a][i][a],C[j])+sum(G[a][a][d]*G[d][i][j]-G[a][j][d]*G[d][i][a] for d in range(n)) for a in range(n))
def taub(P1,P2,P3,bv):
    A2=1+bv**2*t**(4*P1); w=sp.Matrix([[0,1,4*P1*bv*z,0]])
    return -A2*sp.eye(4)[:,0]*sp.eye(4)[0,:]+t**(2*P1)/A2*w.T*w+sp.diag(0,0,t**(2*P2)*A2,t**(2*P3)*A2)
def kas(u): d=1+u+u*u; return (-u/d,(1+u)/d,u*(1+u)/d)
g=taub(*[sp.Rational(q) for q in kas(sp.Integer(2))],sp.Rational(3,5)); Rc=ricci(g,(t,x,y,z))
val={t:sp.Rational(7,5),z:sp.Rational(1,3),x:0,y:sp.Rational(2,7)}
print('Bianchi II, u=2: max |Ricci| at a point (30 digits):',max(abs(sp.N(Rc(i,j).subs(val),30)) for i in range(4) for j in range(i,4)))
# --- 2. spheres sin(alpha)=rho/R in the slice t=t0; rotational form, Y=a2 y, Z=a3 z proper; twist tau
def spheres(u,bv,t0,mlt):
    P=[mp.mpf(q) for q in kas(mp.mpf(u))]
    a=[lambda s:s**P[0]/mp.sqrt(1+bv**2*s**(4*P[0])),lambda s:s**P[1]*mp.sqrt(1+bv**2*s**(4*P[0])),lambda s:s**P[2]*mp.sqrt(1+bv**2*s**(4*P[0]))]
    N=lambda s:mp.sqrt(1+bv**2*s**(4*P[0]))
    K=[-mp.diff(lambda s:mp.log(c(s)),t0)/N(t0) for c in a]   # collapse t->0: contraction is +dlog a/dt
    k=[-q for q in K]; m=min(sum(k)-q for q in k); Rv=mlt*2/m
    a0=[c(t0) for c in a]; tw=4*P[0]*bv*a0[0]/(a0[1]*a0[2])   # e_1 = dX + tw*Z dY  (X=a1 x)
    # surface in coordinates (Y,Z,X'), X'=X+tw*Y*Z/2 (rotational gauge: e_1=dX'+(tw/2)(Z dY-Y dZ))
    tau=tw/2
    def met(q):   # 4-metric in coordinates (t,x,y,z)
        s=q[0]; A=[c(s) for c in a]; c1=4*P[0]*bv*q[3]
        M=mp.zeros(4); M[0,0]=-N(s)**2; M[1,1]=A[0]**2; M[1,2]=M[2,1]=A[0]**2*c1; M[2,2]=A[0]**2*c1**2+A[1]**2; M[3,3]=A[2]**2; return M
    F=lambda al: mp.quad(lambda v: Rv*mp.sin(v)*mp.sqrt(1+(tau*Rv*mp.sin(v))**2),[al,mp.pi/2])
    def emb(al,ph):
        rho=Rv*mp.sin(al); Y,Z=rho*mp.cos(ph),rho*mp.sin(ph); Xp=F(al); return [t0,(Xp-tau*Y*Z)/a0[0],Y/a0[1],Z/a0[2]]
    worst=-mp.inf; dif=0
    for _ in range(12):
        al,ph=mp.mpf(random.uniform(.15,2.9)),mp.mpf(random.uniform(0,6.28))
        e=lambda al,ph,i:mp.diff(lambda v:emb(v,ph)[i],al)
        q=emb(al,ph); T1=[e(al,ph,i) for i in range(4)]; T2=[mp.diff(lambda v:emb(al,v)[i],ph) for i in range(4)]
        def L(q,sg):   # null field: extend normal by keeping covector of the level set through q (constant components), re-made null at each point
            Mi=met(q)**-1; cov=mp.matrix([0,n0[0],n0[1],n0[2]]); nn=mp.sqrt((cov.T*Mi*cov)[0]); v=Mi*cov/nn; T=mp.matrix([-1/N(q[0]),0,0,0]); return T+sg*v
        n0=[T1[2]*T2[3]-T1[3]*T2[2],T1[3]*T2[1]-T1[1]*T2[3],T1[1]*T2[2]-T1[2]*T2[1]]
        if n0[0]*mp.cos(al)<0: n0=[-c for c in n0]
        M=met(q); dot=lambda u,v:sum(M[i,j]*u[i]*v[j] for i in range(4) for j in range(4))
        G=mp.matrix([[dot(T1,T1),dot(T1,T2)],[dot(T1,T2),dot(T2,T2)]]); Gi=G**-1
        nu=L(q,1)-L(q,0); th=[]
        # tr_S of nabla n (second form of the surface): -gamma^{ab} g(nu, D_a D_b X)
        dg=[[[mp.diff(lambda v:met([v if c==l else q[l] for l in range(4)])[i,j],q[c]) for j in range(4)] for i in range(4)] for c in range(4)]
        Tn=L(q,0); D2={}
        D2[0,0]=[mp.diff(lambda v:emb(v,ph)[i],al,2) for i in range(4)]; D2[1,1]=[mp.diff(lambda v:emb(al,v)[i],ph,2) for i in range(4)]
        D2[0,1]=D2[1,0]=[mp.diff(lambda v,w:emb(v,w)[i],(al,ph),(1,1)) for i in range(4)]
        Ts=[T1,T2]
        for sg in (1,-1):
            l=Tn+sg*nu; ll=M*l; s=0
            for A in (0,1):
                for B in (0,1):
                    ch=sum(l[d]*Ts[A][i]*Ts[B][j]*(dg[i][d][j]+dg[j][d][i]-dg[d][i][j])/2 for d in range(4) for i in range(4) for j in range(4))
                    s-=Gi[A,B]*(sum(ll[i]*D2[A,B][i] for i in range(4))+ch)
            th.append(s)
        # closed formula: nu in the orthonormal frame
        s1=mp.sin(al); fp=1; nX=mp.cos(al)/mp.sqrt(1+(tau*Rv*s1)**2); 
        frame=[nu[1]*a0[0]+nu[2]*a0[0]*4*P[0]*bv*q[3],nu[2]*a0[1],nu[3]*a0[2]]
        mm=sum(c*c*(sum(k)-kk) for c,kk in zip(frame,k))
        dif=max(dif,abs(th[0]-(2/Rv-mm)),abs(th[1]-(-2/Rv-mm))); worst=max(worst,th[0],th[1])
    print(f'u={u} b={bv} t={t0} R=2/m*{mlt}: m={mp.nstr(m,6)} H={mp.nstr(sum(k)/3,6)} m/H={mp.nstr(3*m/sum(k),6)} max theta={mp.nstr(worst,6)} (bound {mp.nstr(2/Rv-m,6)}) formula error={mp.nstr(dif,3)}')
phi=(1+mp.sqrt(5))/2
if __name__=='__main__':
    for u,bv,t0 in [(phi,1,.05),(phi,1,1),(phi,1,20),(3,.7,1),(1,1,1),(10,1,1)]: spheres(u,mp.mpf(bv),mp.mpf(t0),mp.mpf('1.25'))
    # --- 3. chord: min_i(2-Sigma_i) along the transition is at least the smaller end value
    for u in (1.2,phi,2.5,10):
        P=[mp.mpf(q) for q in kas(mp.mpf(u))]; vals=[]
        for j in range(-400,401):
            q=mp.mpf(10)**(mp.mpf(j)/10); c=q/(1+q); # c=b^2t^{4p1}/(1+..)
            k=[P[0]-2*P[0]*c,P[1]+2*P[0]*c,P[2]+2*P[0]*c]; H=sum(k)/3; vals.append(min((sum(k)-v)/H for v in k))
        d=1+2*P[0]; E=[-P[0]/d,(P[1]+2*P[0])/d,(P[2]+2*P[0])/d]
        print('u',mp.nstr(u,5),'ends 3(1-pmax):',mp.nstr(3*(1-max(P)),8),mp.nstr(3*(1-max(E)),8),' min along transition',mp.nstr(min(vals),8))
    # --- 4. size of outer trapped balls in Kasner slice t=1: s=(eps/sqrt B)J1(X)/J0(X)=1, rho*=X/(sqrt B eps)
    def rs(e2,A):
        B=A-e2; e=mp.sqrt(e2)
        if B<1e-20: return 2/e2   # u=1: isotropic in (2,3), round sphere
        X=mp.findroot(lambda v:e*mp.besselj(1,v)-mp.sqrt(B)*mp.besselj(0,v),(mp.mpf('1e-9'),mp.besseljzero(0,1)),solver='bisect',tol=1e-30,maxsteps=120,verify=False); return X/(mp.sqrt(B)*e)
    for u in (1,phi,2,5,10,100,1000):
        P=kas(mp.mpf(u)); e2=1-P[2]
        print('u',mp.nstr(u,5),'1-p3',mp.nstr(e2,6),'round 2/(1-p3)',mp.nstr(2/e2,6),' needed radius >=',mp.nstr(rs(e2,1-P[0]),6),' sufficient >',mp.nstr(rs(e2,1-P[1]),6),' /u:',mp.nstr(rs(e2,1-P[0])/u,5),mp.nstr(rs(e2,1-P[1])/u,5))
    print('1/(2phi^2)=',mp.nstr(1/(2*phi**2),10),' 4phi^2=',mp.nstr(4*phi**2,8))
    # --- 5. Kasner map: min of u over two consecutive eras <= phi
    bad=0;cnt=0;good=0
    for _ in range(300):
        x_=mp.mpf(random.random())
        for _ in range(12):
            y_=1/x_-mp.floor(1/x_); bad+= min(1+x_,1+y_)>phi+mp.mpf(10)**-20; x_=y_
    print('violations of min(u_last,u_last next)<=phi:',bad)
