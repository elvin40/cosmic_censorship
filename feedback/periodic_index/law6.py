"""Check on the field: b(h,h')=q_h'-2(log(1+a))', and the reduced equations; numbers entering the 4-dim model"""
import sys,os; D0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D0+'/../amplitude_branch')
from common import *
for nm,m,ne,k,ep in (('s1el',200,7,12,.05),('s2a',200,10,12,.03)):
    s=BG(nm,m,ne,k,ep); H=s.H; n=s.m; f=np.fft.fftfreq(n,1/n); f[n//2]=0; d=lambda u:np.fft.ifft(2j*np.pi/H*f*np.fft.fft(u)).real
    q=np.array([s.Q(i)@s.hs[i] for i in range(n)]); a=s.a[:n]; bh=np.array([s.hs[i]@s.b(i)@s.f[i] for i in range(n)]); r=d(q)-2*d(np.log(1+a)); w=np.array([s.hs[i]@s.Om@s.f[i] for i in range(n)]); y=s.hs[:n]@s.mean
    J=(s.w*s.xq)@s.VT; P0=[]; 
    for i in range(0,n,n//8): F=s.F(i,0.); v=s.hs[i]; P0.append(v@F@v-(y[i]-J@v)**2)
    print(nm,'defect of law 6 %.1e size %.2f'%(abs(bh-r).max(),abs(bh).max()),'| q_h/(2log(1+a)) range %.3f %.3f'%((q/(2*np.log(1+a))).min(),(q/(2*np.log(1+a))).max()),'| P0(h,h)',np.round(P0,3),'| -omega(h,h\') range',(-w).min(),(-w).max())
