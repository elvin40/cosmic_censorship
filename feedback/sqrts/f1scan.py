import numpy as np
from scipy.optimize import minimize
L=np.log
def Ginv(th):  # min of int (th+2t)g^2 given u=int g, c=int t g
    a=L((th+2)/th)/2;b=(1-th*a)/2;c=(.5-th*b)/2;return np.linalg.inv(np.array([[a,b],[b,c]]))
def ev(x):
    k,t,h,th=x
    if not 0<th<4: return -9
    A=np.array([[k-1/8,(t-1)/2],[(t-1)/2,h]])
    Q2=np.array([[4-th,(2*2-2*h)/2,-t/2],[(4-2*h)/2,2-t-h,(t-2-2*k)/2],[-t/2,(t-2-2*k)/2,3*k]])
    M=np.array([[1,0],[1,-1.]]) # (u,b)=M(u,c)
    q=np.array([[th+h,t/2],[t/2,k]]);Q1=Ginv(th)-M.T@q@M
    return min(np.linalg.eigvalsh(A)[0],np.linalg.eigvalsh(Q2)[0],np.linalg.eigvalsh(Q1)[0]/5)
if __name__=='__main__':
    b=(-9,)
    for s in range(60):
        g=np.random.default_rng(s);r=minimize(lambda x:-ev(x),[g.uniform(0,2),g.uniform(-1,2),g.uniform(0,2),g.uniform(.5,3.5)],method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-9,fatol=1e-10))
        if -r.fun>b[0]: b=(-r.fun,r.x)
    print(b)
