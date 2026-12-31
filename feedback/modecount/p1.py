"""Prediction from n and H only: the (2n+1)-th zero of nu->J_nu(Z), counted from the largest nu, is the known rate 0 (time derivative of the background), nu0=-H/L0."""
from bessel import *
def Zof(H,j):
    g=lambda Z:rates(Z,H,-1.2)[j]
    return brentq(g,1.3*H,3.2*H)
G={2:.33899,3:.23233,4:.17549,5:None}
if __name__=='__main__':
    for n,(H,m) in D.items():
        for s in (-1,0,1):
            Z=Zof(H,2*n+s); r=rates(Z,H); k=min(len(r),len(m)); print(n,'index',2*n+1+s,'Z %.3f Z/H %.3f'%(Z,Z/H),'rates',np.round(r[:2*n+1],3),'rms on modes %.3f'%np.sqrt(((r[:k]-np.array(m)[:k])**2).mean()))
        print('   measured',m,'time shift',G[n])
