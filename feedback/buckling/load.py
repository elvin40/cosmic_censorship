"""Hedgehog n=0: load and local rate on slices t=const against alpha. p=(al Phi^2,0,0) in units s*n; lapse term s n|dlog n|=al Phi^2 z."""
import sys; sys.path.insert(0,'../stable_naked'); import hom,numpy as np
for ne,m in ((8,10),(10,14)):
    G=hom.Grid(ne,m); v=hom.newton(G,hom.flat_start(G),0.,1.); N=G.N; pr=0.
    for al in (.03,.05,.0655,.0688413,.0725,.1,.15,.18,.2,.21,.22,.23,.24,.25):
        for a in np.linspace(pr,al,max(2,int((al-pr)/.02)+2))[1:]: v=hom.newton(G,v,a,1.)
        pr=al; F,g,A,L=v[:4*N].reshape(4,N); z=np.exp(L); p=al*g*g; ln=p*z
        # independent check of the lapse formula: dlog n/dx=(A'/2A+E'), E'=al g^2(1+z^2), divided by z
        chk=abs((-al*g*g+al*g*g*(1+z*z))/np.maximum(z,1e-30)-ln)[z>1e-3].max()
        rr=hom.realroots(hom.pmats(G,v,al,1.),-.9,8.,60)
        print([ne,m],'al %.5f %s'%(al,hom.exterior(g[-1],al,1.)[0]),'theta+sqrt6|sigma| %.4f with lapse %.4f local rate %.4f chk %.0e modes'%((3*p).max(),(3*p+3*ln).max(),p.max()-1,chk),np.round(rr,4),flush=True)
