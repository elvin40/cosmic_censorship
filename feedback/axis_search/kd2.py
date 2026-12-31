from kd137 import *
for sd in (188,57):
    n=12; c=np.load(OUT+f'ref_E_{sd}.npy'); S=Solver(n,bool((sd//10)%2)); s=summary(S,c); k=target('E',sd)[0]
    for rm in (.5,.7):
        d=scan(S,c,rm,8,[2-k-.06,2-k-.03,2-k,2-k+.03]); print(sd,'kappa %.4f'%k,'psi %.4f phase %.3f formula %.4f'%(s['psi'],s['phase'],abs(.5*(1-k)*(2-k))),'rmax',rm,'defect at 2-k+(-.06,-.03,0,.03):',['%.2g'%v for v in d[:,0]],flush=True)
    z=np.linspace(-1,1,801); U=S.B.jets(0*z,z)@c; I,J,V=IJ(U); p=np.sqrt(np.abs(I)/6)*-V; m=V<0; zz=z[m]; print('  axis profile |Psi2 V| at fractions',np.round(np.interp(np.linspace(zz[0],zz[-1],9),zz,p[m]),4))
