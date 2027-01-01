"""Frozen core of parameter g at the edge rate lam_e=1-2g+2 sqrt(3g): regular solution P(X) of the linearized equation (ODE system), P X^(1-z_e) -> A (log X - delta) for X -> infinity (double root). delta(g) = wall position ("scattering length")."""
import numpy as np; from corefam import prof,Y0; from scipy.integrate import solve_ivp
def threshold(g,lam=None,y1=30.):
    sol=prof(round(float(g),12)); s=1+g; lam=lam if lam is not None else 1-2*g+2*np.sqrt(3*g); z=np.sqrt(3/g)-1
    def co(y):
        th,la,lb=sol(y); a=np.expm1(la); W=np.exp(lb-y); D=W-1+g; sg=(s-a*W*th)/D; ay=(1+a)*(th*th-a); Wy=W*(a-1); sy=(-(ay*W*th+a*Wy*th+a*W*(sg-th)))/D-sg*Wy/D; Vy=Wy*(sg+a*th)+W*(sy+ay*th+a*(sg-th)); return th,a,W,sg,Vy
    def f(y,u):
        # u: p~=p X^(1-z), i1=(1/X)int p dX, i2=(1/X^2)int int p, m, be all times X^(-z)... p~X^(z-1), I1~X^z, tau~X^z, m~X^z, be~X^z
        p,i1,i2,m,be=u; th,a,W,sg,Vy=co(y); tau=i1-i2; R=W*(1+a)*th; ct=W*((1+a)*th**2-2*a)-a*W+2*R*th; xRx=W*(1+a)*((a-1)*th+(th*th-a)*th+sg-th); V=W*(sg+a*th); cm=xRx-R*(1+a)+V*(1+a); Kp=ct*tau+cm*m+Vy*be   # x K p / X^z... (1/X)*[..]
        return [((lam-2*a*W+1)*p-Kp)/(W-1+g)-(z-1)*p,p-z*i1,i1-(1+z)*i2,2*th*tau-(1+a)*m-z*m,(1+a)*m-z*be]
    e=np.exp(Y0); u0=np.array([1.,1.,.5,0.,0.]); th0=sol(Y0)[0]; u0[3]=2*th0*.5/3; u0[4]=u0[3]/2
    r=solve_ivp(f,(Y0,y1),u0*np.exp(0*Y0),method='DOP853',rtol=1e-11,atol=1e-30,dense_output=True); y=np.array([y1-10,y1]); p=r.sol(y)[0]; A=(p[1]-p[0])/10; return A,y1-p[1]/A,r.sol,z
if __name__=='__main__':
    for g in (.1,.145,.17,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7):
        A,d,sol,z=threshold(g); A2,d2=threshold(g,y1=45.)[:2]; print('g %.3f k %.2f z_e %.3f lam_e %.4f  delta %.4f (%.4f at larger X); slope A/P(1) %.4f'%(g,(1+g)/(1-g),z,1-2*g+2*np.sqrt(3*g),d,d2,A/sol(0.)[0]),flush=True)
