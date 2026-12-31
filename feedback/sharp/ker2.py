"""ker line, s/s* = 1.001: grid clustered at the cone where trapping occurs (outer ray v=3). F_ss/|F_s| on the outer ray against the number of cones left before the marginal sphere. s fixed for all grids."""
import labels as L;from gap import *
n,(R,fn)=lines([i for i in range(48) if lines(i)[0]=='ker'][0]);s0=None
v=EL.dn.grid(R,1200,2.9925,3e-3,.6);h=fn(v+1e-300);s=EL.thr(v,h,1e-13)*1.001
for N,e in ((400,1e-3),(800,1e-3),(1600,1e-3)):
    c=2.75
    for it in range(3): v=EL.dn.grid(R,N,c,e,.5);H=fn(v+1e-300)*s;z=EL.dn.run(v,H,.9999);c=v[min(z[1],N-1)]
    A,m=L.run(v,H,H,min(z[1],N));K,K1,K2=A;j=N-1;G=(K1[:,j]**2-2*K2[:,j])/np.abs(K1[:,j]);last=z[1]-1
    print(N,'last y %.6f'%v[last],[('%d cones'%b,'y %.5f'%v[last-b],'K %.2f'%K[last-b,j],'Fs %.3g'%(K1[last-b,j]*np.exp(-K[last-b,j])),'ratio %.3g'%G[last-b]) for b in (0,1,2,4,8,16,32,64)],flush=True)
