"""Checks of the averaged two-ray identity J_sigma=<W S>, J(0)=1-kappa, <zeta_C^2>=kappa, and the ray return map, on solutions 1,2,3 (double precision)."""
import sys; from central import *
def fields(nm,nt=400):
    x,H,sg,c0,hf,jac,eC,_,ev=background(nm); t=(np.arange(nt))/nt*H; h=hf(t); ht=hf.derivative()(t)
    if nm=='s1':
        import dss; o=dss.X(64); av=o.Am; b,g,gb=dss.geo(o,h); G=g/gb[:,-1:]; B=gb/gb[:,-1:]
    else:
        import full; s,_,_=full.load(D+'/../ladder/'+{'s2':'s2r','s3':'s3a'}[nm]+'.npz'); av=s.A; _,G,B=s.fields(h)
    ph=h@av.T; pt=ht@av.T; th=h-ph; a=G/B-1; j=x>0; W=np.ones_like(B)*0; W[:,j]=B[:,j]/x[j]; j&=x<=1+1e-9
    x,th,a,W,pt=x[j],th[:,j],a[:,j],W[:,j],pt[:,j]; ze=-(pt+(1-W)*th)/W; y=1+a; F=2*th**2+4/y; S=3*(1-a)**2/y+y*(th+2*ze/y)**2
    return t,H,x,th,a,W,ze,F,S
if __name__=='__main__':
    for nm in('s1','s2','s3'):
        t,H,x,th,a,W,ze,F,S=fields(nm); x1=np.linspace(.4,.98,300); I=lambda f:make_interp_spline(x,f,k=5)
        J=I(((1-W)*F+W*(1-a)).mean(0)); R=I((W*S).mean(0)); lhs=J.derivative()(x1)*x1; e=abs(lhs-R(x1)).max()
        C=make_interp_spline(x,np.c_[a.mean(0),(ze**2).mean(0),(1-a).mean(0)],k=5)(1.); X=make_interp_spline(np.log(x[x>1e-4]),(W*S).mean(0)[x>1e-4],k=3).integrate(-1,0)*2*H
        print(nm,'P %.5f kappa %.5f <zeta_C^2> %.5f P(1-kappa) %.4f | J_sigma=<WS>: max error %.1e of max %.2f | int WS over one period and -1<sigma<0: %.3f | min over .4<x<1 of <WS> %.3f'%(2*H,C[0],C[1],2*H*C[2],e,R(x1).max(),X,R(x1).min()),flush=True)
