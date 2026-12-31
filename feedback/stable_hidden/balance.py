"""Interior quantities of the n=0 solution against al: curvature-energy balance (Weyl part; slices t=const), strain, blueshift on C, slowest rate.
Weyl scalar: W=m/r^3-(4pi/3)(rho-p_r+p_t); energy int W^2 dV; |t|*loss/energy = W_C^2 r_C^3 A_C^{-1/2}/int W^2 r^2 A^{-1/2}dr ; gain=1+loss (scaling)."""
import sys; sys.path.insert(0,'../stable_naked')
import hom,numpy as np
for ne,m in ((8,10),(10,14)):
    G=hom.Grid(ne,m); v=hom.newton(G,hom.flat_start(G),0.,1.); N=G.N; pr=0.
    from numpy.polynomial import chebyshev as C
    for al in (.01,.03,.05,.0688413,.09,.12,.15,.2,.3):
        for a in np.linspace(pr,al,max(2,int((al-pr)/.02)+2))[1:]: v=hom.newton(G,v,a,1.)
        pr=al; F,g,A,L=v[:4*N].reshape(4,N); X=v[4*N]; x=-X*(1-G.s); rho=np.exp(x); z=np.exp(L)
        # r^2 F_r^2=g^2; r^2 A^-2 e^{2d}F_t^2 = z^2 g^2 ; r^2*8pi(rho-pr+pt)=4 al sin^2F/... + al A(z^2-1)g^2
        W=((1-A)/2-(4*al*np.sin(F)**2+al*A*(z*z-1)*g*g)/6)/rho**3*1.
        f=W**2*rho**3*A**-.5                                   # dr r^2 = rho^3 dx
        V=np.linalg.inv(C.chebvander(G.c,G.m-1)); w=np.array([2/(1-j*j) if j%2==0 else 0 for j in range(G.m)])@V
        E=sum((f[k*G.m:(k+1)*G.m]@w) for k in range(G.ne))*X/G.ne/2; loss=W[-1]**2*A[-1]**-.5/E
        Ms=hom.pmats(G,v,al,1.); rr=hom.realroots(Ms,-1.2,8.,100)
        blue=(1-2*al*np.sin(F)**2)/A-1
        print([ne,m],'al %.5f k %.3f 2m/r_C %.5f b %.6f loss %.5f gain %.5f max strain al Phi^2 %.5f (at C %.5f) blueshift: C %.1e, most negative inside %.4f rates'%(al,1/al,2*al,g[-1],loss,1+loss,(al*g*g).max(),al*g[-1]**2,blue[-1],blue.min()),np.round(rr,6),flush=True)
