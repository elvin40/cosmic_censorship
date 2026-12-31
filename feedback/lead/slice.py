"""Restart family: outgoing slice at u0 of runs at p0 and p0+delta*e_k (k = A, i, j). Family h = h0 + a*DA + b*DI + c*DJ (differences per unit parameter: a in A, b in i, c in j). Saves slice_<N>.npz"""
from fix import *; from scipy.interpolate import CubicSpline
U0,P,DEL=1.9,(2.71815,1.94466,1.8320),(2e-4,1e-4,4e-4); RS=np.r_[0,np.linspace(.0005,1,1200)]
def sl(A,i,j,N):
    r=fgrid(N);r=r[r<5.6];o=run(r,data(pt(i,j),A,r),np.array([U0]),.9,False,.5); return o
def at(A,i,j,N):
    """slice at exactly u0: linear interpolation between the first stored step >= u0 and the step before is avoided by storing two snapshots around u0"""
    r=fgrid(N);r=r[r<5.6];h=data(pt(i,j),A,r);H=run(r,h,NS,.9)[3];k=np.searchsorted(H[:,0],U0);us=H[k-2:k+2,0];S=run(r,h,us,.9,False)[4]; X=[]
    for q in S:
        m=np.isfinite(q[0]);x,y=q[0][m],q[1][m];y0=y[0]+(y[0]-y[1])*x[0]/(x[1]-x[0]);X.append(CubicSpline(np.r_[0,x],np.r_[y0,y])(RSC))
    w=[np.prod([(U0-us[b])/(us[a]-us[b]) for b in range(4) if b!=a]) for a in range(4)]; return sum(a*b for a,b in zip(w,X)),x[-1]
if __name__=='__main__':
    N=int(sys.argv[1]); r=fgrid(N);r=r[r<5.6];h=data(pt(*P[1:]),P[0],r);q=run(r,h,np.array([U0]),.9,False)[4][0];m=np.isfinite(q[0]);R=q[0][m][-1]*.985
    s=np.linspace(0,1,2401);RSC=R*(.25*s+.75*s**3)
    B=at(*P,N)[0];D=[]
    for k in range(3):
        p=list(P);p[k]+=DEL[k];q=list(P);q[k]-=DEL[k];D.append((at(*p,N)[0]-at(*q,N)[0])/(2*DEL[k]))
    np.savez('slice_%d.npz'%N,r=RSC,B=B,D=np.array(D),P=P,U0=U0); print(N,'rmax',R,B[[0,300,800,1600,-1]],*[d[[0,300,800,1600,-1]] for d in D])
