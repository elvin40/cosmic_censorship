"""Split R = Dk(h)[h] + DK(h)[Z], Z=B1 h_x+B1_x theta (r-chart). Is the second part >=0? Also theorem constants: min of R/T, T=int theta^2, over random data of slope q=.2236 (theorem: >= .3)."""
from ray_sign import *
x=np.linspace(0,1,161);g=np.random.default_rng(1);m=[];t3=[]
for i in range(150):
    c=g.normal(size=10)*np.exp(-np.arange(10)/g.uniform(2,10));h0=c@np.array([np.cos(np.pi*k*x) for k in range(1,11)])
    f=g.choice([.3,.8,.97]);h=h0*EL.thr(x,h0,1e-7)*f;z=R(x,h);k1=Xk(x,h,np.gradient(h,x,edge_order=2),h,0*h)[1][1];m.append((f,k1/z[4],z[0]-k1/z[4]))
    h=h0*.2236/abs(np.gradient(h0,x)).max();t3.append(2*R(x,h)[0])
m=np.array(m);print('min R/T at slope .2236: %.4f'%min(t3))
for f in (.3,.8,.97):q=m[m[:,0]==f];print(f,'n',len(q),'Dk[h]/(2T) min %.3f max %.3f | DK[Z]/(2T) min %.4f max %.3f'%(q[:,1].min(),q[:,1].max(),q[:,2].min(),q[:,2].max()))
