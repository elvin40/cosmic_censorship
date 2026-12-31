"""save the second echoing solution (evolution data, antiperiodic part) and run a self-check"""
from floq import *; import os
os.makedirs('sol',exist_ok=True)
if __name__=='__main__':
    R={}
    for f,N in (('g3.npz',1500),('g3_3000.npz',3000)):
        z=dict(np.load(f)); newF.z=z; newF.S=CubicSpline(z['t'],z['C']); p=X.PE(64,56,1.25)
        for t0 in (.3,.7,1.2): R[N,t0]=newF.G(p,t0,3.85,40)
    h=lambda N,t0:R[N,t0][:-1].reshape(64,56)
    print('N 1500 against 3000, rms and max of h difference:',[(t0,'%.4f %.3f'%(np.sqrt(np.mean((h(1500,t0)-h(3000,t0))**2)),abs(h(1500,t0)-h(3000,t0)).max())) for t0 in (.3,.7,1.2)])
    u=R[3000,.3]; i=X.info(p,u); print(X.fm(i)); np.savez('sol/second_echoing.npz',h=h(3000,.3),x=p.o.x,t=np.arange(64)*3.85/64,half_period=3.85,rates=[2.90,1.71,1.15],N=3000,note='h on (t,x), x=r/r_C, t=-log r_C from an arbitrary origin; h(t+3.85)=-h(t) after removal of the constant 0.10 of the run; phi=(1/x)int_0^x h; from evolution, not from a boundary value solver; accuracy about 1 percent')
