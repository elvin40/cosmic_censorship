"""Refinement of the positive F_ss found on the line ker near trapping. For each N: largest F_ss/|F_s|, its cell (y,v), K; and the largest one among cells at least 5 cones before the last cone kept."""
import labels as L;from gap import *
def f(k,x,N,eps=3e-3):
    n,(R,fn)=lines(k);v0=np.linspace(0,R,801);h0=fn(v0+1e-300);t0=EL.thr(v0,h0,1e-9);z=EL.dn.run(v0,h0*t0*(1+1e-6));c=v0[max(z[1]-1,1)]
    v=EL.dn.grid(R,N,c,eps,.6);h=fn(v+1e-300);H=h*EL.thr(v,h,1e-13)*(1+x);z=EL.dn.run(v,H,.98);ye=min(z[1],N) if z[0] else N
    A,m=L.run(v,H,H,ye);K,K1,K2=A;G=np.where((np.arange(N)>=np.arange(N)[:,None]+2)&(K>1e-2),(K1**2-2*K2)/np.abs(K1),-9e9);G[~np.isfinite(G)]=-9e9;o=[]
    for back in (1,3,6,12):
        g=G[:ye-back];i=np.unravel_index(np.argmax(g),g.shape);o.append('back %d: %.3g at y %.5f v %.5f K %.2f kap %.2e'%(back,g[i],v[i[0]],v[i[1]],K[i],K1[i]))
    print(n,x,N,'code',z[0],'last cone y %.5f'%v[ye-1],'|',*o,sep='  ',flush=True)
for x in (1e-4,1e-3):
    for N in (300,600,1200): f([i for i in range(48) if lines(i)[0]=='ker'][0],x,N)
