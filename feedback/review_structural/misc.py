"""(a) largest s with a nonnegative instantaneous form, against the known rate; (b) amplitude axis against symmetries; (c) norm of the map with each term removed; (d) n=5 instantaneous; (e) symplectic form inertia at one phase; (f) P0 leading multipliers."""
from rs import *; from xispline import spl
import xispline as xs
from scipy.optimize import minimize_scalar
import kfam; from kfam import omega as om2
print('(b) overlap of the amplitude with translation, and leftover after quotient; residual of L(amplitude) (0 would mean symmetry or change of k)')
for k2 in KS[:6]:
    o,h,L,_=css(k2,96); S=factor(o,W); u=hu_(o,h); a=S@h; t=S@u; Lh=S@((L-0*np.eye(96))@h); r=rm(S,u,(L@h)[:,None])[:,0]; b=rm(S,u,h[:,None])[:,0]
    print('  k2 %.4f cos(axis,translation) %.3f; |L axis|/|axis| mod translation %.3f; Rayleigh rate %.3f; translation rate check %.1e'%(k2,a@t/np.linalg.norm(a)/np.linalg.norm(t),np.linalg.norm(r)/np.linalg.norm(b),(r@b)/(b@b),np.linalg.norm(S@(L@u-u))/np.linalg.norm(t)))
print('(a) largest forced rate of the instantaneous form')
for k2 in KS[:5]:
    o,h,L,_=css(k2,64); a=k2; Lc=L-np.eye(64)*0; out=[]
    # rate per T: L acts on dh(r/r_c), r_c ~ e^{-T}; so forms are taken with L directly
    aa,l,Y,X,e=setup(o,L,h,h,24); 
    for c in (.3,.4,.5,.6):
        q0=np.outer(aa,aa)-c*c*np.eye(len(aa)); m=np.outer(aa,l)-c*c*(X.T@Y); m=m+m.T; g=[s for s in np.arange(-3,3,.01) if np.linalg.eigvalsh(m-2*s*q0)[0]>0]; out.append((c,round(max(g),2) if g else None))
    print('  k2 %.4f'%k2,out)
B,St=bgrun(TAGS[0],128,Tend=7.8)
print('(c) norm of the map and leading multipliers with one term removed (compressed to the complement of translation)')
for T in (4.17,4.85,5.36):
    o=Ops(64); _,h0,_,_,Tb=state(B,St,T,64); h1=-state(B,St,Tb+HE,64)[1]
    for nme,e in (('all terms',(1,1,1)),('no mass response',(1,1,0)),('no scattering',(1,0,1)),('no ray term',(0,1,1)),('mass response 0.75',(1,1,.75)),('mass response 0.5',(1,1,.5))):
        P=hmap(B,St,T,64,eps=e)[0]; a,l,Y,X,_=setup(o,P,h0,h1,24); w=np.linalg.eigvals(X.T@Y); print('  T %.2f %-20s norm %.1f |multipliers|'%(Tb,nme,np.linalg.norm(Y,2)),np.round(np.sort(abs(w))[::-1][:3],1),text(cone(a,l,Y,np.arange(.2,.96,.04),np.geomspace(1,20000,50))),flush=True)
