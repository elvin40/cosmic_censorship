"""Coefficient b of the non-smooth branch at the future light cone H of solution 1 (Choptuik), for axial modes (and the test field).
Log-null coordinates U=-log(-u), V=log v, z=U+V. Background from the RT series (modes/polar.py) at the spacelike line v/|u|=e^z1 slightly outside
the past cone N, then characteristic evolution in z with a Fourier grid in V over half an echo. -ds^2 part: W dU dV, E=W/r^2, y=log E, rho=log r.
Only covariant quantity used for b: G=F_UU-(log W)_U F_U = (w_U)^2 F_ww. usage: echo_b.py N n z1 zmax h l kind"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../modes'); sys.dont_write_bytecode=True
from polar import *
from scipy.interpolate import barycentric_interpolate as bi
D1=2*np.pi*mu                                        # half echo in U
def bg_out(U,z1):
    """RT fields for xi>1 (inside the convergence ellipse)"""
    q=np.exp(z1); xi=(1+q)/(1-q); lT=-U+np.log((1-q)/2)        # -T=(|u|-v)/2
    tau=-lT/mu; e=lambda i,x: np.array([ev_(C[i],t,x) for t in tau])
    a,b,Bm,w4,w4p=e(0,xi),e(1,xi),-e(1,-xi),e(3,xi),-e(3,-xi); h=1+xi*(a-b-Bm)/(2*mu)   # X/R=h
    bm,bp,nm,npp=1-xi*b/mu,1-xi*Bm/mu,xi*w4/mu,xi*w4p/mu; f=q/(1+q); g=1/(1+q)
    E=4*f*g*h*h; return dict(y=np.log(E),rV=bp*f,rU=-bm*g,pV=npp*f,pU=-nm*g)
def ev_(c,t,x):
    n=np.arange(N_); th=np.arccosh(abs(x)); T=np.cosh(n*th)*np.sign(x)**n
    return ((np.exp(.5j*t*np.arange(M_))@(c*W))@T).real
M_,N_=C[0].shape
def mode(l,n,N,z1,kind='axial',which=0):
    """interior eigenfunction and its values F,F_V,F_U (factor |u|^{p0(1+nu)} removed) at U_j=j D1/N on the line z=z1"""
    S=Sys(n); m=4; h=2*np.pi/N/m; A=lambda s:S.gen(s,l,kind,P0); Y=np.eye(n); Ys=[Y]
    for i in range(N*m):
        A1,A2=[mu*A((i+.5+e)*h) for e in (-np.sqrt(3)/6,np.sqrt(3)/6)]; Y=sl.expm(h/2*(A1+A2)+np.sqrt(3)/12*h*h*(A2@A1-A1@A2))@Y
        if (i+1)%m==0: Ys.append(Y)
    w,v=np.linalg.eig(Y); i=np.argsort(-abs(w))[which]; w0=w[i]; f0=v[:,i]; nu=-np.log(w0+0j)/K; sg=1
    s1=1+np.exp(z1); k=l+1; out=[]; x=S.s; Vi=np.linalg.inv(S.V)
    val=lambda g:Ch.chebval(2*s1-1,Vi@g); 
    for j in range(N):
        f=Ys[j]@f0; Af=A(2*np.pi*j/N)@f; t=D1*j/N; e=np.exp(p1(nu)*t)      # Ftilde~e^{-nu P0 t}: divide by the decay factor
        F=s1**k*val(f); Ft=s1**k*val(Af); Fs=s1**(k-1)*k*val(f)+s1**k*val(S.D@f); out.append([e*F,e*(s1-1)*Fs,e*(Ft-P0*F+(s1-1)*Fs)])
    f1=max(abs(np.exp(p1(nu)*D1*j/N)*val1(Vi,Ys[j]@f0)) for j in range(N)); return nu,sg,np.array(out).T/f1
p1=lambda nu:nu*P0
val1=lambda Vi,g:Ch.chebval(1.,Vi@g)
def run(N=64,n=36,z1=-5.,zmax=22.,h=.004,l=2,kind='axial',which=0,verb=True):
    global P0,bg_out
    c={'axial':-3,'test':1,'flat':0}[kind]; L=l*(l+1); U=D1*np.arange(N)/N
    if kind=='flat':                                 # exact l=2 solution smooth at N: F=g''-3g'/r+3g/r^2, g=|u|^m, m=nu+3, degree nu=0.5
        P0=1.; o=np.ones(N); nu,sg,m=.5,1,3.5; q=np.exp(z1); r=(1+q)/2; s=1.5
        def bg_out(U,z1): o=np.ones(len(U)); q=np.exp(z1); return dict(y=o*np.log(4*q/(1+q)**2),rV=o*q/(1+q),rU=-o/(1+q),pV=0*o,pU=0*o)
        f=lambda q:(lambda r:m*(m-1)-3*m/r+3/r**2)((1+q)/2); d=(f(q+1e-5)-f(q-1e-5))/2e-5; F,FV,FU=o*f(q),o*q*d,o*(-s*f(q)+q*d)   # F=|u|^s f(v/|u|)
    else: nu,sg,(F,FV,FU)=mode(l,n,N,z1,kind,which); s=P0*(1+nu)
    b=bg_out(U,z1)
    # V=z1-U; order arrays by V grid: V_j=z1-U_j. F=|u|^s*(periodic up to sign sg), |u|=e^{z1... }: use e^{s V} factor: |u|=e^{V-z}
    # stored: X with F=e^{sV}X. At z1 |u|^s=e^{sV}e^{-s z1}; overall factor dropped consistently below
    k=2*np.pi*np.fft.fftfreq(N,D1/N); ph={1:np.ones(N),-1:np.exp(1j*np.pi*U/D1)}; ks={1:k,-1:k+np.pi/D1}
    def dV(f,sig): g=f/ph[sig]; q=np.fft.fft(g); q[N//2]=0; return -(np.fft.ifft(1j*ks[sig]*q)*ph[sig])     # arrays indexed by U_j at fixed z: d/dV=-d/dU_j
    Fz=np.exp(-s*z1); st=[b['y'],None,b['rV'],b['rU'],b['pV'],b['pU'],F*Fz,FV*Fz,FU*Fz,None]
    # y_U, G at z1: from RT derivatives. y_z at fixed V by differencing the line z1 in z (background is analytic)
    e=1e-3; yy=[bg_out(U+m*e,z1+m*e)['y'] for m in (-2,-1,1,2)]; st[1]=(yy[0]-8*yy[1]+8*yy[2]-yy[3])/12/e
    E=np.exp(st[0]); mh=1+4*st[3]*st[2]/E; lWU=st[1]+2*st[3]
    # check cross derivatives (sign of phi_U) and constraint
    f1=[bg_out(U+m*e,z1+m*e) for m in (-2,-1,1,2)]; pUV=-(st[3]*st[4]+st[2]*st[5]); chk=abs((f1[0]['pV']-8*f1[1]['pV']+8*f1[2]['pV']-f1[3]['pV'])/12/e-pUV).max()/max(abs(pUV).max(),1e-300)
    rUU=(f1[0]['rU']-8*f1[1]['rU']+8*f1[2]['rU']-f1[3]['rU'])/12/e; chk2=abs(rUU-(lWU*st[3]-st[3]**2-st[5]**2)).max()
    # F_UU at z1: d/dz at fixed V of F_U = S-(d_V at fixed z)F_U
    SF=-(L+c*mh)*E*st[6]/4; FUU=SF-(dV(st[8],sg)+s*st[8]); st[9]=FUU-lWU*st[8]
    def rhs(Y):
        y,yU,rV,rU,pV,pU,F,FV,FU,G=Y; E=np.exp(y); rr=rU*rV; pp=pU*pV; rUV=-2*rr-E/4; pUV=-(rU*pV+rV*pU); yUV=6*rr+E-2*pp; mh=1+4*rr/E; lU=yU+2*rU; lUV=2*rr+E/2-2*pp
        rUU=lU*rU-rU**2-pU**2; mU=4/E*(rUU*rV+rU*rUV-yU*rr); S=-(L+c*mh)*E*F/4
        SG=-E/4*((L+c*mh)*(FU-2*rU*F)+c*mU*F)-lUV*FU
        return np.array([yU,yUV-dV(yU,1),rUV,rUV-dV(rU,1),pUV,pUV-dV(pU,-1),FU,S,S-dV(FU,sg)-s*FU,SG-dV(G,sg)-s*G])
    Y=np.array(st,complex); z=z1; res=[]; nst=int(round((zmax-z1)/h)); h=(zmax-z1)/nst
    for i in range(nst+1):
        if i%(nst//12)==0:
            y,yU,rV,rU,pV,pU,F,FV,FU,G=Y; m=(1+4*rU*rV/np.exp(y)).real; a=((pV**2/rV).mean()/rV.mean()).real; con=abs(((-dV(rU,1)+(-2*rU*rV-np.exp(y)/4))-((yU+2*rU)*rU-rU**2-pU**2))).max()/abs(rU).max()
            B=G*np.exp(s*z); res.append((z,m.max(),a,abs(B).max(),B[0],abs(F).max()))                     # |u|^{-s}e^{sV}=e^{sz}
            if verb: print('  z %6.2f mu_max %.3e a+ %.8e  max|B2| %.8f  max|F| %.6f  constraint %.1e'%(z,m.max(),a,abs(B).max(),abs(F).max(),con),flush=True)
        if i==nst: break
        k1=rhs(Y);k2=rhs(Y+h/2*k1);k3=rhs(Y+h/2*k2);k4=rhs(Y+h*k3); Y=Y+h/6*(k1+2*k2+2*k3+k4); z+=h
    y,yU,rV,rU,pV,pU,F,FV,FU,G=Y; B2=G*np.exp(s*z)
    # solve D_UU-h(U)D_U=G for D=|u|^s B(U): U-grid at fixed z. h(U)=(log W)_U
    hU=yU+2*rU; I=np.eye(N); DU=np.array([-dV(I[i],sg) for i in range(N)]).T-s*I                          # d/dU on e^{-sU}(...)
    B=np.linalg.solve(DU@DU-np.diag(hU)@DU,B2)
    if kind=='flat': print('CONTROL flat, nu=.5: |B| computed %.8f exact %.8f'%(abs(B).mean(),8.75)); return
    if verb: print(' ',kind,'l',l,'nu %.6f%+.6fi'%(nu.real,nu.imag),'checks phi_UV %.1e Raych %.1e'%(chk,chk2)); print('  mean (log W)_U/(-p0) = %.9f -> 1-a+'%(-hU.mean().real/P0)); print('  singular branch F_sing=|u|^(p0(1+nu)) B(U): max|B| %.7f min|B| %.7f (mode normalised: max|F r-scaled| on N =1)'%(abs(B).max(),abs(B).min()))
    print('RESULT N %d n %d z1 %.2f zmax %.1f h %.4f %s l=%d nu %.7f%+.7fi a+ %.6e max|B2| %.8f rms B %.8f rms F_H %.8f'%(N,n,z1,zmax,h,kind,l,nu.real,nu.imag,((pV**2/rV).mean()/rV.mean()).real,abs(B2).max(),np.sqrt((abs(B)**2).mean()),np.sqrt((abs(F)**2).mean())),flush=True)
    return nu,B,B2,F
if __name__=='__main__':
    a=sys.argv[1:]; run(int(a[0]),int(a[1]),float(a[2]),float(a[3]),float(a[4]),int(a[5]),a[6])
