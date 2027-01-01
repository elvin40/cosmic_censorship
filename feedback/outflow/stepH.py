"""step tau=H, all phases: numbers G, K_1, K_2, ... and the certificate; z = multiplier"""
import sys; from kern import *
for nm in sys.argv[1:]:
    b,E,h,Q,sg,a=build(nm); H=b.H; row=[]; best=[]
    for p in range(0,NS,5):
        M=np.eye(b.nx)
        for j in range(p,p+NS):
            M=E[j%NS]@M
            if j%NS==NS-1: M*=sg
        e=h[p]; q=Q[p]; q0=q@e; W=e; K=[]; 
        for n in range(12): Y=M@W; c=q@Y/q0; K.append(c); W=Y-c*e
        G=K[0]; z=np.linalg.eigvals(M[1:,1:]); z=z[np.argmax(abs(z))].real; kn=np.array(K[1:])/z**np.arange(2,13)*1.   # K_j/z^{j+1}: 1=G/z+sum kn
        g=np.zeros(0); gg=[];
        for n in range(12):
            v=G+sum(min(K[n-m],0)/np.prod(gg[m:n]) for m in range(n))
            if v<=0: break
            gg.append(v)
        row.append((p/NS,G/z,*kn[:4],len(gg)==12,np.log(gg[-1])/H if len(gg)==12 else np.nan))
    r=np.array(row,float); i0=np.argmin(b.rc[:-1:b.st])/NS; ph=(r[:,0]-i0)%1; o=np.argsort(ph); r=r[o]; ph=ph[o]; zb=np.exp((1-np.trapezoid(a)/NS)*H)/z
    P=(r[:,1]>0)&(r[:,2:6]>=-1e-9).all(1); part=np.array([np.log(max(np.roots([1,-w[1],-w[2],-w[3]]).real.max(),1e-9)*abs(z))/H for w in r])
    print('%-8s H %.3f rate log|z|/H %.4f  1-kappa %.4f | G>0 and K1..K4>=0 at %d/%d phases, time after min rho_c: %s | there G/z %.3f..%.3f (border %.1e), lower bound of the rate from G %.3f..%.3f, from G,K1,K2 %.3f..%.3f | certificate ok at %d phases, rates %.3f..%.3f'%(os.path.basename(nm),H,np.log(abs(z))/H,1-np.trapezoid(a)/NS,P.sum(),len(r),' '.join('%.2f'%v for v in ph[P]),r[P,1].min(),r[P,1].max(),zb,*(np.log(f(r[P,1])*abs(z))/H for f in (np.min,np.max)),part[P].min(),part[P].max(),r[:,-2].sum(),np.nanmin(r[:,-1]),np.nanmax(r[:,-1])),flush=True)
    if '-v' in os.environ.get('V',''):
        for w,y in zip(r,ph): print('   %.2f: %+.3f %+.3f %+.3f %+.3f %+.3f ok %d rate %.3f'%(y,*w[1:]))
