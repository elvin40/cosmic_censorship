"""Step 3.11.8. Two center-regular solutions of the mode system at a generic sigma=lam-1, mapped to the comoving frame: dw at fixed x=r/r_c.
Predictions of the review: the map has the gauge solution in its kernel, so the two images agree up to a factor (plus the shift of log r_c);
every unbounded image has the single exponent (k2-lam)/q; the exponent -lam/q of the author does not occur."""
import sys; sys.path.insert(0,'<repo>/k_selfsimilar')
import numpy as np, kss
from scipy.interpolate import CubicSpline
for k2,lam in ((.1,.6),(.2,.6),(.1,.3)):
    b=kss.Background(k2); q=b.q; sig=np.array([lam-1+0j]); y=kss.center_solutions(b,sig); bb=b.y0; t=1-b.xm; L=[];Y=[];BB=[]
    for l in np.linspace(np.log(t),np.log(1e-6),260): 
        bb,y=kss.propagate(b,sig,y,t,np.exp(l),bb,rtol=1e-12) if np.exp(l)<t*.9999999 else (bb,y); t=np.exp(l); L.append(l);Y.append(y[0].real);BB.append(bb)
    L=np.array(L);Y=np.array(Y);R,R1,P1,Ph=np.array(BB).T; D=lambda f:CubicSpline(L[::-1],f[::-1])(L,1)
    h=Ph+R*P1/R1; hR=D(h)/R1; out=[]; rc=1.                      # R(0)=1 normalization
    for c in (0,1):
        r,r1,W,W1,m=Y[:,:,c].T; f=(W-Ph*r)/R; f1=D(f); hz=f+(r*P1+R*f1)/R1-R*P1*r1/R1**2; out.append((1-R)*D(hz-hR*r)/R1)
    s=(1-R)*D(hR*R)/R1; e1=(q-lam)/q; j0=L<-7; B=np.stack([np.ones(j0.sum())]+[np.exp(L[j0]*e) for e in (e1,1,e1+1,1+b.kap,2)],1)
    a0=np.linalg.lstsq(B,Y[j0,0,1],rcond=None)[0][0]; i=(L<-1)&(L>-11.5); M=np.stack([out[1],s],1)[i]; co,*_=np.linalg.lstsq(M/abs(out[0][i])[:,None],np.sign(out[0][i]),rcond=None)
    z=out[1]+a0*s; j=lambda v:np.argmin(abs(L-v)); ex=[(np.log(abs(z[j(v-1)]/z[j(v+1)])))/(L[j(v-1)]-L[j(v+1)]) for v in (-6,-8,-10,-12)]
    print('k2=%.2f lam=%.2f: rank test, relative residual %.1e; exponent of dw at log t=-6,-8,-10,-12:'%(k2,lam,abs(M@co/out[0][i]-1).max()),np.round(ex,4),' (k2-lam)/q=%.4f, -lam/q=%.4f'%((k2-lam)/q,-lam/q),flush=True)
