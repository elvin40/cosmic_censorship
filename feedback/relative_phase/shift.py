"""A relative phase shift eps of two equal-phase components is the normal field chi0 = d_t Phi at the initial time. Decomposition into isometry modes, the first real mode, rest; decay of the rest in evolution."""
from normal import *
h,x,P,ev=load('1')
for k in (0.,-.6,-4.):
  for nx,m in ((96,400),(144,600)):
    op=Op(nx,0); bg=BG(h,x,P).on(op.o,ev); o=op.o
    for t0 in (0.,P/8,P/4,3*P/8):
        M=flow(op,bg,k,m,t0=t0); f=bg.h(np.array([t0])); v=dss.rhs(o,f)[0]; w,V=np.linalg.eig(M); W=np.linalg.inv(V)
        # isometry modes with exact normalization: 1/cosh(q Phi), Phi/sinh(q Phi)/q
        q=np.sqrt(-k); Ph=(f@o.A(1.).T)[0]; d=f[0]-Ph; e0=np.ones(nx) if k==0 else np.cosh(q*Ph)+d*q*np.sinh(q*Ph); e1=f[0] if k==0 else np.sinh(q*Ph)/q+d*np.cosh(q*Ph)
        real=[j for j in np.argsort(-abs(w)) if abs(w[j].imag)<1e-9]; iso=[j for j in real if abs(abs(w[j])-1)<1e-4]
        c=[]
        for e,sg in ((e0,1),(e1,-1)):
            j=[j for j in iso if abs(w[j]-sg)<1e-4][0]; c.append(np.real((W[j]@v)/(W[j]@e)))
        gr=[(j,np.log(abs(w[j]))/(P/2)) for j in real if j not in iso and w[j].real<0 and np.log(abs(w[j]))/(P/2)>-.5]
        s=' '.join('rate %+.4f size %.4f'%(r,abs(W[j]@v)*abs(V[:,j]).max()/abs(v).max()) for j,r in gr)
        art=[j for j in np.argsort(-abs(w)) if abs(w[j].imag)>1e-9][:2]
        rem=v-c[0]*e0-c[1]*e1; n=[]; y=rem.copy()
        for _ in range(4): y=M@y; n.append(abs(y).max()/abs(v).max())
        print('k %.1f nx %d t0/P %.3f | constant %+.5f rotation %+.5f | %s | grid pair rate %.3f size %.1e | |rest| after 1..4 half periods'%(k,nx,t0/P,c[0],c[1],s,np.log(abs(w[art[0]]))/(P/2),2*abs(W[art[0]]@v)*abs(V[:,art[0]]).max()/abs(v).max()),np.array2string(np.array(n),precision=4),flush=True)
