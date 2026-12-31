from energy import *
for M in (24,32,40,48,64):
    B,S=bgrun(TAGS[0],128,Tend=7.5); 
    for T in (4.86,5.2):
        K=kit(B,S,T,M); o,h=K['o'],K['h']; F,q=potF(o,h)
        f=np.cos(3*o.x+.4); hut=hu(o,h); _,_,KK=lin(o,h,f[:,None],(1,1,1)); fu=KK[:,0]+0.5*q['gb'][-1]*o.x*(o.D@f)
        def pl(hh,ff): pu_=o.A@hu(o,hh); return (o.A@(o.x**2*(pu_*(o.B@ff)-(o.D@pu_)*(o.A@ff))))/pu_
        psi=pl(h,f); pu_=pl(h+1j*eps*hut,f+1j*eps*fu).imag/eps; pr=o.D@psi
        lhs=(o.D@pu_)-q['gb']/2*(o.D@pr)-q['gbr']/2*pr; rhs=np.r_[0,F*psi[1:]]; m=(o.x>.05)&(o.x<.97); m2=o.x>=.97
        print(M,T,'residual interior %.1e, near cone %.1e'%(abs(lhs-rhs)[m].max()/abs(rhs).max(),abs(lhs-rhs)[m2].max()/abs(rhs).max()),'x^2F(cone) %.3f'%F[-1])
