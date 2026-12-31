import sys,time;from two import *
N=int(sys.argv[1]);v=np.linspace(0,3,N)
n=12;F0=np.array([np.cos(np.pi*q*v/3) for q in range(1,n)])
for nm,f in FAM.items():
    s0=thr(v,f(v))
    for x in (.5,.9,.99,.999):
        h=f(v)*s0*x;F=np.vstack([h,F0]);t=time.time();c,K,k=resp(v,h,F)
        if c: print(nm,x,'code',c);continue
        e=1e-5;kap=(dn.run(v,h*(1+e))[2]-dn.run(v,h*(1-e))[2])/2/e
        d=np.arange(N);err=np.abs(2*k[0][d,d]-kap).max()/kap.max()
        w=(9,-9,-9);lo=(9,-1,-1);J=N//15
        for i in range(1,N,max(1,N//50)):
            for j in range(max(i,J),N,max(1,N//50)):
                E=np.linalg.eigvalsh(mat(k[:,i,j],n));z=E[0]/E[-1]
                if z<w[0]: w=(z,v[i],v[j])
                if i==j and z<lo[0]: lo=(z,v[i],v[j])
        print(nm,x,'Kmax %.2f kappa check %.1e'%(K[d,d].max(),err),'worst eig ratio all labels %.2e at y=%.2f v=%.2f'%w,'| arrival %.2e'%lo[0],'t %.1f'%(time.time()-t),flush=True)
