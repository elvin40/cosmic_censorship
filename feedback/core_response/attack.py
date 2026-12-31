"""Adversarial test of the cone with the full linear flow on 0<x<=1 (no majorant). Data in the cone: any bounded grid function delta with |delta|<=1 (outer: drho=w0 delta; core: dtau=beta w0 delta m_i, m_i unchanged).
(1) sup of |drho|/w0 at t0+H over all these data, linearized: l1 norm of the rows (one constraint, removed by a weighted median). Narrowest data (one ray, one jump) are contained.
(2) the worst data of (1) at finite w0, exact ratios. (3) one-ray and one-jump data for every ray. (4) factor of a jump of rho carried by one ray, exp int (B/x)(-1+2 kappa chi*+P2 eta*)dt.
usage: LAB=.. attack.py name:g:ref beta w0"""
from kern import *
def full(o,P):
    n,dt,F,X=o.n,o.dt,o.F,o.X
    def ops(j):
        a=np.arange(o.lo[j],o.K); x=X[j,a]; f=lambda y:F[y][j,a]; B,th,ka,A,Tt=f('B'),f('th'),f('ka'),f('a'),f('Tth'); C=cmat(0,x); M=(C*(2*th*B)[None,:])/(x*B)[:,None]; d=np.arange(len(a))
        Y=-((1+A)*ka)[:,None]*M; Y[d,d]+=1; W=C/x[None,:]; W[:,0]+=.5; Kh=(W*B[None,:])@Y/B[:,None]; Ck=(C/x[None,:]*(1+A)[None,:])@M; g=o.xg[j]
        ref=Ck[-1] if g>=1 else (Ck[0]*(g/x[0])**2 if g<=x[0] else (lambda i:Ck[i-1]+(Ck[i]-Ck[i-1])*(g-x[i-1])/(x[i]-x[i-1]))(np.searchsorted(x,g))); k=ref[None,:]-Ck
        R=(B/x)[:,None]*(-Kh+((1+A)*th)[:,None]*M-Tt[:,None]*k); R[d,d]+=(B/x)*A-o.lam; return a,x,R,M,Kh
    a,x,R,M,Kh=ops(0); M0=M; mn=[]
    for j in range(n):
        a1,x1,R1,M1,K1=ops(j+1); s=a1[0]-a[0]; P=np.linalg.solve(np.eye(len(a1))-dt/2*R1,(P+dt/2*(R@P))[s:]); a,x,R,M,Kh=a1,x1,R1,M1,K1
        if P.shape[1]<9: i=o.I[j+1]-a[0]; mn.append((M@P)[i:].min(0)/abs(P).max(0))
    return a,x,P,M,M0,np.array(mn)
def wmed(r,c):
    """argmin_mu sum|r-mu c|"""
    k=abs(c)>1e-14*abs(c).max(); q=r[k]/c[k]; w=abs(c[k]); s=np.argsort(q); i=np.searchsorted(np.cumsum(w[s]),w.sum()/2); return q[s[min(i,len(s)-1)]]
