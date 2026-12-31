"""Check of the center law rate = h_v(y,y)^2 (v-y)/12, line lead0 at 0.95 s*, first cone and evolved cones. center.log"""
from data import *
for N in (3201,6401):
    v=np.linspace(0,3,N);h=L['lead0'][1](v);h=h*1.1285137*.95;K=np.zeros(N);k1,f1,k2,f2=np.zeros((4,N));o=np.zeros(3);e=v[1];s=(N-1)//3200
    for i in range(1501*s):
        dn.rhs(v,h,K,i,N,k1,f1,o)
        if i in (200*s,600*s,1000*s,1500*s):
            q=[k1[i+m]/(((-3*h[i]+4*h[i+1]-h[i+2])/2/e)**2*m*e/12) for m in (16,32)];print(N,'cone %.4f ratio at 16, 32 cells %.4f %.4f, extrapolated to v=y %.4f'%(v[i],*q,2*q[0]-q[1]),flush=True)
        d=e;dn.rhs(v,h+d*f1,K+d*k1,i+1,N,k2,f2,o);h[i+1:]+=d*(f1+f2)[i+1:]/2;K[i+1:]+=d*(k1+k2)[i+1:]/2
