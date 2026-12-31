"""Global collocation Newton solver for echoing interiors, h(t+H)=-h(t), x=r/r_C in [0,1], t=-log r_C.
h=(r phi)_r; ph=(1/x)int_0^x h; th=h-ph; G=G1 exp(-int_x^1 th^2/x), B=(1/x)int_0^x G, B(1)=1;  h_t=(B-x)h_x+(G-B)th/x.
x: Chebyshev elements in s=asinh(x/eps); C is an interior point of the last element, so smoothness at C selects the solution.
t: periodic finite differences of order 2p on a uniform sigma grid, t=H*T(sigma), T'=W given. Unknown h(nt,nx), H.
This solver shares no code with third/ and does not use the mass flux identity on C (used as a check)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
class S:
    def __init__(s,nt,ne,k,eps=.03,p=4,W=None,X1=1.08):
        """ne elements of k nodes, uniform in s=asinh(x/eps); shared interface nodes; the derivative there comes from the side from which the characteristic arrives (sign of B-x)"""
        s.nt,s.ne,s.k,s.eps,s.p,s.X1=nt,ne,k,eps,p,X1; s.nx=nx=ne*(k-1)+1; c=np.arcsinh(X1/eps); s.br=np.linspace(0,c,ne+1); j=np.arange(k); z=(1-np.cos(np.pi*j/(k-1)))/2; w=np.ones(k); w[0]=w[-1]=.5; s.bw=w*(-1.)**j; s.z=z
        d=z[:,None]-z+np.eye(k); D=s.bw/s.bw[:,None]/d; np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1)); q,g=np.polynomial.legendre.leggauss(k); q=(1+q)/2; g=g/2; L=c/ne
        s.s=np.zeros(nx); s.D=np.zeros((nx,nx)); s.DL=np.zeros((nx,nx)); s.I=np.zeros((nx,nx)); acc=np.zeros(nx); dx=lambda y:eps*np.cosh(y); s.sC=np.arcsinh(1/eps)
        def part(e,z1):                                   # int over the part [0,z1] of element e of f dx
            r=np.zeros(nx); r[e*(k-1):e*(k-1)+k]=(g*z1*L*dx(s.br[e]+L*z1*q))@s.ev1(z1*q); return r
        for e in range(ne):
            i0=e*(k-1); sl=slice(i0,i0+k); s.s[sl]=s.br[e]+L*z; De=D/L/dx(s.s[sl])[:,None]; s.D[sl,:]=0; s.D[sl,sl]=De; s.DL[i0+1:i0+k,sl]=De[1:]
            for m in range(1,k): s.I[i0+m]=acc+part(e,z[m])
            acc=s.I[i0+k-1].copy()
        s.x=x=eps*np.sinh(s.s); x[0]=0; s.xi=np.r_[0,1/x[1:]]; s.A=s.I*s.xi[:,None]; s.A[0,0]=1; s.eC=s.ev(1.)[0]; e=min(int(s.sC/L),ne-1); s.AC=(s.I[e*(k-1)]+part(e,(s.sC-s.br[e])/L)); s.I1=s.I-s.AC; s.DL[0]=s.D[0]; I=np.eye(nx)
        s.sg=np.arange(nt)/nt; s.W=np.ones(nt) if W is None else W
        j=np.arange(1,p+1); from math import factorial as F; co=[2*(-1.)**(i+1)*F(p)**2/(F(p-i)*F(p+i))/(2*i)*1. for i in j]     # central first derivative
        r,cc,v,v0=[],[],[],[]
        for i in range(nt):
            for a,b in zip(j,co):
                for sg in (1,-1): m=i+sg*a; r.append(i); cc.append(m%nt); v0.append(sg*b*nt/s.W[i]); v.append(v0[-1]*(1 if 0<=m<nt else -1))
        s.Dt=sp.csr_matrix((v,(r,cc)),(nt,nt)); s.De=sp.csr_matrix((v0,(r,cc)),(nt,nt));   # periodic version
        s.DD=sp.kron(s.Dt,sp.eye(nx),format='csr')
    def ev1(s,y):
        y=np.atleast_1d(y); d=y[:,None]-s.z; e=np.abs(d)<1e-14; d[e]=1; M=s.bw/d; M/=M.sum(1)[:,None]; r=e.any(1); M[r]=e[r]; return M
    def ev(s,x):
        """interpolation matrix to points x"""
        y=np.arcsinh(np.atleast_1d(x)/s.eps); L=s.br[1]; e=np.clip((y/L).astype(int),0,s.ne-1); o=np.zeros((len(y),s.nx))
        for i in range(len(y)): o[i,e[i]*(s.k-1):e[i]*(s.k-1)+s.k]=s.ev1((y[i]-s.br[e[i]])/L)[0]
        return o
    def fields(s,h):
        th=h-h@s.A.T; E=np.exp((th*th*s.xi)@s.I1.T); G1=1/(E@s.AC); G=E*G1[:,None]; return th,G,G@s.A.T
    def rhs(s,h,jac=False):
        th,G,B=s.fields(h); up=B-s.x>=0; hx=np.where(up,h@s.D.T,h@s.DL.T); f=(B-s.x)*hx+(G-B)*th*s.xi
        if not jac: return f
        I=np.eye(s.nx); dth=I-s.A; q=s.I1@((2*th*s.xi)[:,:,None]*dth)     # d log E
        lg=q-np.einsum('i,ti,tij->tj',s.AC,G,q)[:,None,:]; dG=G[:,:,None]*lg; dB=s.A@dG
        J=np.where(up[:,:,None],(B-s.x)[:,:,None]*s.D,(B-s.x)[:,:,None]*s.DL)+(hx-th*s.xi)[:,:,None]*dB+(th*s.xi)[:,:,None]*dG+((G-B)*s.xi)[:,:,None]*dth; return f,J
    def lin(s,h): f,J=s.rhs(h,True); return f,sp.block_diag(list(J),format='csr')
    def newton(s,h,H,it=40,tol=1e-9,verb=True,amax=1.):
        """Newton with the natural (affine invariant) step control: |J^-1 F(new)| must fall"""
        from blk import BLK
        w=lambda d:np.sqrt((d[:-1]**2).mean())+abs(d[-1])
        nd=np.inf
        for i in range(it):
            pnd=nd; f,J=s.rhs(h,True); ht=s.Dt@h; R=ht/H-f; r=np.sqrt((R**2).mean()); ph=ht.ravel()/np.linalg.norm(ht); B=BLK(s,H,J,-(ht/H**2).ravel(),ph); d=B.solve(-np.r_[R.ravel(),0]); nd=w(d)
            if verb: print('  it %d res %.3e step %.3e P %.9f lin %.0e %d'%(i,r,nd,2*H,B.err,B.nit),flush=True)
            if nd<tol or nd<1e-5 and nd>.3*pnd: return h+d[:-1].reshape(h.shape),H+d[-1],True
            a=min(amax,.2*H/max(abs(d[-1]),1e-99),1./max(np.abs(d[:-1]).max(),1e-99))
            while True:
                h2=h+a*d[:-1].reshape(h.shape); H2=H+a*d[-1]
                with np.errstate(all='ignore'): R2=s.Dt@h2/H2-s.rhs(h2)
                if np.isfinite(R2).all():
                    nb=w(B.solve(-np.r_[R2.ravel(),0],it=1))
                    if nb<(1-a/4)*nd or nd<1e-6 and a==1.: break
                a/=2
                if a<1e-3: print('  stall'); return h,H,False
            h,H=h2,H2
            if verb and a<1: print('      damp %.3g'%a)
        return h,H,False
    def t(s,H):   # t at nodes, spectral integral of W
        k=np.fft.fftfreq(s.nt,1/s.nt); w=np.fft.fft(s.W)/s.nt; k0=k.copy(); k0[0]=1; g=w/(2j*np.pi*k0); g[0]=0; return H*(s.sg+np.real(np.fft.ifft(g)*s.nt)-np.real(g.sum()))
    def cone(s,h,H):
        th,G,B=s.fields(h); a=G@s.eC-1; pc=h@s.AC; F=(s.Dt@pc)/H; mu=1-B/G; fl=(s.De@(1/(1+a)))/H-((1+F**2)/(1+a)-1); am=(a*s.W).mean()
        return dict(a=a,am=am,F=F,th=th,G=G,B=B,mu=mu,Th=th@s.eC,flux=abs(fl).max(),P1a=2*H*(1-am),ph=h@s.A.T)
    def tails(s,h):
        V=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.z-1),np.arange(s.k)))); o=[]
        for e in range(s.ne): c=h[:,e*(s.k-1):e*(s.k-1)+s.k]@V.T; o.append(abs(c[:,-3:]).max())
        f=np.abs(np.fft.fft(h*np.exp(-1j*np.pi*s.sg)[:,None],axis=0)); return max(o),f[s.nt//2-3:s.nt//2+3].max()/f.max()
    def modes(s,h,H,z0,k=14):
        """rates z near z0: perturbation e^{zt}d(t,x), d antiperiodic, (J-Dt/H)d=z d; shift and invert"""
        from blk import BLK
        n=h.size; B=BLK(s,H,s.rhs(h,True)[1],np.zeros(n),np.zeros(n),z=z0,corner=1.); w,V=sla.eigs(sla.LinearOperator((n,n),lambda v:-B.raw(np.r_[v.ravel(),0])[:-1],dtype=complex if np.iscomplexobj(z0) else float),k=k,which='LM',tol=1e-10); z=z0+1/w; o=np.argsort(-z.real); return z[o],V[:,o]
def interp(s0,h0,H0,s1):
    """solution on grid s0 to grid s1 (both with their own warps)"""
    t0=s0.t(H0)/H0; t1=s1.t(H0)/H0; from scipy.interpolate import make_interp_spline
    q=np.r_[t0-1,t0,t0+1,t0+2]; hh=np.vstack([-h0,h0,-h0,h0]); return make_interp_spline(q,hh,k=9,axis=0)(t1)@s0.ev(np.minimum(s1.x,s0.X1)).T
def save(f,s,h,H): np.savez(f,h=h,H=H,W=s.W,ne=s.ne,k=s.k,eps=s.eps,p=s.p,X1=s.X1)
def load(f): z=np.load(f); return S(len(z['h']),int(z['ne']),int(z['k']),float(z['eps']),int(z['p']),z['W'],float(z['X1'])),z['h'],float(z['H'])
