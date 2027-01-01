"""Period condition. (1) phase of J_{-s}(Z) between past cone and core: Phi=H*pi*G(c)=sqrt(Z^2-s^2)+s arccos(-s/Z), s=H/log(2+sqrt3); does Phi/(2 pi)-n settle? step 4/G(c) against the stored solutions.
(2) direct count of the zeros of 1-a and of |theta|-1 between core and past cone at equal phase (g=0.35, 0.3, 0.25). usage: period.py"""
import json; from core1 import *; l=np.log(2+3**.5)
if __name__=='__main__':
    P={2:7.6963086,3:11.324972345,4:15.011519051,5:18.688166401,6:22.391776983,7:26.08}; J={2:'../family_structure/out/s2B',3:'../family_structure/out/s3B',4:'../family_structure/out/s4C',5:'out/s5C',6:'out/s6A',7:'out/b7'}; c={}
    for n in P: c[n]=json.load(open(D+'/'+J[n]+'.json'))['Z_over_H']
    G=lambda c:(np.sqrt(c*c-1/l**2)+np.arccos(-1/l/c)/l)/np.pi
    for n in P:
        H=P[n]/2; print('solution %d P %.5f c %.4f | H G/2 - n = %.4f | 4/G(c) %.4f | measured step to the next %.4f | forecast of P of the next from this one %.4f'%(n,P[n],c[n],H*G(c[n])/2-n,4/G(c[n]),P.get(n+1,np.nan)-P[n],P[n]+4/G(c[n])))
    for nm in ('4','5','6A','6B','7'):
        s,H,t,rc,th,a,B=track(nm); g=1-B[:,0]/rc; n=len(t)
        for g0 in (.45,.4,.35):
            i=[i for i in range(n) if g[i]>g0>=g[(i+1)%n]  and rc[i]<.3*rc.max()+.1 and abs(th[i,-1])>.5 and g[(i-40)%n]>g0]; 
            if not i: continue
            i=i[-1]; X=s.x/rc[i]; q=X>.3; e=np.sign(th[i,np.argmin(abs(X-.5))]); f1=1-a[i,q]; f2=e*th[i,q]-1; z=lambda f:np.where(np.sign(f[1:])!=np.sign(f[:-1]))[0]; z1,z2=z(f1),z(f2); print('  solution',nm,'g %.3f t/H %.3f log(1/rho_c) %.3f | zeros of 1-a: %d at log X = %s | zeros of theta-1: %d at %s | smallest max between zeros %.1e'%(g[i],t[i]/H,-np.log(rc[i]),len(z1),np.round(np.log(X[q][z1]),2),len(z2),np.round(np.log(X[q][z2]),2),min([abs(f1[a_:b_+1]).max() for a_,b_ in zip(z1[:-1],z1[1:])]+[9])),flush=True)