if __name__=='__main__':
    nm,g,ref=sys.argv[1].split(':'); beta,w0=float(sys.argv[2]),float(sys.argv[3]); o=G(nm,float(g),float(ref),START,gam=GAM); n,F,X=o.n,o.F,o.X; a=np.arange(o.K); x=X[0]; I=o.I[0]; ms=F['m'][0]; mi=ms[I]; N=o.K; l=np.log(x)
    J=np.zeros((N,N)); J[np.arange(I),np.arange(I)]=beta*mi; d=np.diff(l[I:]); no=N-I; C=np.tril(np.ones((no,no)),-1)*(np.r_[d,0]/2+np.r_[0,d]/2)[None,:]; C[np.arange(no),np.arange(no)]=np.r_[0,d]/2; C[:,0]=np.r_[0,np.full(no-1,d[0]/2)]
    S=C*(2*F['th'][0,I:])[None,:]; J[I:,I:]=np.diag(ms[I:])+(ms*o.rho[0])[I:,None]*S
    a1,x1,E,M,M0,_=full(o,np.c_[J,F['tau'][0]]); td=E[:,-1]; E=E[:,:-1]; md=M@td;     # td: the comparison trajectory in this discretization, the reference below
    con=(M0[I]@J)[:]; con[I+1:]=0; con[I]=0 if abs(con[I])<1e-9 else con[I]
    out=np.arange(o.I[n]-a1[0],len(a1)); rs,mss=td/md,md; base=abs(rs-o.rho[n,a1])[out].max(); Mo=M[out]@E; Z=(E[out]-rs[out,None]*Mo)/mss[out,None]; mu=np.array([wmed(r[:I],con[:I]) for r in Z]); Zc=Z-mu[:,None]*con[None,:]; tot=abs(Zc).sum(1); b=tot.argmax()
    q=KR(o); r=widths(o,q,1e-6,beta=beta); rw=widths(o,q,w0,beta=beta)
    print(sys.argv[1],'LAB',LAB,'beta',beta,'n',n,'rays',N); print('  difference of the comparison trajectory between this solver and the element representation: |drho| %.1e'%base); print('  (1) linearized sup of |drho|/w0 at t0+H, full flow: %.4f at x=%.3f; majorant of the theorem: %.4f (w0->0), %.4f (w0=%g)'%(tot[b],x1[out[b]],r['out'],rw['out'] if rw['ok'] else np.nan,w0))
    Zi=(E[:out[0]]-(td/mss[out[0]])[:out[0],None]*(M[out[0]]@E)[None,:])/mss[out[0]]/beta; print('      core at t0+H relative to its bound: %.4f; majorant %.4f'%(max(abs(z-wmed(z[:I],con[:I])*con).sum() for z in Zi),r['cor']))
    dl=np.sign(Zc[b]); Dd=[dl]; one=abs(Z[:,I:]).max(0); k1=I+one.argmax(); st=abs(np.cumsum(Z[:,I:][:,::-1],1)).max(0)[::-1]; k2=I+st.argmax(); e=np.zeros(N); e[k1]=1; Dd+=[e,(np.arange(N)>=k2)*1.,-1.*(np.arange(N)>=k2)]
    P=[]
    for de in Dd:
        lm=C@(2*F['th'][0,I:]*w0*de[I:]); m=ms[I:]*np.exp(lm); t=F['tau'][0].copy(); t[I:]=(o.rho[0,I:]+w0*de[I:])*m; c=beta*w0*mi*de[:I]; h=M0[I,:I]; 
        if abs(h@c)>0: z=np.sign(h); c=c-z*(h@c)/(abs(h).sum()); c=np.clip(c,-beta*w0*mi,beta*w0*mi)
        t[:I]+=c; P.append(t)
    a1,x1,P,M,_,mn=full(o,np.array(P).T); m=M@P; v=abs(P[out]/m[out]-rs[out,None]).max(0)/w0
    print('  (2) exact ratios at w0=%g: worst data of (1) %.4f | (3) one ray (at x=%.3f, neighbor distance %.1e) %.4f, one jump (x=%.3f, both signs) %.4f %.4f | m>0 on x>=x_i at all times: %s'%(w0,v[0],x[k1],x[min(k1+1,N-1)]-x[k1],v[1],x[k2],v[2],v[3],(mn>0).all()))
    f=(F['B']/X*(-1+2*F['ka']*o.chi+F['P2']*o.eta)); k=np.arange(o.I[n],N); ph=np.array([o.dt*(f[:,i].sum()-f[0,i]/2-f[n,i]/2) for i in k]); print('  (4) factor of a jump of rho on one ray: max %.2e at final x=%.3f, min %.2e'%(np.exp(ph).max(),X[n,k[ph.argmax()]],np.exp(ph).min()),flush=True)
