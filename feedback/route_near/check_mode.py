"""eigenvector of the leading l=2 mode: Chebyshev decay, residual, and growth of random smooth data. args: sol M steps kind l"""
from near import *; from sub import leading
n,M,st=map(int,sys.argv[1:4]); kind=sys.argv[4]; l=int(sys.argv[5]); o=Op(n,M); Y=halfmap(o,kind,l,st,HERE+'/data/map_%d_%s%d_M%d_s%d.npz'%(n,kind,l,M,st)); b=len(Y)//M
r,v,w=leading(o,Y,32,4,8); c=abs(v[:,0].reshape(b,M)); c/=c.max(); print('rate %.6f phase/pi %.5f residual %.1e'%r[0]); print('Chebyshev coefficients of F (and K) at degree 0,20,40,...:'); print(np.array2string(c[:,::20],precision=0,formatter={'float':lambda q:'%.0e'%q},max_line_width=200))
C=np.kron(np.eye(b),o.Vi)@Y@np.kron(np.eye(b),o.V); rng=np.random.default_rng(0)
for q in range(2):
    a=np.zeros((b,M)); a[:,:6]=rng.normal(size=(b,6)); a=a.ravel(); s=[]
    for i in range(6): a=C@a; s.append(np.log(np.linalg.norm(a))/o.H); 
    print('random degree-5 data: growth of log norm per unit t, half period by half period:',np.round(np.diff(np.r_[0,s]),3))
