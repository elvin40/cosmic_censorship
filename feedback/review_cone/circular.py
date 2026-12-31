"""B. How close are x0 and l to the true eigenvectors; does a random (x0,l) with the same overlaps work; what a generic pair gives; what the explicit x0,l give at other phases."""
from rcommon import *
tag=TAGS[0]; B,S=bgrun(tag,128,Tend=6.5); rng=np.random.default_rng(3)
unit=lambda v:v/np.linalg.norm(v)
GA=np.geomspace(1.02,8,14); TT=np.geomspace(60,6000,22)
def bestm(x,l,G1,A,ga=GA,PZ=None):                # A: matrix of P0 in orthonormal coordinates, G1=P0'P0 not projected; cone l^2-|f|^2/(g|x|^2), l(x)=1
    l=l/(l@x); lp=l@A; n2=x@x; b=(-9,0,0)
    for g in ga:
        q0=np.outer(l,l)-np.eye(len(l))/(g*n2); q1=np.outer(lp,lp)-G1/(g*n2); nm=abs(np.linalg.eigvalsh(q0)).max()
        for t in TT: b=max(b,(np.linalg.eigvalsh(q1-t*q0)[0]/(t*nm),g,t))
    return b
for T in (4.2451+.0,4.5,TX[0],4.86,5.2,5.6):
    K=spectral(B,S,T,64); s=Spec(K,28); Z=s.sZ; A=Z.T@s.PZ; G1=s.PZ.T@s.PZ; w,V=np.linalg.eig(A); i=abs(w).argmax(); r=unit(V[:,i].real); w2,U=np.linalg.eig(A.T); e=unit(U[:,abs(w2).argmax()].real)
    x=Z.T@s.x0; l=s.ell(.45)@s.Z; l=l; cx,cl=abs(unit(x)@r),abs(unit(l)@e); print('T %.3f lam %.1f | cos(x0,mode) %.4f angle %.1f deg | cos(l,left vector) %.4f angle %.1f deg | cos(mode,left vector) %.3f'%(K['T'],w[i].real,cx,np.degrees(np.arccos(cx)),cl,np.degrees(np.arccos(cl)),abs(r@e)))
    N0=np.linalg.svd(e[None])[2][1:].T; print('   |P0| %.1f, |P0 restricted to ker(left vector)| %.1f'%(np.linalg.norm(s.PZ,2),np.linalg.norm(s.PZ@N0,2)))
    print('   explicit (x0,l): margin %.3f g %.2f t %.0f; exact eigenvectors (r,e): margin %.3f g %.2f t %.0f; (r,l) %.3f; (x0,e) %.3f; (e,e) %.3f; (l,l) %.3f; (x0,x0) %.3f'%(*bestm(x,l,G1,A),*bestm(r,e,G1,A),bestm(r,l,G1,A)[0],bestm(x,e,G1,A)[0],bestm(e,e,G1,A)[0],bestm(l,l,G1,A)[0],bestm(x,x,G1,A)[0]))
    if abs(T-TX[0])>.01 and T!=4.86: continue
    k=len(r)
    def tilt(v,c,d=None):
        z=rng.normal(size=k)*(1. if d is None else 1/(1+np.arange(k))**d); z-=v*(v@z); return c*v+np.sqrt(1-c*c)*unit(z)
    for d in (None,1.,2.):
        ms=[bestm(tilt(r,cx,d),tilt(e,cl,d),G1,A,GA[::2])[0] for _ in range(120)]; print('   random (x,l) with the same two angles, spectral decay %s: works %.0f %%, margin quartiles %s'%(d,100*np.mean(np.array(ms)>0),np.round(np.percentile(ms,[25,50,75]),3)),flush=True)
    for ang in (5,15,25,35,45,55):
        c=np.cos(np.radians(ang)); ms=[bestm(tilt(r,c,1.),tilt(e,c,1.),G1,A,GA[::2])[0] for _ in range(60)]; print('   both tilted by %d deg (decay 1): works %.0f %%, median margin %.3f'%(ang,100*np.mean(np.array(ms)>0),np.median(ms)),flush=True)
    # natural guesses that do not use h or V: low-degree polynomials
    o=s.o; cand={'x0: x':o.x,'x^2':o.x**2,'x^3':o.x**3,'cos pi x':np.cos(np.pi*o.x),'1/(1+4x^2)':1/(1+4*o.x**2)}; print('   other axes with l=V(.45):',{a:round(bestm(Z.T@(np.sqrt(s.w)*(s.Ev@(v-o.A[-1]@v))),l,G1,A)[0],3) for a,v in cand.items()})
    print('   other functionals with x0=h: ',{a:round(bestm(x,v@s.Z,G1,A)[0],3) for a,v in (('f(0)',np.eye(64)[0]),('f(1)',np.eye(64)[-1]),('dphi(0.45)',o.ev(o.A,[.45])[0]),('dphi(0)',o.A[0]),('int x f',o.A[-1]*o.x),('V(.35)',s.ell(.35)),('V(.6)',s.ell(.6)),('V(1)',s.ell(1.)))},flush=True)
    # admissible operator error at the stated constants
for T,g in ((TX[0],1.5),(4.86,1.24)):
    K=spectral(B,S,T,96); m=spec_margin(K,48,g); s,l,lp,q=m[4:]; 
    nP=np.linalg.norm(s.PZ,2); ts=np.linspace(m[2][0],m[2][1],60); v=[np.linalg.eigvalsh(q[1]-t*q[0])[0] for t in ts]; j=int(np.argmax(v)); nq=np.linalg.eigvalsh(q[0]); nQ=abs(nq).max(); eps=-nP+np.sqrt(nP**2+v[j]/nQ); print('T %.3f g %.2f: largest absolute margin %.1f at t %.0f, |Q| %.3f, admissible |dP| %.3f; admissible relative |dQ| at fixed P %.4f; signature bound: rest of spectrum <= sqrt(t_min)=%.1f'%(K['T'],g,v[j],ts[j],nQ,eps,v[j]/nQ/(nP**2+ts[j]),np.sqrt(m[2][0])))
