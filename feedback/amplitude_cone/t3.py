"""Energy E[X]=1/2 int [Z X_x^2/xi_x + Z_x X^2]dx on a Bondi slice of a self-similar interior, for the amplitude perturbation X=phi-dm/(r^2 A)+const, and for translation-free tests."""
from ac import *
from css576 import guess,newton
def efun(o,h,K):
    """returns nodes data: Z, 1/xi_x, X_amp and the bilinear form matrix En with E=f'En f/2 (f=nodal values of X)"""
    q=1-K;k=np.sqrt(K); x=o.x; f=fields(o,h); T,M,S,_=ops(o,h); hu=hu_(o,h)                 # d_u h at fixed r, r_c=1
    pu=o.A@hu; gb=f['gb']; g=f['g']; ph=o.A@h; phr=f['b']; th=f['th']
    y=YQ; ev=o.ev(np.eye(o.N),y); e=lambda v:ev@v
    P,Gb,Gg,Pr,Th=e(pu),e(gb),e(g),e(phr),e(th)
    sg=np.sign(P[len(P)//2]); kk=k*sg
    p=((kk*Th+K)*Gb/(2*kk*y*P)-1)/q                                                   # from zeta-theta=-(w+K)/(k(1+qp)), w=k th
    Z=y**2*(Gb*Pr/P-1)**2; ZD=o.D@0 if 0 else None
    A=(Gb*Pr-P)/Gg; md=e(f['md']); mm=Gg/Gb-1; dm=y*md/(2*(1+mm)**2); X=e(ph)-dm/(y**2*A)
    return dict(x=y,p=p,Z=Z,A=A,X=X,ph=e(ph),dm=dm,xix=1/(2*q*y*p),mu=1-Gb/Gg,P=P)
def Dn(o,F): c,*_=np.linalg.lstsq(np.polynomial.chebyshev.chebvander(2*YQ-1,30),F,rcond=None); return 2*np.polynomial.chebyshev.chebval(2*YQ-1,np.polynomial.chebyshev.chebder(c)),abs(np.polynomial.chebyshev.chebval(2*YQ-1,c)-F).max()
if __name__=='__main__':
    for i,K in enumerate(KS):
        for M in (48,64,96):
            o,h,L,r=css(K,M); d=efun(o,h,K); Zx,e1=Dn(o,d['Z']); Xx,e2=Dn(o,d['X']); c1=WQ/d['xix']*d['Z']; c2=WQ*Zx
            # minimize over the constant c: a c^2+2 b c+e
            a=c2.sum(); b=(c2*d['X']).sum(); e=(c1*Xx**2+c2*d['X']**2).sum(); n0=(d['Z']/1*d['xix']*WQ*(d['X']-b/a*0)**2).sum()
            c=np.linspace(-20,20,8001); v=(a*c*c+2*b*c+e); sc=(c1*Xx**2).sum()
            print('n %d M %d newton %.0e fit %.0e %.0e  Zcone %.4f (theory %.4f) p range %.3f %.3f | int Z X_x^2/xi_x %.4f, E*2 min over const %.4f at X_cone=%.3f X_center %.3f'%(i,M,r,e1,e2,d['Z'][-1],0,d['p'].min(),d['p'].max(),sc,e-b*b/a,(d['X'][-1]-b/a),d['X'][0]-b/a),flush=True)
