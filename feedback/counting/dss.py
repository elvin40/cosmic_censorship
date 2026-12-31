"""Threshold solution: characteristic function E(w)=det(w-P) of the half-echo map, sign of E' at the time-translation multiplier, normalized mode function h(w)=1/(c (w-P)^-1 b)."""
import sys; sys.path[:0]=['../delay_direction','..']; sys.dont_write_bytecode=True
from spectrum import *
for tag in ('200_0.35_3.0','200_0.6_3.5'):
    B,S=bgrun(tag,128,Tend=7.5)
    for T in (4.0,4.6,5.2):
        for M in (48,64,96):
            P,C,h,R,u,Tb=hmap(B,S,T,M); w,V=np.linalg.eig(P); o=np.argsort(-abs(w)); w,V=w[o],V[:,o]; j=np.argmin(abs(w-np.exp(HE))); wT=w[j].real; I=np.eye(M)
            sg=lambda z:int(np.linalg.slogdet(z*I-P)[0]); Ed=np.prod(np.sign([abs(wT-x)**2 if abs(x.imag)>1e-9 else (wT-x).real for i,x in enumerate(w) if i!=j and not x.imag<-1e-9]))
            rel=w[(abs(w.imag)<1e-9)].real; U,Vl=np.linalg.eig(P.T); l=Vl[:,np.argmin(abs(U-wT))].real; r=V[:,j].real; x=C.o.x; c=I[0]-I[-1]
            hh=[]
            for b in (np.exp(-(x/.3)**2),np.exp(-((x-.5)/.1)**2),x*x):
                f=lambda z:1/(c@np.linalg.solve(z*I-P,b)); H=np.geomspace(wT*1.03,1e4,4000); v=np.array([f(z) for z in H]); inv=1/v; hh.append((('%+.2e'%((l@r)/((c@r)*(l@b)))),'%+.2e'%((f(wT*1.0001)-f(wT*.9999))/(2e-4*wT)),'end %+d'%np.sign(v[-1]),'zeros',int((np.diff(np.sign(inv))!=0).sum())))
            print(tag,'T %.1f M %d'%(T,M),'w_T %.4f sign E just above %+d just below %+d at 1e6 %+d sign E\' %+d | real multipliers > w_T: %s, real < -w_T: %s'%(wT,sg(wT*1.03),sg(wT*.97),sg(1e6),Ed,np.round(rel[rel>wT*1.001],2),np.round(rel[rel<-wT],2)),'| formula, finite difference, sign at 1e4, sign changes of h or 1/h:',hh if M==64 else '',flush=True)
