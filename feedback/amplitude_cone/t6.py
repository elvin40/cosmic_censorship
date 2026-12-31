"""Floating point: s^'=(E-s^)^2/E-2P s^, E=((w(1+P)-K)/(w+K))^2 (s^=sigma/R^2, xi derivative). Margin of  s^(1+K)^2 > q^2(1+cP/2q)^(2/c), c=3+1/K, against xi."""
import numpy as np
from scipy.integrate import solve_ivp
def run(K,X=30,d=.02):
    q=1-K
    def f(x,y):
        w,P,s=y; E=((w*(1+P)-K)/(w+K))**2; return [2*K*(1-w)+P*w*(w*w/K+2*w-1),-2*q*P-P*P*(1+2*w+w*w/K),(E-s)**2/E-2*P*s]
    # center: Y=1/P=xi+(q+K)xi^2.. ; w=K xi+..: get series numerically by starting very small
    e=1e-5; Y=e+(q+K)*e*e; ev=lambda x,y:y[2]-1e3; ev.terminal=True
    w2=(-2*K*K+K*(q+K)+2*K*K)/3
    r=solve_ivp(f,[e,X],[K*e+w2*e*e,1/Y,0],rtol=1e-11,atol=1e-16,method='LSODA',dense_output=True,events=ev); return r
def marg(K,y): w,P,s=y; q=1-K;c=3+1/K; return s*(1+K)**2/(q*q*(1+c*P/(2*q))**(2/c))-1
if __name__=='__main__':
    for K in (1/3,.5,.53,.5345,.535,.5375,.54,.545,.55,.56,.5761319757,.6,.7,.8,.9,.97,.99,.999):
        r=run(K); x=np.linspace(.5,r.t[-1],3000); y=r.sol(x); m=np.where(y[0]>1,marg(K,y),-9); j=m.argmax() if r.t[-1]>29 else (m>.3).argmax()
        i=(m>0).argmax(); ip=(y[1]/(2*(1-K))<.013).argmax(); p=y[1][ip]/(2*(1-K)); print('K %.4f best margin %+.4f at xi %.2f; first positive xi %.2f; w %.4f P %.5f s %.4f end %.2f| y=(w-1)/p at p=.013: %.2f'%(K,m[j],x[j],x[i] if m[i]>0 else -1,y[0][j],y[1][j],y[2][j],r.t[-1],(y[0][ip]-1)/p))
