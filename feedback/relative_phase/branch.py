"""Echoing solutions with a nonzero relative phase of the two target directions: F(t+H,x)=e^{i al}F(t,x), F complex, Ric=2Re(dF dF*)/rho^2, rho=1-ka|F|^2 (curvature -4ka).
h=(xF)_x; h_t=(gb/g1-x)h_x+(g-gb)/x F'x/g1.. +2ka x F*/rho[(gb/g1)F_x^2-(F_t+xF_x)F_x], log g=int x|F_x|^2/rho^2.
Unknown: Re h, Im h on nt x nx (Fourier in t/H, factor e^{i al t/H} removed), om=1/H, al, ka. Conditions: time phase, rotation phase, amplitude eps of the out-of-line part.
branch.py NT NX eps1,eps2,..."""
from normal import *
def res(o,hr,hi,tr,ti,ka):
    """rows t; hr.. (m,nx); tr,ti = h_t. returns real residuals; real arithmetic only (complex step allowed)"""
    x=o.x; A=(o.J/np.where(x>0,x,1)[:,None]); A=A0
    fr,fi,ar,ai,ptr,pti=[q@A.T for q in (hr,hi,hr,hi,tr,ti)]; br,bi=hr@o.B1.T,hi@o.B1.T; rho=1-ka*(fr*fr+fi*fi)
    g=np.exp((x*(br*br+bi*bi)/rho**2)@o.J.T); gb=g@o.Am.T; g1=gb[:,-1:]; m=g@o.B2.T; c=gb/g1
    cr,ci=ptr+x*br,pti+x*bi; Sr=c*(br*br-bi*bi)-(cr*br-ci*bi); Si=2*c*br*bi-(cr*bi+ci*br); k=2*ka*x/rho   # S; times conj F
    return tr-((c-x)*(hr@o.D.T)+m*x*br/g1+k*(fr*Sr+fi*Si)), ti-((c-x)*(hi@o.D.T)+m*x*bi/g1+k*(fr*Si-fi*Sr))
class P:
    def __init__(s,nt,nx):
        global A0; s.nt,s.nx=nt,nx; s.o=dss.X(nx); A0=s.o.A(1.); k=np.fft.fftfreq(nt,1/nt); k[abs(k)==nt/2]=0; s.Dt=np.real(np.fft.ifft(2j*np.pi*k[:,None]*np.fft.fft(np.eye(nt),axis=0),axis=0)); s.n=nt*nx
    def split(s,u): return u[:s.n].reshape(s.nt,s.nx),u[s.n:2*s.n].reshape(s.nt,s.nx),u[-3],u[-2],u[-1]
    def F(s,u):
        a,b,om,al,ka=s.split(u); r=res(s.o,a,b,om*(s.Dt@a-al*b),om*(s.Dt@b+al*a),ka); return np.r_[r[0].ravel(),r[1].ravel()]
    def J(s,u):
        a,b,om,al,ka=s.split(u); ta,tb=om*(s.Dt@a-al*b),om*(s.Dt@b+al*a); nt,nx,n=s.nt,s.nx,s.n; e=1e-30j; J=np.zeros((2*n,2*n+3)); B=np.zeros((4,2,nt,nx,nx))
        for v in range(4):
            for j in range(nx):
                w=[a+0j,b+0j,ta+0j,tb+0j]; w[v][:,j]+=e; r=res(s.o,*w,ka); B[v,0,:,:,j]=r[0].imag/1e-30; B[v,1,:,:,j]=r[1].imag/1e-30
        ix=np.arange(nt)
        for c in range(2):
            R=[np.zeros((nt,nx,nt,nx)) for _ in range(2)]
            for v in range(2): R[v][ix,:,ix,:]+=B[v,c]
            R[1][ix,:,ix,:]-=om*al*B[2,c]; R[0][ix,:,ix,:]+=om*al*B[3,c]
            R[0]+=om*np.einsum('ik,iab->iakb',s.Dt,B[2,c]); R[1]+=om*np.einsum('ik,iab->iakb',s.Dt,B[3,c])
            for v in range(2): J[c*n:c*n+n,v*n:v*n+n]=R[v].reshape(n,n)
        for q in range(3): w=u+0j; w[2*n+q]+=e; J[:,2*n+q]=s.F(w).imag/1e-30
        return J
    def newton(s,u,C,rhs,it=15,tol=1e-9,verb=False):
        for i in range(it):
            R=np.r_[s.F(u),C@u-rhs]; d=np.linalg.solve(np.vstack([s.J(u),C]),-R); u=u+d
            if verb: print('   ',i,'%.2e %.2e'%(abs(R).max(),abs(d).max()),flush=True)
            if abs(d).max()<tol: return u,abs(R).max()
        raise RuntimeError('no convergence %g'%abs(d).max())
