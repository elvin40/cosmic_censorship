"""center field of a full.py solution as odd Fourier coefficients in proper time at the center"""
from full import *
def cen(f,K=40,n=512):
    s,h,H=load(f+'.npz'); N=s.fields(h)[2][:,0]; Z=np.linalg.solve(s.De.toarray()/H-np.eye(s.nt),-2*N); lz=np.log(Z)/H; t=s.t(H)/H; tau=t-lz
    from scipy.interpolate import make_interp_spline
    q=np.concatenate([tau+j for j in (-2,-1,0,1,2)]); v=np.concatenate([h[:,0]*(-1)**j for j in (-2,-1,0,1,2)]); g=np.arange(n)/n; y=make_interp_spline(q,v,k=7)(g); w=np.pi*np.arange(1,2*K,2); c=2/n*np.exp(-1j*np.outer(w,g))@y   # y=Re sum c e^{iwt}
    return c,H
def align(c):  # shift so that the first harmonic is real positive; residual half period sign fixed
    w=np.arange(1,2*len(c),2); return c*np.exp(-1j*np.angle(c[0])*w)
if __name__=='__main__':
    np.set_printoptions(precision=4,suppress=True,linewidth=200)
    for f in ('s2r','s3','s4c'): c,H=cen(f); c=align(c); print(f,2*H,'abs',abs(c[:12]),'tail',abs(c[-3:])); print('   phase',np.angle(c[:12]))
