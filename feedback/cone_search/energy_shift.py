"""Natural energy form after quotient by the field shift s: E~(f)=E(f)-E(f,s)^2/E(s,s) (E(s,s)<0). Inertia, and best t for P'(-E~)P-t(-E~)>=0."""
from best import *
for tag,T in ((TAGS[0],4.80),(TAGS[0],4.86),(TAGS[0],4.95),(TAGS[0],5.05),(TAGS[1],4.36)):
    for n in (16,24):
        B,S=bgrun(tag,128,Tend=7.5); K=kit(B,S,T,64); o,h=K['o'],K['h']; Qp,P=quot(K); E,_,_,_=Eform(o,h); E=(E+E.T)/2; s=np.ones(64); Es=E@s; E2=E-np.outer(Es,Es)/(s@Es)
        Ev,Z=ortho(o,n,None,Qp,64); sz=Z.T@Ev.T@Ev@(Qp@s); N=np.linalg.svd((sz/np.linalg.norm(sz))[None])[2][1:].T; Z=Z@N; PZ=P@Z; q0=-Z.T@E2@Z; q1=-PZ.T@E2@PZ; e=np.linalg.eigvalsh(q0); d=max((np.linalg.eigvalsh(q1-t*q0)[0]/(t*abs(e).max()),t) for t in TS)
        e1=np.linalg.eigvalsh(Z.T@E@Z); v=np.linalg.eigh(q0)[1]; x=Z@v[:,-1]; print(tag[4:],'T %.2f n %d'%(K['T'],n),'E(shift)/norm %.2f'%(s@Es),'inertia of -E~ (+,-): %d,%d; largest %s'%((e>0).sum(),(e<0).sum(),np.round(e[::-1][:3],3)),'best margin %.4f at t %.1f'%d)
