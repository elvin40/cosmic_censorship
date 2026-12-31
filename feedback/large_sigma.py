"""Float check: amplitude determinant D(sigma) = beta1 gam2 - beta2 gam1 on real sigma > -1 (FEEDBACK.md 3.3). Integrates the 5D mode
system with the growth t^{-sigma/q} removed, for the two center-regular columns."""
import sys,os,json,numpy as np
sys.path.insert(0,'<repo>/k_selfsimilar')
from kss import Background,linmat,bg_rhs,center_solutions,galg
from scipy.integrate import solve_ivp
out={}
for k2 in (0.02,0.1,0.2,0.3):
    bg=Background(k2); k,q=bg.k,bg.q
    for sig in (-0.99,-1+1.5*k2,-1+2.5*k2,-0.5*k2-0.0,0.5*k2,0.3,1,2,5,10,20,40,80):
        # center series is accurate only for |sigma| x small: start at x=0.4/(1+sigma/5)
        bg.xm=x0=min(0.4,2/(1+abs(sig)));
        y=center_solutions(bg,np.array([sig],complex))[0].real
        n=np.arange(bg.Nc+1);R,F=bg.Rc,bg.Fc;pw=x0**n
        b0=[R@pw,(x0-1)*((R[1:]*n[1:])@pw[:-1]),(x0-1)*(F@pw),np.append(0,F[:-1]/n[1:])@pw+bg.Phc]
        l0=np.log(1-x0); a=sig/q
        def f(l,Y):
            R_,R1,P1,Ph=Y[:4];yy=Y[4:].reshape(5,2);A0,A1=linmat(k,R_,R1,P1,Ph)
            return np.r_[bg_rhs(k,R_,R1,P1),P1,((A0+sig*A1+a*np.eye(5))@yy).ravel()]
        te=1e-5 if sig>-k2 else 1e-4
        Y=solve_ivp(f,[l0,np.log(te)],np.r_[b0,(y*np.exp(a*l0)).ravel()],method='LSODA',rtol=1e-10,atol=1e-16).y[:,-1]
        rho=Y[1]/Y[0]; r,r1,W,W1,m=Y[4:].reshape(5,2); W=W-(Y[3])*r+ (Y[3])*r   # Phi(cone)=0 already
        J=k2*(2+k2+sig)*r-2*(1+k2)**2*m; Kc=-k2*W-J/k
        E1=r1-rho*J/(1+sig); E2=(W1-r1/k)-rho*Kc/(q+sig)
        A=E1*te**(k2/q); B=E2; D=A[0]*B[1]-A[1]*B[0]
        out[f'{k2}_{sig:.4f}']=[k2,sig,D,(q+sig)*D,*A,*B]; print(f'k2={k2} sigma={sig:.4f} D={D:.5f} (q+s)D={(q+sig)*D:.5f} beta={A} gamma={B}',flush=True)
        json.dump(out,open('large_sigma.json','w'))
