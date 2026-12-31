"""SHARP 8.3: exact threshold A^2/(2 b n^2) for a cap. Outside: w'=tan(theta'/2), w=log b at the antipode. Inside Delta w=1-(A^2/2)e^{-w}. b=1. Trapped section exists iff A^2 above the value at which the inner solution matches value and slope at the edge."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def inner(A2,w0,e):
    s=solve_ivp(lambda t,y:[y[1],1-A2/2*np.exp(-y[0])-y[1]/np.tan(t)],(1e-8,e),[w0,(1-A2/2*np.exp(-w0))*5e-9],rtol=1e-11,atol=1e-13);return s.y[:,-1]
for n in (2,4,7,20,100):
    e=2*np.arcsin(n**-.5);We=np.log(n);sl=-1/np.tan(e/2)
    def f(A2): w0=brentq(lambda w:inner(A2,w,e)[0]-We,We-1e-9,We+40);return inner(A2,w0,e)[1]-sl
    # slope mismatch changes sign at the threshold; for large w0 branch use the smallest root
    g=np.geomspace(.8,3,60)*2*n*n;o=[]
    for a in g:
        try:o.append(f(a))
        except ValueError:o.append(np.nan)
    o=np.array(o);k=[i for i in range(59) if o[i]*o[i+1]<0]
    print('n',n,'threshold A^2/(2bn^2)',[round(brentq(f,g[i],g[i+1])/2/n/n,4) for i in k],'proved lower bound %.4f'%((n-1)**2*(3*n-1)/n/2/n/n))
