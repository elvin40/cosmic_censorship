"""Phase rule fixed after solutions 1-4 and drift, before 5 and 6: t0 = 0.93 H after the minimum of rho_c. Axis h. G, K_j (j<=40), rate of the compressed map, partial lower bounds z_J, tail.
Also one-cone data: q_h<=2 log(1+a)."""
import sys; from kern import *
for nm in sys.argv[1:]:
    b,E,h,Q,sg,a=build(nm); H=b.H; kap=np.trapezoid(a)/NS; i0=int(np.argmin(b.rc[:-1:b.st])); p=(i0+int(round(.93*NS)))%NS; M=np.eye(b.nx)
    for j in range(p,p+NS):
        M=E[j%NS]@M
        if j%NS==NS-1: M*=sg
    e=h[p]; q=Q[p]; q0=q@e; W=e*1.; K=[]; s=0.
    z=np.linalg.eigvals(M[1:,1:]); z=z[np.argmax(abs(z))].real
    for n in range(41): Y=M@W; c=q@Y/q0; K.append(c*np.exp(s-(n+1)*np.log(abs(z)))); W=Y-c*e; w=abs(W).max(); W/=w; s+=np.log(w)
    K=np.array(K); C=M-np.outer(e,q@M)/q0; ev=np.linalg.eigvals(C[1:,1:]); ev=ev[np.argsort(-abs(ev))][:3]/z
    def zj(J): r=np.roots(np.r_[1,-K[:J+1]]); return np.log(max(r.real[abs(r.imag)<1e-9].max(),1e-30)*abs(z))/H
    qh=np.einsum('ij,ij->i',Q,h)
    print('%-5s sign z %+d G/z %.3f K1.. (units z^-j-1) %s | all K_j>=0 to j=40: %s (min %.1e) | sum %.4f | compressed map, leading eigenvalues / z: %s | rate bounds J=0,1,2,5: %.3f %.3f %.3f %.3f ; 1-kappa %.3f, rate %.3f | max q_h/(2log(1+a)) %.3f'%(os.path.basename(nm),np.sign(z),K[0],' '.join('%.3f'%v for v in K[1:5]),(K>=-1e-12).all(),K.min(),K.sum(),' '.join('%.3f%+.3fi'%(v.real,v.imag) for v in ev),*(zj(J) for J in (0,1,2,5)),1-kap,np.log(abs(z))/H,(qh/(2*np.log(1+a))).max()),flush=True)