def tan(s,u):
    a,b,om,al,ka=s.split(u); z=np.zeros(3); return np.r_[(s.Dt@a-al*b).ravel(),(s.Dt@b+al*a).ravel(),z],np.r_[-b.ravel(),a.ravel(),z]
if __name__=='__main__':
    nt,nx=int(sys.argv[1]),int(sys.argv[2]); eps=[float(a) for a in sys.argv[3].split(',')]; s=P(nt,nx); h,x,PP,ev=load('1'); bg=BG(h,x,PP).on(s.o,ev); H=PP/2; ts=np.arange(nt)/nt*H
    # check: k=0 solution in complex form, F=Phi e^{-i pi t/H} e^{i pi t/H}
    f=bg.h(ts); 
    def lin(ka,f):          # Phi arclength -> F on real axis
        Ph=f@A0.T; q=np.sqrt(ka); F=np.tanh(q*Ph)/q; return F+(f-Ph)*(1-ka*F*F)     # h=F+xF_x
    kc=.0760262; H0=lin(kc,f); ph=np.exp(-1j*np.pi*np.arange(nt)/nt)[:,None]
    # critical normal mode
    op=Op(nx,0); m=512; M=flow(op,bg,-4*kc,m,full=True); w,V=np.linalg.eig(M[-1]); i=[j for j in np.argsort(abs(w+1)) if 1][:2]; print('multipliers near -1',w[i])
    n=len(M); y=np.real(V[:,i[0]]); 
    # remove isometry part: isometry normal field sinh(2 q Phi) ; choose vector in the 2-space orthogonal to it at t=0
    q=np.sqrt(kc); iso=lambda f:(lambda Ph:(np.sinh(2*q*Ph)+(f-Ph)*2*q*np.cosh(2*q*Ph)))(f@A0.T); v0=iso(f[:1])[0]; Vs=np.real(V[:,i]); 
    chi=[]; idx=[round(j*m/nt) for j in range(nt)]
    for z in (np.real(V[:,i[0]]),np.real(V[:,i[1]])): chi.append(np.array([M[j]@z for j in idx]))
    nI=iso(f); nI/=np.linalg.norm(nI); chi=[c-(c*nI).sum()*nI for c in chi]; c=max(chi,key=np.linalg.norm); c/=abs(c).max()
    Ph=f@A0.T; F=np.tanh(q*Ph)/q; r=1-kc*F*F; Y=c@A0.T; dG=r*Y; dh=dG+r*(c-Y)-2*kc*F*(f-Ph)*r*Y    # F normal = i rho Y, h=(xF)_x
    U=lambda z:np.r_[z.real.ravel(),z.imag.ravel()]
    base=U(H0*ph); d=U(1j*dh*ph); u=np.r_[base,1/H,np.pi,kc]; amp=np.r_[d/(d@d),0,0,0]; print('residual of the line solution',abs(s.F(u)).max())
    t1,t2=tan(s,u); t1/=np.linalg.norm(t1); t2/=np.linalg.norm(t2); us=[u]; es=[0.]
    for e in eps:
        g=(us[-1]+np.r_[d*e,0,0,0] if len(us)==1 else us[-1]+(us[-1]-us[-2])*(e-es[-1])/(es[-1]-es[-2]))
        a1,a2=tan(s,us[-1]); a1/=np.linalg.norm(a1); a2/=np.linalg.norm(a2); C=np.array([a1,a2,amp]); rh=np.array([a1@g,a2@g,amp@u+e])
        try: v,rr=s.newton(g,C,rh)
        except Exception as ex: print('eps',e,ex); break
        us.append(v); es.append(e); a,b,om,al,ka=s.split(v); F=(a+1j*b)@A0.T; rho=1-ka*abs(F)**2; Fc=F[:,0]*np.exp(1j*al*np.arange(nt)/nt)
        fc=np.fft.fft(a+1j*b,axis=0)/nt; en=np.linalg.norm(fc,axis=1); k0=np.argmax(en); print('eps %.3f kappa %.7f H %.6f alpha %.6f rot.rate (al+2pi k0)/H %.5f | center |F| min %.4f max %.4f | part outside one harmonic %.4f res %.1e tail %.1e'%(e,ka,1/om,al,(al+2*np.pi*(np.fft.fftfreq(nt,1/nt)[k0]))*om,abs(Fc).min(),abs(Fc).max(),np.sqrt(1-en[k0]**2/(en**2).sum()),rr,en[nt//2]/en.max()),flush=True); np.savez('branch_%d_%d.npz'%(nt,nx),u=np.array(us),e=np.array(es))
