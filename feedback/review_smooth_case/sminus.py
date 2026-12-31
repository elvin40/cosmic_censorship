"""Homogeneous interior, self-similar C^{1/2} continuation with the critical amplitude: orbit tends to S-(rho=X=1/(2(1+k))), mu->1/2, no trapped sphere for u<0."""
from ext import *
k=3**-.5;q=2/3; lo=edge(k,1,-1.,20.); 
for c in (lo-1e-3,lo,lo+1e-3):
    s=run(k,c,L=60); r,X=s.y; P=k+q*X; g=P*P/(1-q*r)+q*X*X/r; mu=g/(1+g); i=np.argmin(np.hypot(r-1/(2*(1+k)),X-1/(2*(1+k)))); print('C %.8f closest to S- : mu %.6f at log z %.2f, max mu up to there %.4f, end (rho,X)=%s mu %.4f'%(c,mu[i],s.t[i],mu[:i+1].max(),np.round(s.y[:,-1],4),mu[-1]))
print('mu(S-) formula: g=(1+k)/2+(1-k)/2=1, mu=1/2')
