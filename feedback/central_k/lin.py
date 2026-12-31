"""Linear response of the central blueshift K_c along Z, without leaving Z. Fields on polynomials in x=r/r_C (background cone), t=-log r_C:
 f = d h at fixed (u,r):  f_t=(B-x)f_x+(g-gb)(f-fbar)/(x g1)+[dgb h_x+(dg-dgb)theta/x]/g1
 d = (displacement of a labeled ray)/r_C: d_t=(B-x)d_x+(1-gb_x/g1)d-dgb/g1 ;  response dK_c=-d_x(t,0)
 k = K on rays:                k_t=(B-x)k_x+(g-gb)/(x g1) ; V-y=int e^{K_c} du, du=2 r_C dt/g1
args: n(1,2,3 or 0 for K=1/3) nx,.. sub periods(half)"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import expm
D=os.path.dirname(os.path.abspath(__file__));P=D+'/../third';os.chdir(P);sys.path.insert(0,P)
import dss
def ss13(nx):                                    # K=1/3: solve in x=r/(u*-u) (exit_echo/ss_spectrum.py), rescale to r_C
    import contextlib; sys.path.insert(0,D+'/../exit_echo'); import ss_spectrum as S
    from scipy.interpolate import BarycentricInterpolator as BI
    from scipy.optimize import brentq
    H,k,o,_,_=S.solve(3**-.5,40); gb=BI(o[0],S.fields(H,o)[3]); xc=brentq(lambda z:float(gb(z))/2-z,.8*o[0][-1],o[0][-1]); return BI(o[0],H)(dss.X(nx).x*xc),k,k*k
def field(n,nx,nt=128):
    if n==3:
        from flo import sampled; return sampled('sol/P3c_K48.npz',nt,nx)
    from load import load,sample
    s,u=load('sol/'+{1:'thr_two',2:'second_K64'}[n]+'.npz'); return sample(s,u,dss.X(nx).x)[0],u[-1],s.info(u)['a']
def ops(o,h):                                    # full A on (f,d), and k-transport
    n=o.nx;x=o.x; b,g,gb=dss.geo(o,h[None]); L=dss.rhs(o,h[None],True)[1][0]; hx=o.D@h; g1=gb[0,-1]; b,g,gb=b[0],g[0],gb[0]
    dg=g[:,None]*(o.J@((2*x*b)[:,None]*o.B1)); dgb=o.Am@dg; F=dss.rhs(o,h[None])[0]
    L=L+np.outer(gb/g1*hx+(g-gb)*b/g1,dgb[-1]/g1)          # remove the change of the reference cone
    T=(gb/g1-x)[:,None]*o.D; q=o.B2@g                      # q=gb_x=(g-gb)/x
    A=np.zeros((2*n,2*n)); A[:n,:n]=L; A[n:,n:]=T+np.diag(1-q/g1); A[n:,:n]=-dgb/g1
    return A,T,q/g1,g1,dg,dgb,hx,b,g,gb
if __name__=='__main__':
    n=int(sys.argv[1]);sub=int(sys.argv[3]);per=int(sys.argv[4]); lam={0:None,1:2.67407,2:2.87742,3:3.0925}[n]; res=[]
    for nx in map(int,sys.argv[2].split(',')):
        o=dss.X(nx); x=o.x
        if n==0: H0,kap,a=ss13(nx); H=1.; nt=4; h_at=lambda t:H0+kap*t
        else:
            h,H,a=field(n,nx); nt=len(h); full=np.r_[h,-h]; nn=len(full); c=np.fft.fft(full,axis=0)/nn; kk=np.fft.fftfreq(nn,1/nn); h_at=lambda t:np.real(np.exp(1j*np.pi/H*t*kk)@c)
        m=nt*sub*4 if n else 64*sub; dt=H/m; s3=np.sqrt(3)/6; h0=h_at(0.); sg=-1 if n else 1
        step=[]; g1s=[]                           # propagators over one half period (even operators in h)
        nb=16; UA=[]; Uk=[]
        for q in range(nb):
            M=np.eye(2*nx); Mk=np.eye(nx+1)
            for i in range(q*m//nb,(q+1)*m//nb):
                Z=[ops(o,h_at((i+.5+z)*dt)) for z in (-s3,s3)]
                A0,A1=Z[0][0],Z[1][0]; M=expm(dt/2*(A0+A1)+np.sqrt(3)/12*dt*dt*(A1@A0-A0@A1))@M
                K=[np.block([[z[1],z[2][:,None]],[np.zeros((1,nx+1))]]) for z in Z]; Mk=expm(dt/2*(K[0]+K[1])+np.sqrt(3)/12*dt*dt*(K[1]@K[0]-K[0]@K[1]))@Mk
            UA.append(M); Uk.append(Mk)
        g1q=[ops(o,h_at(q*H/nb))[3] for q in range(nb)]
        # perturbations: amplitude h, and x^2 bump
        F=np.zeros((2*nx,2)); F[:nx,0]=h0; F[:nx,1]=x*x*np.exp(-8*(x-.5)**2); k=np.zeros(nx+1); k[-1]=1; T=[];R=[];Kc=[];G=[]
        for j in range(nb*per+1):
            T.append(j*H/nb); R.append(-(o.D@F[nx:])[0]); Kc.append(k[0]); G.append(g1q[j%nb])
            F=UA[j%nb]@F; k=Uk[j%nb]@k
            if (j+1)%nb==0: F[:nx]*=sg         # h changes sign after a half period: propagate (-1)^j f, so that dgb keeps the sign
        T,R,Kc,G=map(np.array,(T,R,Kc,G)); I=np.exp(Kc-T)*2/G      # dy/dt
        # V-y: periodic-geometric tail; trapezoid in log variable (16 per half period, smooth)
        from scipy.interpolate import CubicSpline
        cs=CubicSpline(T,np.log(I)); rho=np.exp((1-a)*H); xs,ws=np.polynomial.legendre.leggauss(12)
        seg=np.array([(T[i+1]-T[i])/2*ws@np.exp(cs((T[i]+T[i+1])/2+(T[i+1]-T[i])/2*xs)) for i in range(len(T)-1)])
        tail=seg[-nb:].sum()/(rho-1); eta=np.r_[np.cumsum(seg[::-1])[::-1]+tail,tail]
        print('solution',n,'nx',nx,'steps',m,'<a> %.6f'%a,'measured slope of K_c in log 1/(V-y): %.4f, e=%.4f'%((Kc[-1]-Kc[-1-nb])/np.log(eta[-1-nb]/eta[-1]),a/(1-a)),flush=True)
        print('   t      V-y        K_c     dK_c(ampl)   dK_c*(V-y)  dK_c/log(1/(V-y)) | generic: dK_c*(V-y)')
        for j in range(0,len(T),max(1,nb//2)):
            l=np.log(eta[0]/eta[j]); print('%6.2f %.3e %7.3f %11.4e %11.4e %11.4e | %11.4e'%(T[j],eta[j],Kc[j],R[j,0],R[j,0]*eta[j],R[j,0]/l if l>0 else np.nan,R[j,1]*eta[j]))
        res.append((T,eta,R)); 
        if lam: w=np.abs(R[-nb:])*np.exp(-lam*T[-nb:])[:,None]; print('   growth per half period of |dK_c|: rate %.4f (known %.4f); sign constant over last 3 half periods:'%(np.log(abs(R[-1,0]/R[-1-nb,0]))/H,lam),bool(np.all(np.sign(R[-3*nb:,0])==np.sign(R[-1,0]))))
    if len(res)==2: j=slice(1,None); print('two grids: largest relative difference of dK_c(ampl), relative to running max %.1e'%np.nanmax(abs(res[0][2][j,0]-res[1][2][j,0])/np.maximum.accumulate(abs(res[1][2][j,0]))))
