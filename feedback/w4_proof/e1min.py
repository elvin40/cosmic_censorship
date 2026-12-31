# numerical minimum of E1(f,h)/(K2(f)K2(h)) in the g-representation, and of W4/K2^2, for comparison with ORDER_PROOF 6.5 and with the proved constants
import numpy as np
from gform import tensor
from scipy.linalg import eigh
for lab,e in (('V=1, 28 cells to x=2000',np.geomspace(1,2000,29)),('limit problem',np.concatenate([[0],1.5**np.arange(26)])/1.5**17)):
    I,k=tensor(e);n=len(k);rng=np.random.default_rng(0);best=9;T=I.reshape(n,n,n,n);T=(T+T.transpose(1,0,2,3))/2;T=(T+T.transpose(0,1,3,2))/2
    for t in range(6):
        h=rng.standard_normal(n)/np.sqrt(k)
        for it in range(200):
            A=2*np.einsum('ijkl,k,l->ij',T,h,h)/(k@h**2)-np.diag(k);w,Y=eigh(A,np.diag(k));h=Y[:,0]
        best=min(best,w[0])
    print(lab,'min E1/(K2 K2) = %.4f'%best)
