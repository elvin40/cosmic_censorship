"""half period from the center field alone (no reference ray): fit phi_c(T+H)=-phi_c(T)+c ; windows and u* varied"""
import numpy as np; from scipy.interpolate import CubicSpline; from scipy.optimize import least_squares
z=np.load('chain.npz'); r1,r2=float(z['rC1']),float(z['rC2']); off=-np.log(r1)
def cen(H,scale,u0,us):
    u=u0+scale*H[:,0]; k=np.r_[True,np.diff(u)>0]&(u<us-1e-13); return -np.log(us-u[k])+off,H[k,1]
def smooth(T,y):                                   # least-squares spline, knots every 0.04
    from scipy.interpolate import LSQUnivariateSpline as L; T,i=np.unique(T,return_index=True); y=y[i]; k=np.arange(T[0]+.1,T[-1]-.1,.04); return L(T,y,k,k=3)
for N in (1500,3000):
    u6={1500:.5059824398920787,3000:.5059833676705808}[N]
    for du in (1e-7,1.83e-7,3e-7,6e-7):
        us=u6+du; out=[]
        T2,y2=cen(z['H2'],1.,0.,us); T3,y3=cen(z['H3_%d_hi'%N],r2,float(z['u02']),us); T1=-np.log(us-(z['H1'][:,0]-float(z['u01']))/r1)+off if 0 else None
        S2=smooth(*[a[(T2>6.8)&(T2<13.2)] for a in (T2,y2)]); S3=smooth(*[a[(T3>10.4)&(T3<20)] for a in (T3,y3)])
        for A,a,b,B in ((S2,8.5,9.9,S3),(S2,9.,10.5,S3),(S3,10.5,12.,S3),(S3,10.5,13.6,S3),(S3,12.,14.2,S3),(S3,13.,15.5,S3)):
            s=np.linspace(a,b,200); q=least_squares(lambda p:B(s+p[0])+A(s)-p[1],[3.84,.2]); out.append('%.1f-%.1f: %.4f (%.1e)'%(a,b,q.x[0],np.sqrt(np.mean(q.fun**2))))
        print(N,'u*-u6 %.2e'%du,' '.join(out))
