"""Fits of max|K_rho| and Mellin analysis of the core kernels in log x. (a) K_0(t0) as a function of the start y; (b) K_rho(t_max,.) as a function of the position y at time t_max of the ray that entered at s. Density k(y) per dlog y; k~y^p as y->0 gives the first pole of int k y^z dy/y at z=-p. usage: LAB=6 mellin.py name:ref .."""
from quotker import *
L=np.array([2.164,3.291,4.450,5.607,6.741,7.861]); K=np.array([.329,.835,1.403,2.156,3.063,4.313]); Q=np.array([.769,.864,.767,.703,.660,.613])
for nm,Y in (('old label',K),('quotient',Q)):
    for m in (4,6):
        l,y=L[:m],Y[:m]; A=np.c_[l,1+0*l]; c=np.linalg.lstsq(A,y,rcond=None)[0]; p=np.polyfit(np.log(l),np.log(y),1); e=np.polyfit(l,np.log(y),1); c2=(l**2@y)/(l**4).sum(); print('%-9s solutions 2..%d: linear a L+b: a %.3f b %.3f rel. rms %.3f | power L^p: p %.3f rel. rms %.3f | exp(qL): q %.3f rel. rms %.3f | c L^2: c %.4f rel. rms %.3f'%(nm,m+1,*c,np.sqrt(np.mean((A@c/y-1)**2)),p[0],np.sqrt(np.mean((np.exp(np.polyval(p,np.log(l)))/y-1)**2)),e[0],np.sqrt(np.mean((np.exp(np.polyval(e,l))/y-1)**2)),c2,np.sqrt(np.mean((c2*l**2/y-1)**2))))
print('local slopes dK/dL',np.round(np.diff(K)/np.diff(L),3),'local exponents',np.round(np.diff(np.log(K))/np.diff(np.log(L)),3),'K/L^2',np.round(K/L**2,4))
for a in sys.argv[1:]:
    nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); q=KR(o); n=o.n; N0=q.N0
    x=o.X[0,:N0]/o.xi[0]; k=q.Kc[0,:N0]/np.gradient(np.log(x)); s=(x>3e-4)&(x<.02); p0=np.polyfit(np.log(x[s]),np.log(abs(k[s])),1); lim=k[s].mean(); b=o.F['B'][0,o.lo[0]]/o.F['B'][0,o.I[0]]
    w=[(abs(q.Kc[0,:N0])*x**d).sum() for d in (1,.5,.25,.125)]
    j=int(abs(q.Kc[:,N0:N0+n+1]).sum(1).argmax()); S=[i for i in range(1,j+1) if o.new[i] and not np.isnan(o.X[j,o.I[i]])]; y=np.array([o.X[j,o.I[i]] for i in S])/o.xi[j]; r=q.Kc[j,[N0+i for i in S]]; v=np.argsort(y); y,r=y[v],r[v]; kr=r/np.gradient(np.log(y)); u=np.arange(1,min(13,len(y)-1)); pr=np.polyfit(np.log(y[u]),np.log(abs(kr[u])),1); wr=[(abs(r)*y**d).sum() for d in (0,.25,.5,1)]; dead=q.Kc[j,N0:N0+n+1].sum()-r.sum()
    print('%-6s K_0(t0): exponent p %.3f, limit of k %.3f, B(t0,0)/B_i %.3f; int|k|y^d dy/y at d=1,1/2,1/4,1/8: %s, times d: %s | K_rho at its maximum: exponent p %.2f (pole at z=%.2f), density part %.3f (atom and last ray %.3f), with weight (y/x_i)^d d=0,1/4,1/2,1: %s'%(a,p0[0],lim,b,np.round(w,2),np.round(np.array(w)*[1,.5,.25,.125],3),pr[0],-pr[0],r.sum(),dead,np.round(wr,3)))
    t=o.t; print('        time weight (x_i(s)/x_i(t))^d, d=0,.25,.5,.75,1: max over t of int|K_rho|:',' '.join('%.3f'%max((abs(q.Kc[i,N0:N0+n+1])*(o.xi/o.xi[i])**d).sum() for i in range(n+1)) for d in (0,.25,.5,.75,1)),flush=True)
