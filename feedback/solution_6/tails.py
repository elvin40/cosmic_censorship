"""last Chebyshev coefficients of h per x element, and last coefficient per time element. usage: tails.py states"""
from solver import *; np.set_printoptions(precision=1,linewidth=230)
for f in sys.argv[1].split(','):
    s,h,H=load(D0+'/st/'+f); Vi=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.o.z-1),np.arange(s.k)))); T=np.array([[abs(h[i,1:,e*(s.k-1):e*(s.k-1)+s.k]@Vi.T[:,-2:]).max() for e in range(s.ne)] for i in range(s.N)]); print(f,'x',T.max(0)); Vt=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.cc-1),np.arange(s.q+1)))); tt=abs(np.einsum('j,ijk->ik',Vt[-1],h)).max(1); print('  t',tt[::4],'max',tt.max())
